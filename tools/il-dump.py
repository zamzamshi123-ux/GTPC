#!/usr/bin/env python3
"""Prints the symbol numbers cl's front end gives a file's symbols, which decide some register and stack slot choices
(docs/decompiling.md#symbol-numbers).

usage: il-dump.py SOURCE                          every named symbol: number, number mod 64, kind, name
       il-dump.py SOURCE --grep REGEX             only those whose name matches
       il-dump.py SOURCE --function DECORATED     what that function's listing refers to, and its frame, with numbers

       --nonmatching    compile with NONMATCHING defined, as the drafts are
       --flags '...'    extra compiler flags
       --keep DIR       also copy the intermediate files (ex, gl, in, sy) to DIR

The front end (C1XX.DLL, or VC6's C1.DLL for RenderWare) writes its intermediate language to TEMP as <prefix>ex, gl, in
and sy, the back end (C2.DLL) reads them, and CL.EXE deletes them. This runs a copy of the file's own toolchain from build/il-cl, with a wine prefix of
its own, whose CL.EXE imports _getpid where it imported _unlink, so the files stay, and /Bd says where they are. deps/
isn't touched, and the build doesn't use any of it. It compiles with the build's flags for the file.

A symbol record in gl (globals, functions, string literals, statics) and sy (parameters and locals, function by function)
is a scope byte, the number, a storage byte, the name and its type. A number below 0x8000 is two bytes, little-endian;
otherwise it's four, the first word's top bit set: (word0 & 0x7fff) | word1 << 15. Only names are read here, so symbols
without one (temporaries) aren't listed. The numbers are the ones a listing's local names end in (_TempRight$93749).

With --function, globals, functions and literals come from the function's /FAs listing, so only those its code still
refers to are there, and inlined callees' references are counted as its own. A local with a $<n> in the listing is that
number; the others are looked up in the sy block that has the frame's parameters and those numbered locals, and a name
that isn't there once is printed with "?".
"""
import argparse
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build
import vc7

OUTPUT = os.path.join(vc7.ROOT, "build", "il-cl")
# a name, then what its type record starts with
RECORD = re.compile(rb"([?_A-Za-z][\x21-\x7e]*)\x00(?=[\x80-\x8f])")
# a function's block in sy: 03 01 <block number> 1f 00
BLOCK = re.compile(rb"\x03\x01(?:.[\x00-\x7f]|.[\x80-\xff]..)\x1f\x00", re.S)
STORAGE = {0x24: "static", 0x25: "literal", 0x26: "generated"}
# _name$ = -8, _name$93749 = -8 in an inner block, $T108682 = -188 a front end temporary, tv914 = -252 one of C2's
FRAME = re.compile(r"^(_\w+\$\d*|\$T\d+|tv\d+) = (-?\d+)\s*$")
REFERENCE = re.compile(r"(\?[^\s,\[\]+()]+|\b_[A-Za-z_]\w*\b)")


def make_copy(toolchain):
    """A copy of the toolchain's BIN whose CL.EXE leaves its temporary files."""
    copy = os.path.join(OUTPUT, os.path.basename(toolchain), "BIN")
    if os.path.isdir(copy):
        return copy
    # a name of its own, as another run may be making one too
    os.makedirs(os.path.dirname(copy), exist_ok=True)
    partial = tempfile.mkdtemp(prefix="BIN.", suffix=".partial", dir=os.path.dirname(copy))
    os.rmdir(partial)
    shutil.copytree(os.path.join(toolchain, "BIN"), partial)
    cl = os.path.join(partial, "CL.EXE")
    data = bytearray(open(cl, "rb").read())
    # the import's hint/name entry: the name has to stay its length, and the hint only speeds up the search
    if data.count(b"_unlink\0") != 1:
        sys.exit(f"{cl}: _unlink isn't imported once by name")
    data = data.replace(b"_unlink\0", b"_getpid\0")
    os.chmod(cl, 0o644)
    with open(cl, "wb") as f:
        f.write(data)
    try:
        os.replace(partial, copy)
    except OSError:
        # another run's copy got there first
        if not os.path.isdir(copy):
            raise
        shutil.rmtree(partial, ignore_errors=True)
    return copy


