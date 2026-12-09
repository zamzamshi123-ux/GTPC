#!/usr/bin/env python3
"""Compares a function SecuROM rewrote against the Steam re-release as well, which is how it gets to be dual.

usage: dual.py SOURCE ADDRESS [--symbol DECORATED]   both sides of one function, recording nothing
       dual.py --mapped [--out FILE]                 both sides of every function tools/securom/steam.csv maps
       try-func.py SOURCE ADDRESS --symbol DECORATED --dual   record one that passes both

       --diff          show the whole of VC10's function against Steam's, not just around where it differs
       --nonmatching   compile with NONMATCHING defined, for a draft
       --flags '...'   extra VC10 flags to try

A dual function is one tools/securom/rewritten.csv says SecuROM rewrote whose source compiles to the Steam re-release's bytes
with VC10 (tools/vc10.py), and to the compact exe's with cl 13 but for what SecuROM replaced, as try-func.py
--equivalent checks. Steam's exe (deps/steam/gta-sa.exe) is a 2014 rebuild of the same source with VC10, so its bytes
are what the rewritten functions' source compiles to, which the compact exe no longer has. tools/securom/steam.csv says where
each function is there.

VC10's side is held to Steam's bytes but for what the linker fills in, which has to be right too:
- an absolute reference has to be where Steam's .reloc has one, and Steam can't have one where ours hasn't;
- Steam's function has to end where ours does: the next byte is padding or 16-byte aligned, and the map's size isn't more;
- the function's own code, funclets and tables have to be where the references go, the funclets compared too;
- a constant, string or table defined in the object has to be Steam's bytes where it's referred to, its references
  followed in turn;
- an import has to be Steam's import of that name;
- a function or global defined elsewhere has to go to one address everywhere, and to tools/securom/steam.csv's Steam address for
  where cl 13's reference goes in the compact exe. One it doesn't map is listed as unchecked, and that's all.
"""
import argparse
import atexit
import bisect
import collections
import concurrent.futures
import csv
import hashlib
import importlib.util
import os
import re
import shutil
import struct
import sys
import threading

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build
import vc7
import coff
import vc10

# a game file, so it's never in the deps zip: copy it here from the Steam install, or point GTASA_STEAM_EXE at it
STEAM = os.environ.get("GTASA_STEAM_EXE") or os.path.join(build.ROOT, "deps", "steam", "gta-sa.exe")
STEAM_SHA256 = "15e3cfedba9a841df67d8194e7249afb493b0e10d6138fb8ebab2c136e543efb"
STEAM_MAP = os.path.join(build.ROOT, "tools", "securom", "steam.csv")
# a row only for checking references by: the whole-exe matcher's pair, which a dual function's reference agreed with
LIGHT = "light"
CERTAIN = "certain"
# cl 13's verdict for one that's equivalent but for the code where the crack nopped a check, which a certain pair vouches for
NOPPED = "equivalent but for the crack's nops"
OBJ = os.path.join(build.BUILD, "vc10")
# the game's flags, as VC10 spells /GX, without the stack checks and frame pointer omission it does by default
# (docs/decompiling.md, Dual matches, has how they were found)
FLAGS = ["/nologo", "/c", "/O2", "/Gy", "/EHsc", "/MT", "/GS-", "/Oy-"]
DIR32 = 6
REL32 = 20
# VC10 pads functions to 16 bytes, with either
PADDING = (0xcc, 0x90)
ALIGNMENT = 16
CONTEXT = 4
DECORATION = re.compile(r"@\d+$")
_checked = {}
_lock = threading.Lock()
_scratch = set()
_scratch_lock = threading.Lock()


def _remove_scratch():
    for path in _scratch:
        shutil.rmtree(path, ignore_errors=True)


def scratch(kind):
    """A folder of build/vc10 for this process and thread alone, removed when the process ends. Objects are compiled and
    copied from the cache into it, as several dual.py runs on one source at once (or try-func.py alongside) would
    otherwise write, and read half-written, the same object."""
    path = os.path.join(OBJ, kind, f"{os.getpid()}.{threading.get_ident()}")
    os.makedirs(path, exist_ok=True)
    with _scratch_lock:
        if not _scratch:
            atexit.register(_remove_scratch)
        _scratch.add(path)
    return path