def local_path(path):
    """The file a path cl printed is."""
    if vc7.WINDOWS:
        return path
    drive, rest = path[0].lower(), path[2:].replace("\\", "/")
    if drive == "z":
        return rest
    return os.path.join(OUTPUT, "wine", "dosdevices", drive + ":") + rest


def compile_il(source, nonmatching, extra, work):
    toolchain, flags = build.compiler(source)
    copy = make_copy(toolchain)
    os.makedirs(work, exist_ok=True)
    flags = flags + (["/DNONMATCHING"] if nonmatching else []) + build.resolve_flags(extra)
    # with the precompiled header the build compiles the file with, as it moves the front end's numbering
    flags = flags + build.pch_flags(toolchain, flags, source)
    includes = [f"/I{vc7.winpath(path)}" for path in build.INCLUDES]
    env = vc7.env()
    # the run's own, as another run's files could otherwise be taken for its own. Wine goes by its prefix's TEMP whatever
    # this says, where cl's names (_CL_<letters><pid>) are of its process, which wineserver gives no two at once
    temp = os.path.join(work, "temp")
    os.makedirs(temp, exist_ok=True)
    env["TMP"] = env["TEMP"] = vc7.winpath(temp)
    if vc7.WINDOWS:
        command = [os.path.join(copy, "CL.EXE")]
    else:
        env["WINEPREFIX"] = os.path.join(OUTPUT, "wine")
        command = ["wine", os.path.join(copy, "CL.EXE")]
    args = flags + includes + ["/Bd", "/FAs", "/Falisting.asm", "/Foil.obj", vc7.winpath(os.path.abspath(source))]
    result = subprocess.run(command + args, cwd=work, env=env, capture_output=True, text=True, errors="replace")
    prefix = re.search(r"c1(?:xx)?\.dll -il (\S+)", result.stdout, re.I)
    if result.returncode or not prefix:
        sys.exit(result.stdout[-3000:] + result.stderr[-1000:])
    files = {}
    for kind in ("ex", "gl", "in", "sy", "db"):
        path = local_path(prefix[1] + kind)
        if os.path.exists(path):
            shutil.move(path, os.path.join(work, kind))
            files[kind] = open(os.path.join(work, kind), "rb").read()
    if "gl" not in files:
        sys.exit(f"no intermediate files at {prefix[1]}")
    return files, os.path.join(work, "listing.asm")


def records(data):
    """(offset, scope byte, number, storage byte, name) for each named symbol record."""
    for m in RECORD.finditer(data):
        at = m.start()
        if at < 4:
            continue
        storage = data[at - 1]
        if at >= 6 and data[at - 4] & 0x80:
            low, high = struct.unpack_from("<HH", data, at - 5)
            number, scope = (low & 0x7FFF) | high << 15, data[at - 6]
        else:
            number, scope = struct.unpack_from("<H", data, at - 3)[0], data[at - 4]
        yield at, scope, number, storage, m[1].decode("latin-1")


def kind_of(storage, name, local):
    if local:
        return "param" if local == 1 else f"local@{local}"
    if storage in STORAGE:
        return STORAGE[storage]
    if not name.startswith("?"):
        return "C"
    # the type code after the qualified name: 2 a static member, 3 a global
    return "data" if re.match(r"\?[^@]+(@[^@]+)*@@[23]", name) else "function"


def sy_blocks(sy):
    """Each function's parameter and local records in sy: [(scope, number, name)]."""
    starts = [m.start() for m in BLOCK.finditer(sy)] + [len(sy)]
    by_start = []
    every = list(records(sy))
    i = 0
    for start, end in zip(starts, starts[1:]):
        block = []
        while i < len(every) and every[i][0] < end:
            if every[i][0] >= start:
                block.append((every[i][1], every[i][2], every[i][4]))
            i += 1
        by_start.append(block)
    return by_start


def function_listing(listing, symbol):
    """The frame lines ahead of the function's PROC and the lines of its body."""
    frame, body, inside = [], [], False
    for line in open(listing, errors="replace"):
        if inside:
            if line.split()[:1] == [symbol] and "ENDP" in line:
                return frame, body
            body.append(line)
        elif FRAME.match(line):
            frame.append(FRAME.match(line).groups())
        elif line.split()[:1] == [symbol] and "PROC" in line:
            inside = True
        elif line.strip() and not line.startswith(";"):
            frame = []
    sys.exit(f"{symbol} isn't in the listing")


def show(rows):
    for number, kind, name, note in rows:
        n = "?" if number is None else str(number)
        m = "" if number is None else str(number % 64)
        print(f"{n:>8} {m:>3}  {kind:<10} {name}{note}")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("source")
    parser.add_argument("--function")
    parser.add_argument("--grep")
    parser.add_argument("--nonmatching", action="store_true")
    parser.add_argument("--flags", default="")
    parser.add_argument("--keep")
    options = parser.parse_args()
    # a folder of this run's own under build/tmp, removed when it ends, so that runs at once don't empty each other's
    work = build.private_folder("il")
    files, listing = compile_il(options.source, options.nonmatching, vc7.split_flags(options.flags), work)
    if options.keep:
        os.makedirs(options.keep, exist_ok=True)
        for kind in files:
            shutil.copyfile(os.path.join(work, kind), os.path.join(options.keep, kind))
    globals_ = {}
    for _, _, number, storage, name in records(files["gl"]):
        globals_.setdefault(name, (number, kind_of(storage, name, 0)))
    print("  number mod  kind       name")
    if not options.function:
        rows = [(n, k, name, "") for name, (n, k) in globals_.items()]
        rows += [(n, kind_of(0, name, scope), name, "") for block in sy_blocks(files.get("sy", b"")) for scope, n, name in block]
        show(sorted(r for r in rows if not options.grep or re.search(options.grep, r[2])))
        return
    frame, body = function_listing(listing, options.function)
    rows, seen = [], set()
    for line in body:
        code = line.split(";")[0]
        for name in REFERENCE.findall(code):
            plain = name[1:] if name.startswith("_") else name
            for key in (name, plain):
                if key in globals_ and key not in seen:
                    seen.add(key)
                    number, kind = globals_[key]
                    rows.append((number, kind, key, ""))
    # the sy block that has the frame's parameters, and the locals the frame gives numbers for
    named = [(name[1:].split("$")[0], name.split("$")[1], int(offset)) for name, offset in frame if name.startswith("_")]
    # in their own order, which sy reverses in C; a parameter copied to the frame ("this") has a negative offset
    params = {name for name, _, offset in named if offset > 0}
    known = {int(number) for _, number, _ in named if number}
    best, best_score = [], 0
    for block in sy_blocks(files.get("sy", b"")):
        names = {name for scope, _, name in block if scope == 1}
        score = (bool(params) and params <= names) * (1 + len(params)) + len(known & {n for _, n, _ in block})
        if score > best_score:
            best, best_score = block, score
    locals_ = {}
    for scope, number, name in best:
        locals_.setdefault(name, []).append((scope, number))
    for name, offset in sorted(frame, key=lambda f: int(f[1])):
        where = f"  [{offset}]"
        if name.startswith("tv"):
            rows.append((None, "C2 temp", name, where))
        elif name.startswith("$T"):
            rows.append((int(name[2:]), "temp", name, where))
        else:
            plain, suffix = name[1:].split("$")
            mine = locals_.get(plain, [])
            if suffix:
                scope = next((s for s, n in mine if n == int(suffix)), 2)
                rows.append((int(suffix), kind_of(0, plain, scope), plain, where))
            elif len(mine) == 1:
                rows.append((mine[0][1], kind_of(0, plain, mine[0][0]), plain, where))
            else:
                note = f" (one of {', '.join(str(n) for _, n in mine)})" if mine else ""
                rows.append((None, "frame", plain, where + note))
    show(rows)


if __name__ == "__main__":
    main()