def shown(path):
    return os.path.relpath(path, build.ROOT) if os.path.abspath(path).startswith(build.ROOT + os.sep) else path


def missing():
    """Why the VC10 side can't be compared here, or None if it can."""
    with _lock:
        if "why" not in _checked:
            why = None
            if not vc10.present():
                why = "no VC10 in deps/vc10"
            elif not os.path.exists(STEAM):
                why = f"no Steam exe at {shown(STEAM)}"
            else:
                with open(STEAM, "rb") as f:
                    if hashlib.sha256(f.read()).hexdigest() != STEAM_SHA256:
                        why = f"{shown(STEAM)} isn't the Steam exe dual.py knows (sha256 {STEAM_SHA256[:16]}...)"
            _checked["why"] = why
        return _checked["why"]


def read_map():
    """tools/securom/steam.csv, as {1.0 address: (Steam address, Steam size, confidence)}."""
    with open(STEAM_MAP) as f:
        return {int(r["address"], 16): (int(r["steam_address"], 16), int(r["steam_size"]) if r["steam_size"] else None,
                                         r["confidence"]) for r in csv.DictReader(f)}


class Steam:
    def __init__(self):
        import pefile

        pe = pefile.PE(STEAM, fast_load=True)
        pe.parse_data_directories(directories=[pefile.DIRECTORY_ENTRY[d] for d in (
            "IMAGE_DIRECTORY_ENTRY_BASERELOC", "IMAGE_DIRECTORY_ENTRY_IMPORT")])
        self.base = pe.OPTIONAL_HEADER.ImageBase
        self.image = bytes(pe.get_memory_mapped_image())
        self.relocations = sorted(e.rva + self.base for b in pe.DIRECTORY_ENTRY_BASERELOC for e in b.entries if e.type == 3)
        self.imports = {i.address: i.name.decode() for d in pe.DIRECTORY_ENTRY_IMPORT for i in d.imports if i.name}

    def bytes_at(self, address, size):
        return self.image[address - self.base: address - self.base + size]

    def relocations_in(self, start, end):
        return self.relocations[bisect.bisect_left(self.relocations, start): bisect.bisect_left(self.relocations, end)]


def compile_source(source, nonmatching=False, extra=()):
    """Compiles a file of src/ with VC10 into this process's own folder of build/vc10, cached as build.py caches cl 13's. Returns its object's path, or
    None if it didn't compile, with what VC10 said."""
    output = scratch("src-nonmatching" if nonmatching else "src")
    # the same stem as cl 13's object, as a static's name goes by it
    stem = os.path.relpath(os.path.abspath(source), build.ROOT).replace(os.sep, "_").replace("/", "_").rsplit(".", 1)[0]
    extra = build.resolve_flags(extra)
    flags = FLAGS + (["/DNONMATCHING"] if nonmatching else []) + extra
    path = os.path.join(output, stem + ".obj")
    # the files extra flags name are in it too (build.include_tree)
    key = hashlib.sha256(b"vc10\0" + " ".join(flags).encode() + b"\0" + stem.encode() + b"\0"
                         + build.inputs_digest(source, extra)).hexdigest()
    cached = os.path.join(build.COMPILE_CACHE, key[:2], key + ".obj")
    if os.path.exists(cached):
        shutil.copyfile(cached, path)
        return path, ""
    includes = [f"/I{vc10.winpath(p)}" for p in build.INCLUDES]
    for _ in range(build.LAUNCH_ATTEMPTS):
        result = vc10.run("cl.exe", flags + includes + [f"/Fo{stem}.obj", vc10.winpath(source)], output)
        if build.LAUNCH_FAILURE not in result.stdout + result.stderr:
            break
    if result.returncode:
        if os.path.exists(path):
            os.remove(path)
        return None, result.stdout
    build.store_in_cache(path, cached)
    return path, ""


def compile_sources(jobs):
    """(source, nonmatching) pairs at the same time, as {pair: (path, output)}."""
    with concurrent.futures.ThreadPoolExecutor(build.vc7.JOBS) as pool:
        return dict(zip(jobs, pool.map(lambda job: compile_source(os.path.join(build.ROOT, job[0]), job[1]), jobs)))


def show(code, address, masked):
    """Each instruction as its bytes and text, with what the linker fills in as ??."""
    from capstone import CS_ARCH_X86, CS_MODE_32, Cs

    lines = []
    for i in Cs(CS_ARCH_X86, CS_MODE_32).disasm(code, address):
        raw = "".join("??" if i.address - address + k in masked else f"{i.bytes[k]:02x}" for k in range(i.size))
        lines.append(f"{i.address:08x} {raw[:20]:20} {i.mnemonic} {i.op_str}")
    return lines


def import_name(name):
    """What a DLL exports an __imp_ symbol as: __imp__CreateFileA@28 is CreateFileA."""
    return DECORATION.sub("", name[len("__imp_"):]).lstrip("_")


class Comparison:
    """One function of VC10's object against Steam's: what's wrong, and which references nothing could check."""

    def __init__(self, obj, steam, names, steam_map):
        self.obj, self.steam, self.names, self.steam_map = obj, steam, names, steam_map
        self.homes = {}
        self.data = {}
        self.targets = {}
        self.problems = []
        self.unchecked = {}
        self.pending = []
        # --diff's listing of code that doesn't differ, which isn't a problem
        self.listing = []

    def follow(self, symbol, target, where):
        obj = self.obj
        name, value, home = symbol["name"], symbol["value"], symbol["section"] - 1
        if symbol["section"] > 0 and home in self.homes:
            if self.homes[home] is None:
                # a funclets section, first reached here
                self.homes[home] = target - value
                self.pending.append(home)
            elif target != self.homes[home] + value:
                self.problems.append(f"{where}: {name} is at {self.homes[home] + value:x}, Steam's at {target:x}")
            return
        # what has no bytes to compare goes by its name, as one defined elsewhere does
        if symbol["section"] > 0 and not obj.sections[home]["flags"] & (coff.EXECUTE | coff.UNINITIALIZED):
            self.compare_data(home, value, target)
            return
        linked = obj.local_name(name) if symbol["storage"] == coff.STATIC else name
        if self.targets.setdefault(linked, target) != target:
            self.problems.append(f"{where}: {name} went to {self.targets[linked]:x} before, and to {target:x} here")
            return
        if name.startswith("__imp_"):
            there = self.steam.imports.get(target)
            if there is None:
                self.problems.append(f"{where}: {name} goes to {target:x}, which isn't an import")
            elif there != import_name(name):
                self.problems.append(f"{where}: {name} goes to Steam's import of {there}")
            return
        original = self.names.get(linked)
        if original is None or original not in self.steam_map:
            self.unchecked[name] = (original, target)
        elif self.steam_map[original][0] != target:
            self.problems.append(f"{where}: {name} goes to {target:x}, and tools/securom/steam.csv has "
                                 f"{self.steam_map[original][0]:x} for {original:x}")

    def compare_data(self, index, value, address):
        """What's at an offset of a data section defined here, against Steam's bytes where it's referred to."""
        if (index, value) in self.data:
            if self.data[index, value] != address:
                self.problems.append(f"data at {value:x} of {self.obj.sections[index]['name']} is at both "
                                     f"{self.data[index, value]:x} and {address:x}")
            return
        self.data[index, value] = address
        section = self.obj.sections[index]
        end = self.obj.extent(index, value)
        data = section["data"][value:end]
        want = self.steam.bytes_at(address, len(data))
        masked = set()
        for offset, symbol_index, kind in section["relocations"]:
            if value <= offset < end:
                at = offset - value
                masked.update(range(at, at + 4))
                if kind != DIR32:
                    self.problems.append(f"{address + at:x}: relocation type {kind} in data")
                    continue
                if not self.steam.relocations_in(address + at, address + at + 1):
                    self.problems.append(f"{address + at:x}: a reference in data that Steam doesn't relocate")
                addend = struct.unpack_from("<i", section["data"], offset)[0]
                target = (struct.unpack_from("<I", want, at)[0] - addend) & 0xffffffff
                self.follow(self.obj.symbols[symbol_index], target, f"{address + at:x}")
        if len(want) < len(data) or any(data[i] != want[i] for i in range(len(data)) if i not in masked):
            self.problems.append(f"data at {address:x} differs: {data[:16].hex()} against {want[:16].hex()}")

    def compare_section(self, index, address, size=None, ends=False, full=False):
        """A section of code at a Steam address: its bytes but for what the linker fills in, and that too. Where the bytes
        differ, so do the references, so those aren't followed."""
        section = self.obj.sections[index]
        code = section["data"][:self.obj.code_size(index)]
        want = self.steam.bytes_at(address, len(code))
        masked = {offset + k for offset, _, _ in section["relocations"] for k in range(4)}
        absolute = {address + offset for offset, _, kind in section["relocations"] if kind == DIR32}
        relocated = set(self.steam.relocations_in(address, address + len(code)))
        masked.update(at - address + k for at in relocated for k in range(4))
        different = [k for k in range(len(code)) if k not in masked and (k >= len(want) or code[k] != want[k])]
        if different:
            self.problems.append(f"{len(different)} bytes differ, the first at +{different[0]:x}")
        if different or full:
            ours = show(code, address, masked)
            theirs = show(self.steam.bytes_at(address, max(len(code), size or 0)), address, masked)
            first = different[0] if different else 0
            at = next((n for n, line in enumerate(ours) if int(line[:8], 16) - address >= first), 0)
            start, end = (0, max(len(ours), len(theirs))) if full else (max(0, at - CONTEXT), at + CONTEXT + 1)
            into = self.problems if different else self.listing
            for n in range(start, min(max(len(ours), len(theirs)), end)):
                a = ours[n] if n < len(ours) else ""
                b = theirs[n] if n < len(theirs) else ""
                # by their bytes, as an operand the linker fills in reads differently on each side
                into.append(f"  {'>' if a[:30] != b[:30] else ' '} {a[:62]:62} | {b[:62]}")
        if ends:
            after = self.steam.bytes_at(address + len(code), 1)
            if after and after[0] not in PADDING and (address + len(code)) % ALIGNMENT:
                self.problems.append(f"Steam's goes on after ours ends at +{len(code):x}: {after.hex()}")
            if size is not None and size > len(code):
                self.problems.append(f"{len(code):#x} bytes against the {size:#x} tools/securom/steam.csv has")
        if different:
            return
        for at in sorted(absolute - relocated):
            self.problems.append(f"+{at - address:x}: an absolute reference Steam doesn't relocate")
        for at in sorted(relocated - absolute):
            self.problems.append(f"+{at - address:x}: Steam relocates an address ours doesn't have")
        for offset, symbol_index, kind in section["relocations"]:
            addend = struct.unpack_from("<i", code, offset)[0]
            stored = struct.unpack_from("<I", want, offset)[0]
            if kind == DIR32:
                target = (stored - addend) & 0xffffffff
            elif kind == REL32:
                target = (address + offset + 4 + stored - addend) & 0xffffffff
            else:
                self.problems.append(f"+{offset:x}: relocation type {kind}")
                continue
            self.follow(self.obj.symbols[symbol_index], target, f"+{offset:x}")


def compare(obj, symbol, steam_address, steam, names, steam_map, size=None, full=False, listing=None):
    """VC10's function against Steam's at an address. names is where cl 13's references go in the compact exe, by name,
    as try-func.compare finds them. Returns (problems, unchecked references), the latter as {name: (where cl 13's goes
    or None, where VC10's goes)}. With full, code that doesn't differ is listed into listing, if one's given."""
    index = obj.functions()[symbol]
    comparison = Comparison(obj, steam, names, steam_map)
    comparison.homes[index] = steam_address
    funclets = obj.funclets(index)
    if funclets is not None:
        # placed wherever the function's references to it say
        comparison.homes[funclets] = None
    comparison.compare_section(index, steam_address, size, True, full)
    while comparison.pending:
        home = comparison.pending.pop()
        comparison.compare_section(home, comparison.homes[home], full=full)
    if funclets is not None and comparison.homes[funclets] is None:
        comparison.problems.append("its funclets aren't referred to")
    if listing is not None:
        listing.extend(comparison.listing)
    return comparison.problems, comparison.unchecked


class Checker:
    """The VC10 side for try-func.py: compiles and compares, the Steam exe and map read once."""

    def __init__(self):
        self.steam = Steam()
        self.steam_map = read_map()
        self.objects = {}

    def prepare(self, sources):
        for job, (path, _) in compile_sources([(source, False) for source in sources]).items():
            self.objects[job[0]] = path

    def check(self, source, symbol, address, names, certain=False):
        """What's wrong with a function's VC10 side, given where cl 13's references go. certain asks for a certain Steam
        pair, as a function whose cl 13 side has code the crack nopped has only this side to vouch for it."""
        if self.steam_map.get(address, (0, 0, LIGHT))[2] == LIGHT:
            return [f"tools/securom/steam.csv has no Steam address for {address:x}, other than for references"]
        if certain and self.steam_map[address][2] != CERTAIN:
            return [f"tools/securom/steam.csv's pair for {address:x} is {self.steam_map[address][2]}, and the crack's nops need a "
                    f"{CERTAIN} one"]
        if source not in self.objects:
            self.objects[source] = compile_source(os.path.join(build.ROOT, source))[0]
        if not self.objects[source]:
            return [f"{source} didn't compile with VC10"]
        obj = coff.Object(self.objects[source])
        if symbol not in obj.functions():
            return [f"{symbol} isn't in VC10's object"]
        steam_address, size, _ = self.steam_map[address]
        problems, _ = compare(obj, symbol, steam_address, self.steam, names, self.steam_map, size)
        return problems


def described(unchecked):
    return " ".join(f"{name}={original or 0:x}:{target:x}" for name, (original, target) in sorted(unchecked.items()))


def try_func():
    spec = importlib.util.spec_from_file_location("try_func", os.path.join(build.ROOT, "tools", "try-func.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def cl13_side(tf, original, rewritten, obj, symbol, address, nopped=None):
    """try-func.py's comparison, the --equivalent way where the crack rewrote it, and with what the crack nopped left out
    where nopped says it did (try-func.read_nopped). Returns (verdict, problems, names)."""
    names = {}
    if symbol not in obj.functions():
        return "DIFFERS", [f"{symbol} isn't in cl 13's object"], names
    problems = tf.compare(obj, symbol, address, original, names)
    if not problems:
        return "matches", [], names
    if address not in rewritten:
        return "DIFFERS", problems, names
    names = {}
    problems = tf.compare(obj, symbol, address, original, names, rewritten[address])
    if problems and address in (nopped or {}):
        names = {}
        problems = tf.compare(obj, symbol, address, original, names, rewritten[address], nopped[address])
        return ("DIFFERS" if problems else NOPPED), problems, names
    return ("DIFFERS" if problems else "equivalent"), problems, names


def placed_rows():
    """{address: {"source", "symbol", "status"}} of what the matching link places from src/ (tools/placed.py, one name
    an address), each function's status tools/securom/securom.csv's (dual, equivalent) or matching: config/matched/'s
    rows until #4886."""
    import placed
    import securom

    table = securom.read_table()
    return {address: {"source": f.source, "symbol": f.name,
                      "status": table[address]["status"] if address in table else build.MATCHING}
            for address, f in placed.by_address().items()}


def one(options):
    tf = try_func()
    address = int(options.address, 16)
    source = os.path.relpath(os.path.abspath(options.source), build.ROOT).replace(os.sep, "/")
    rows = placed_rows()
    symbol = options.symbol or (rows[address]["symbol"] if address in rows else None)
    if not symbol:
        sys.exit("LINK's map of the matching link has nothing from src/ at it: give --symbol")
    why = missing()
    if why:
        sys.exit(why)
    steam_map = read_map()
    if steam_map.get(address, (0, 0, LIGHT))[2] == LIGHT:
        sys.exit(f"tools/securom/steam.csv has no Steam address for {address:x}, other than for references")
    steam_address, size, confidence = steam_map[address]
    path = build.compile_source(os.path.join(build.ROOT, source), options.nonmatching,
                                output=scratch("cl13-nonmatching" if options.nonmatching else "cl13"))
    if not path:
        sys.exit(f"{source} didn't compile with cl 13")
    original = tf.Original()
    verdict, problems, names = cl13_side(tf, original, tf.read_rewritten(), coff.Object(path), symbol, address,
                                         tf.read_nopped())
    name = original.sizes.get(address, (0, "?"))[1]
    print(f"{address:08x} {name}: cl 13 {verdict}")
    for problem in problems:
        print(f"  {problem}")
    path, said = compile_source(os.path.join(build.ROOT, source), options.nonmatching, vc7.split_flags(options.flags))
    if not path:
        print(said[-3000:])
        sys.exit(f"{source} didn't compile with VC10")
    obj = coff.Object(path)
    if symbol not in obj.functions():
        sys.exit(f"{symbol} isn't in VC10's object")
    listing = []
    steam_problems, unchecked = compare(obj, symbol, steam_address, Steam(), names, steam_map, size, options.diff,
                                        listing)
    print(f"{address:08x} {name}: VC10 {'DIFFERS' if steam_problems else 'matches'} Steam's {steam_address:x} ({confidence})")
    for problem in listing + steam_problems:
        print(f"  {problem}")
    if unchecked:
        print(f"  unchecked: {described(unchecked)}")
    if verdict == NOPPED and confidence != CERTAIN:
        steam_problems.append(f"the pair is {confidence}, and the crack's nops need a {CERTAIN} one")
    both = verdict != "DIFFERS" and not steam_problems
    print("dual" if both else "not dual")
    sys.exit(0 if both else 1)


def mapped(options):
    """Both sides of every function tools/securom/steam.csv maps, as they're recorded now: a table of results."""
    tf = try_func()
    why = missing()
    if why:
        sys.exit(why)
    steam_map = read_map()
    rows = placed_rows()
    original = tf.Original()
    rewritten = tf.read_rewritten()
    nopped = tf.read_nopped()
    steam = Steam()
    functions = {a: pair for a, pair in sorted(steam_map.items()) if pair[2] != LIGHT}
    jobs = sorted({(rows[a]["source"], False) for a in functions if a in rows})
    cl13 = build.compile_sources(jobs)
    ours = compile_sources(jobs)
    results = []
    for address, (steam_address, size, confidence) in functions.items():
        name = original.sizes.get(address, (0, "?"))[1]
        row = rows.get(address)
        if not row:
            results.append((address, name, "asm only", "", []))
            continue
        job = (row["source"], False)
        status = row["status"]
        if not cl13[job]:
            results.append((address, name, "cl 13 didn't compile", status, []))
            continue
        verdict, problems, names = cl13_side(tf, original, rewritten, coff.Object(cl13[job]), row["symbol"], address, nopped)
        path, said = ours[job]
        if not path:
            results.append((address, name, "VC10 didn't compile", status, [said.strip().splitlines()[-1] if said else ""]))
            continue
        obj = coff.Object(path)
        if row["symbol"] not in obj.functions():
            results.append((address, name, "not in VC10's object", status, []))
            continue
        steam_problems, unchecked = compare(obj, row["symbol"], steam_address, steam, names, steam_map, size)
        if verdict == "matches":
            result = "matches already"
        elif verdict == "equivalent" or verdict == NOPPED and confidence == CERTAIN:
            result = "VC10 differs" if steam_problems else "dual"
        elif verdict == NOPPED:
            result = "nopped, pair not certain"
        else:
            result = "both differ" if steam_problems else "cl 13 differs"
        details = [f"cl 13: {p}" for p in problems[:3]] + [f"VC10: {p}" for p in steam_problems[:3]]
        if unchecked:
            details.append(f"unchecked: {described(unchecked)}")
        results.append((address, name, result, f"{status} {confidence}", details))
    lines = []
    for address, name, result, status, details in results:
        lines.append(f"{address:08x} {result:22} {status:22} {name}")
        lines.extend(f"    {d}" for d in details)
    counts = collections.Counter(result for _, _, result, _, _ in results)
    lines.append(", ".join(f"{n} {result}" for result, n in counts.most_common()))
    print("\n".join(lines))
    if options.out:
        with open(options.out, "w") as f:
            f.write("\n".join(lines) + "\n")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("source", nargs="?")
    parser.add_argument("address", nargs="?")
    parser.add_argument("--symbol")
    parser.add_argument("--mapped", action="store_true", help="both sides of every function tools/securom/steam.csv maps")
    parser.add_argument("--out", help="also write --mapped's table to a file")
    parser.add_argument("--diff", action="store_true", help="show the whole function side by side")
    parser.add_argument("--nonmatching", action="store_true", help="compile with NONMATCHING defined, for a draft")
    parser.add_argument("--flags", default="", help="extra VC10 flags to try")
    options = parser.parse_args()
    if os.path.exists(build.DOESNT_MATCH):
        sys.exit("the last build didn't match, and comparing against it says nothing: get build.py to \"matches\" first")
    if options.mapped:
        mapped(options)
    elif options.source and options.address:
        one(options)
    else:
        parser.error("a source file and address, or --mapped")


if __name__ == "__main__":
    main()
