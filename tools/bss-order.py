#!/usr/bin/env python3
"""Shows why a game file's .bss comes out in the order it does, and what would give the original's order: each
global's name value and its bucket in the front end's file scope table, which the .bss order follows
(docs/decompiling.md#the-order-of-a-files-bss).

usage: bss-order.py SOURCE [--nonmatching] [--flags '...'] [--no-pch] [--all] [--explain] [--candidate TEXT ...]
       bss-order.py --hash TEXT ... [--vc6]

C1XX keeps the symbols of the file scope in a chained hash table of 1,024 buckets. A symbol goes in at the head of the
bucket of its name's value & 0x3ff, where the name is the identifier for a global (in C or C++) and the decorated name
for a class's static member (so its class and its type are part of it). The value's low 16 bits are the hash C1XX's
name table keeps the text under (name_value, 10401292/1040120e): one-at-a-time a dword at a time from 0xb170a1bf
(h = (h + dword) * 0x401, h ^= h >> 6), then the bytes left as signed chars the same way, then h * 0x19660d +
0x3c6ef35f, folded as (h ^ h >> 16) & 0xffff; its high bits are flags. At the end of the file the front end walks the
table bucket by bucket, from 0 up, each bucket from its head, and writes the data symbols' records to gl in that order
(104271b7); those with an initialiser wait on a list that's gone through after the walk. C2 lays .bss out in the order
it reads them. So in a bucket the one defined last comes first, and definition order matters only there. Symbols with
a dynamic initialiser (a header's constants) don't follow the buckets: their order changes with the definition order of
everything, which is that of where C1XX allocated their records.

That's without a precompiled header, as build.py compiles. With one (/Yu, even of an empty header) the walk is another:
the .bss comes out nearly in reverse definition order, and the original's is that kind of order (Clock.cpp's is
Android's definitions reversed, and every file's header constants are in the order /Yu gives them), so the original was
built with a precompiled header (2026-11-18, hd47). As build.py does (pch_flags), this compiles SOURCE that way, /FI and
/Yu of an empty header made with /Yc first, and the buckets then don't decide the order; --no-pch (or GTASA_PCH=0)
compiles it without one, where they do, as build.py compiles the units ide/vs2025's project gives PrecompiledHeader NotUsing. --pch is the default, kept for older
command lines.

This compiles SOURCE with the build's flags and a copy of C1XX.DLL (build/bss-order) whose scope table insert (10401f3f)
logs each symbol's name, value and table, then prints the object's .bss in order with each symbol's value, bucket and,
if the matching build's map has it, the original's address. --all prints every insert into the file scope's table too.

--explain lays the original's .bss of the file out instead (the matching build's map for what we define, asm/'s labels
for what's between): its rising runs of buckets, the first the plain walk and each next one a pass of the initialised
list, which of ours would need an initialiser or lose one, for each label we don't define the buckets a name there
could have, and for each symbol whose bucket breaks its run, the variants of its name (a file-scope global, a struct
or a class) that wouldn't. --candidate TEXT (a bare identifier or a decorated name) says which labels' ranges its
bucket fits. --hash prints the value and bucket of each TEXT, with no compile. --explain's runs and what it says would
give them are the buckets', so they apply only with --no-pch: with the precompiled header its "ours" column is only the
order /Yu gives.

deps/ isn't touched, and the build doesn't use any of it.

RenderWare's files (VC6's C1.DLL, 12.00.8943) are compiled as the build does, with no logging copy, as C1's value of a
name is worked out here (vc6_value, 2026-11-19, dat5): its name table hashes the text as h = h * 4 + (h >> 4) + c over
the unsigned bytes from 0 (C1 10609d24, the lexer's 1061cc3a), keeps (h >> 16 ^ h) & 0xffff with the name (and takes
h & 0x7ff as the name table's own bucket), and the file scope's table has 1,024 buckets of that value & 0x3ff. The
name is a C global's or static's identifier, and a function's static's decorated name (?fs@?1??f@@9@9). The walk is
cl 13's: bucket by bucket from 0, each from its head (the one defined last first), the plain zero globals written as
it goes and those with an initialiser (= 0 too) after it, in definition order. So a RenderWare file's .bss is its
statics with no initialiser in bucket order, then those with one in the order they're defined; a global with none is a
common, in no section. It gave the order of 1,100 test names of 1 to 31 characters and of every RenderWare .bss
section placed by 2026-11-19, and it's the layout the SDK's own objects in deps/rw36's libraries have. --explain's runs
apply as they are (there's no precompiled header).
"""
import argparse
import hashlib
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build
import coff
import vc7

OUTPUT = os.path.join(vc7.ROOT, "build", "bss-order")
SHA256 = "30c3affd786752b4a037c4b4f035b7962d1fb5a335366e093bc73d0eb02e5558"
BASE = 0x10400000
INSERT = 0x10401f3f        # a scope table's insert: [esp+4] = the symbol, ecx = the table ([+14h] buckets, [+18h] mask)
INSERT_BYTES = bytes.fromhex("8b5424048b4208")  # mov edx, [esp+4]; mov eax, [edx+8]
CAVE = 0x10540680          # .text's slack, to 10541000
DATA = 0x105a5ad0          # .data's slack, to 105a6000
GETENV, FOPEN, FWRITE, FFLUSH = 0x1054118c, 0x105411cc, 0x10541134, 0x10541164
RECORD = 0x50              # symbol, name, value, table, mask, then 0x3c bytes of the name's text
TEXT = 0x3c
MASK = 0x3ff


def name_value(text):
    """The 16 bits C1XX's name table keeps a name's text under (10401292, folded in 1040120e)."""
    if isinstance(text, str):
        text = text.encode("latin-1")
    h = 0xb170a1bf
    whole = len(text) & ~3
    for at in range(0, whole, 4):
        h = (h + struct.unpack_from("<I", text, at)[0]) * 0x401 & 0xffffffff
        h ^= h >> 6
    for c in text[whole:]:
        h = (h + (c - 256 if c >= 128 else c)) * 0x401 & 0xffffffff
        h ^= h >> 6
    h = (h * 0x19660d + 0x3c6ef35f) & 0xffffffff
    return (h ^ h >> 16) & 0xffff


def vc6_value(text):
    """The 16 bits VC6's C1 keeps a name's text under (10609d24)."""
    if isinstance(text, str):
        text = text.encode("latin-1")
    h = 0
    for c in text:
        h = (h * 4 + (h >> 4) + c) & 0xffffffff
    return (h ^ h >> 16) & 0xffff


def table_text(name):
    """The text a .bss symbol's name is hashed as: a static member's decorated name, a global's identifier."""
    identifier = re.match(r"\?([^@?]+)@@3", name)
    if identifier:
        return identifier[1]
    if name.startswith("?"):
        return name
    return name[1:] if name.startswith("_") else name


def variants(name):
    """Other texts a symbol could have been hashed as: a static member as a file-scope global, its class type as a
    struct or a class."""
    out = {}
    member = re.match(r"\?([^@?]+)@([^@]+)@@2(.*)$", name)
    if member:
        out["as a file-scope global"] = member[1]
        kind = re.match(r"((?:[PQ][AB])*)([UV])(.*)$", member[3])
        if kind:
            other = "V" if kind[2] == "U" else "U"
            out[f"with its type a {'class' if other == 'V' else 'struct'}"] = \
                f"?{member[1]}@{member[2]}@@2{kind[1]}{other}{kind[3]}"
    return out


def runs_of(buckets):
    """Run numbers for a sequence of buckets: a new run where one falls below the one before."""
    out, run, last = [], 0, -1
    for b in buckets:
        if b is None:
            out.append(None)
            continue
        if b < last:
            run += 1
        out.append(run)
        last = b
    return out


def patch(clean):
    """C1XX.DLL with its scope table insert logging to the file HD_BSS_LOG names."""
    data = bytearray(clean)
    pe = struct.unpack_from("<I", data, 0x3c)[0]
    optional = pe + 24
    directory = optional + 96 + 5 * 8
    sections = [optional + struct.unpack_from("<H", data, pe + 20)[0] + i * 40
                for i in range(struct.unpack_from("<H", data, pe + 6)[0])]

    def offset(va):
        for header in sections:
            size, start, raw_size, raw = struct.unpack_from("<IIII", data, header + 8)
            if start <= va - BASE < start + raw_size:
                return va - BASE - start + raw
        sys.exit(f"{va:x} isn't in C1XX.DLL")

    filevar, buf, env_name, mode = DATA, DATA + 4, DATA + 4 + RECORD, DATA + 4 + RECORD + 12
    strings = b"HD_BSS_LOG\0\0ab\0"
    data[offset(env_name):offset(env_name) + len(strings)] = strings
    code, fixes = bytearray(), []

    def raw(*b):
        code.extend(b)

    def absolute(v):
        fixes.append(CAVE + len(code))
        code.extend(struct.pack("<I", v))

    def jump(op, target):           # a near jump or call
        raw(*op)
        code.extend(struct.pack("<i", target - (CAVE + len(code)) - 4))

    raw(0x60)                                       # pushad
    raw(0xa1); absolute(filevar)                    # mov eax, [file]
    raw(0x85, 0xc0, 0x75, 0x00); have = len(code)   # test eax, eax; jnz have
    raw(0x68); absolute(env_name)
    raw(0xff, 0x15); absolute(GETENV)
    raw(0x83, 0xc4, 0x04, 0x85, 0xc0, 0x74, 0x00); none1 = len(code)
    raw(0x68); absolute(mode)
    raw(0x50, 0xff, 0x15); absolute(FOPEN)
    raw(0x83, 0xc4, 0x08)
    raw(0xa3); absolute(filevar)
    raw(0x85, 0xc0, 0x74, 0x00); none2 = len(code)
    code[have - 1] = len(code) - have
    raw(0x8b, 0x54, 0x24, 0x24)                     # mov edx, [esp+24h]   the symbol
    raw(0x89, 0x15); absolute(buf)
    raw(0x8b, 0x42, 0x08)                           # mov eax, [edx+8]     its name
    raw(0xa3); absolute(buf + 4)
    raw(0x8b, 0x48, 0x08)                           # mov ecx, [eax+8]     the name's value
    raw(0x89, 0x0d); absolute(buf + 8)
    raw(0x8b, 0x4c, 0x24, 0x18)                     # mov ecx, [esp+18h]   the table
    raw(0x89, 0x0d); absolute(buf + 12)
    raw(0x8b, 0x49, 0x18)                           # mov ecx, [ecx+18h]   its mask
    raw(0x89, 0x0d); absolute(buf + 16)
    raw(0x8b, 0x70, 0x04)                           # mov esi, [eax+4]     the name's text
    raw(0xbf); absolute(buf + 20)
    # copied a byte at a time up to its 0 (a dword copy can read past the end of the text's page)
    raw(0xb9, TEXT - 1, 0, 0, 0)                    # mov ecx, TEXT - 1
    raw(0x85, 0xf6, 0x74, 0x09)                     # test esi, esi; jz end
    raw(0xac, 0xaa, 0x84, 0xc0, 0x74, 0x03)         # next: lodsb; stosb; test al, al; jz end
    raw(0x49, 0x75, 0xf7)                           # dec ecx; jnz next
    raw(0xc6, 0x07, 0x00)                           # end: mov byte [edi], 0
    raw(0xff, 0x35); absolute(filevar)
    raw(0x6a, RECORD, 0x6a, 0x01)
    raw(0x68); absolute(buf)
    raw(0xff, 0x15); absolute(FWRITE)
    raw(0x83, 0xc4, 0x10)
    raw(0xff, 0x35); absolute(filevar)
    raw(0xff, 0x15); absolute(FFLUSH)
    raw(0x83, 0xc4, 0x04)
    code[none1 - 1] = len(code) - none1
    code[none2 - 1] = len(code) - none2
    raw(0x61)                                       # popad
    raw(*INSERT_BYTES)
    jump((0xe9,), INSERT + len(INSERT_BYTES))
    if CAVE + len(code) > 0x10541000 or any(data[offset(CAVE):offset(CAVE) + len(code)]):
        sys.exit("the cave isn't free")
    data[offset(CAVE):offset(CAVE) + len(code)] = code
    site = offset(INSERT)
    if bytes(data[site:site + len(INSERT_BYTES)]) != INSERT_BYTES:
        sys.exit(f"the bytes at {INSERT:x} aren't the insert's")
    data[site:site + len(INSERT_BYTES)] = (b"\xe9" + struct.pack("<i", CAVE - INSERT - 5)).ljust(len(INSERT_BYTES), b"\x90")

    # relocations for the added code, in .reloc's slack, in case the DLL isn't loaded at its preferred base
    reloc_rva, reloc_size = struct.unpack_from("<II", data, directory)
    header = next(h for h in sections if data[h:h + 8].rstrip(b"\0") == b".reloc")
    at = offset(BASE + reloc_rva) + reloc_size
    start = at - reloc_size
    for page in sorted({(v - BASE) & ~0xfff for v in fixes}):
        items = [0x3000 | ((v - BASE) & 0xfff) for v in fixes if (v - BASE) & ~0xfff == page]
        items += [0] * (len(items) & 1)
        block = struct.pack("<II", page, 8 + 2 * len(items)) + struct.pack(f"<{len(items)}H", *items)
        data[at:at + len(block)] = block
        at += len(block)
    if at - start > struct.unpack_from("<I", data, header + 16)[0]:
        sys.exit(".reloc has no room")
    struct.pack_into("<I", data, directory + 4, at - start)
    struct.pack_into("<I", data, header + 8, max(struct.unpack_from("<I", data, header + 8)[0], at - start))
    return bytes(data)


def make_copy():
    copy = os.path.join(OUTPUT, "BIN")
    marker = os.path.join(copy, "C1XX.DLL")
    if os.path.exists(marker) and os.path.getmtime(marker) >= os.path.getmtime(os.path.abspath(__file__)):
        return copy
    clean = open(os.path.join(vc7.VC7, "BIN", "C1XX.DLL"), "rb").read()
    if hashlib.sha256(clean).hexdigest() != SHA256:
        sys.exit("deps/vc7/BIN/C1XX.DLL isn't 13.00.9466's")
    os.makedirs(OUTPUT, exist_ok=True)
    partial = tempfile.mkdtemp(prefix="BIN.", suffix=".partial", dir=OUTPUT)
    shutil.rmtree(partial)
    shutil.copytree(os.path.join(vc7.VC7, "BIN"), partial)
    target = os.path.join(partial, "C1XX.DLL")
    os.chmod(target, 0o644)
    with open(target, "wb") as f:
        f.write(patch(clean))
    shutil.rmtree(copy, ignore_errors=True)
    os.replace(partial, copy)
    return copy


def original_addresses(source):
    """Each symbol's address in LINK's map of the matching link (linkmap.py), the original's, as the objects name them:
    the file's own statics first, then every public name (#4869)."""
    import linkmap

    found, local = {}, {}
    if os.path.exists(linkmap.MATCHING):
        stem = os.path.relpath(os.path.abspath(source), vc7.ROOT).replace(os.sep, "_").replace("/", "_").rsplit(".", 1)[0]
        for symbol in linkmap.read(linkmap.MATCHING, statics=True):
            if not linkmap.is_file(symbol):
                continue
            if not symbol.static:
                found.setdefault(symbol.name, symbol.address)
            elif linkmap.stem(symbol).lower() == stem.lower():
                local.setdefault(symbol.name, symbol.address)
    return {**found, **local}


def compile_logged(options):
    """The object's .bss symbols in order as (offset, size, name, value or None), and the file scope's inserts."""
    toolchain, flags = build.compiler(options.source)
    if toolchain != vc7.VC7:
        return compile_vc6(options, toolchain, flags), []
    copy = make_copy()
    work = tempfile.mkdtemp(prefix="bss-order.", dir=OUTPUT)
    try:
        log = os.path.join(work, "inserts")
        env = vc7.env()
        env["HD_BSS_LOG"] = vc7.winpath(log)
        flags = flags + (["/DNONMATCHING"] if options.nonmatching else []) + build.resolve_flags(options.flags.split())
        includes = [f"/I{vc7.winpath(path)}" for path in build.INCLUDES]
        pch = []
        if options.pch:
            # an empty header made into a precompiled header, and the file compiled using it
            with open(os.path.join(work, "pch.h"), "w") as f:
                f.write(build.pch_text(options.source))
            with open(os.path.join(work, "pch.cpp"), "w") as f:
                f.write(build.PCH_UNIT.format(name="pch.h"))
            pch = ["/FIpch.h", "/Yupch.h", "/Fppch.pch"]
            if build.is_pch_creator(options.source):
                # the unit that makes the precompiled header (build.PCH_CREATOR) is compiled /Yc, as the build does
                pch = [f"/FI{vc7.winpath(os.path.join(work, 'pch.h'))}", "/Yc", "/Fporder.pch"]
        command = [os.path.join(copy, "CL.EXE")] + flags + includes + pch + ["/Foorder.obj", vc7.winpath(os.path.abspath(options.source))]
        first = [os.path.join(copy, "CL.EXE")] + flags + includes + ["/Yc", "/Fppch.pch", "/Fopch.obj", "pch.cpp"]
        if not vc7.WINDOWS:
            env["WINEPREFIX"] = os.path.join(OUTPUT, "wine")
            command.insert(0, "wine")
            first.insert(0, "wine")
        if options.pch:
            made = subprocess.run(first, cwd=work, env={**env, "HD_BSS_LOG": ""}, capture_output=True, text=True, errors="replace")
            if made.returncode:
                sys.exit(made.stdout[-3000:])
        result = subprocess.run(command, cwd=work, env=env, capture_output=True, text=True, errors="replace")
        if result.returncode:
            sys.exit(result.stdout[-3000:] + result.stderr[-1000:])
        data = open(log, "rb").read() if os.path.exists(log) else b""
        inserts = []
        for at in range(0, len(data) - RECORD + 1, RECORD):
            symbol, name, value, table, mask = struct.unpack_from("<5I", data, at)
            text = data[at + 20:at + RECORD].split(b"\0")[0].decode("latin-1")
            inserts.append((text, value, table, mask))
        # the file scope's table is the one the first symbols go in (the compiler's own: __vec_ctor and the like)
        scope = inserts[0][2] if inserts else None
        inserts = [(text, value) for text, value, table, mask in inserts if table == scope]
        by_name = {}
        for text, value in inserts:
            by_name.setdefault(text, value)
        obj = coff.Object(os.path.join(work, "order.obj"))
        rows = []
        for i, section in enumerate(obj.sections):
            if section["name"] != ".bss":
                continue
            symbols = sorted((s["value"], s["name"]) for s in obj.symbols.values()
                             if s["section"] == i + 1 and not s["name"].startswith("."))
            for at, name in symbols:
                text = table_text(name)
                value = by_name.get(text)
                if value is not None and value & 0xffff != name_value(text):
                    sys.exit(f"{text}'s value is {value:x} and name_value says {name_value(text):x}: the hash isn't right")
                rows.append((at, obj.extent(i, at) - at, name, value))
        return rows, inserts
    finally:
        shutil.rmtree(work, ignore_errors=True)


def compile_vc6(options, toolchain, flags):
    """A RenderWare file's .bss symbols in order as (offset, size, name, value), the values worked out (vc6_value)."""
    os.makedirs(OUTPUT, exist_ok=True)
    work = tempfile.mkdtemp(prefix="bss-order.", dir=OUTPUT)
    try:
        flags = flags + (["/DNONMATCHING"] if options.nonmatching else []) + build.resolve_flags(options.flags.split())
        includes = [f"/I{vc7.winpath(path)}" for path in build.INCLUDES]
        result = vc7.run("CL.EXE", flags + includes + ["/Foorder.obj", vc7.winpath(os.path.abspath(options.source))],
                         work, toolchain)
        if result.returncode:
            sys.exit(result.stdout[-3000:] + result.stderr[-1000:])
        obj = coff.Object(os.path.join(work, "order.obj"))
        rows = []
        for i, section in enumerate(obj.sections):
            if section["name"] != ".bss":
                continue
            symbols = sorted((s["value"], s["name"]) for s in obj.symbols.values()
                             if s["section"] == i + 1 and not s["name"].startswith("."))
            for at, name in symbols:
                rows.append((at, obj.extent(i, at) - at, name, vc6_value(table_text(name))))
        return rows
    finally:
        shutil.rmtree(work, ignore_errors=True)


def explain(source, rows, candidates, value_of=name_value):
    """The original's .bss of the file, its runs and what would give it."""
    original = original_addresses(source)
    known = [(original[name], size, name, value) for at, size, name, value in rows if name in original]
    if not known:
        sys.exit("none of the file's .bss is in the map (run build.py first)")
    ours = runs_of([None if value is None else value & MASK for _, _, _, value in rows])
    our_run = {name: run for (_, _, name, _), run in zip(rows, ours)}
    start = min(a for a, _, _, _ in known)
    end = max(a + size for a, size, _, _ in known)
    # what else LINK's map has there, the other files' globals among ours (asm/'s data labels until it had none left)
    import linkmap

    labels_at = linkmap.by_address(linkmap.MATCHING, statics=True) if os.path.exists(linkmap.MATCHING) else {}
    defined = {a for a, _, _, _ in known}
    sequence = [(a, size, name, value) for a, size, name, value in known]
    inside = [(a, a + size) for a, size, _, _ in known]
    for a in sorted(labels_at):
        # a label inside one of ours is a field's or an element's
        if start <= a < end and not any(lo <= a < hi for lo, hi in inside):
            sequence.append((a, None, "/".join(labels_at[a]), None))
    sequence.sort()
    buckets = [None if value is None else value & MASK for _, _, _, value in sequence]
    runs = runs_of(buckets)
    print(f"the original's .bss of the file, {start:x}-{end:x}: {max(r for r in runs if r is not None) + 1} runs "
          f"(ours has {max([r for r in ours if r is not None] or [0]) + 1})")
    print(f"{'original':>8}  {'bucket':>6}  {'run':>3}  {'ours':>4}  name")
    windows = []
    for i, (a, size, name, value) in enumerate(sequence):
        if value is None and size is None:
            # a label we don't define: what its name's bucket could be for the run it's in to stay rising
            before = next((buckets[j] for j in range(i - 1, -1, -1) if buckets[j] is not None), 0)
            after_i = next((j for j in range(i + 1, len(sequence)) if buckets[j] is not None), None)
            after = buckets[after_i] if after_i is not None else MASK
            if after_i is not None and runs[after_i] != next((runs[j] for j in range(i - 1, -1, -1)
                                                                if runs[j] is not None), 0):
                window = f"{before:x}-3ff, or 0-{after:x} in the next run"
            else:
                window = f"{before:x}-{after:x}"
            windows.append((a, name, before, after, after_i is not None and window.startswith(f"{before:x}-3ff")))
            print(f"{a:8x}  {'':>6}  {'':>3}  {'':>4}  {name}  (not ours: a name with a bucket {window})")
            continue
        run = runs[i]
        note = ""
        if run is not None and our_run.get(name) is not None and run != our_run[name]:
            note = ("  needs an initialiser (or another name, or a label before it does)"
                    if run > our_run[name] and our_run[name] == 0 else
                    "  has an initialiser the original's hasn't" if run == 0 else f"  run {run}, ours {our_run[name]}")
        print(f"{a:8x}  {'' if value is None else f'{value & MASK:6x}':>6}  {'' if run is None else run:>3}  "
              f"{'' if our_run.get(name) is None else our_run[name]:>4}  {name}{note}")
    # what breaks a run: a symbol whose bucket is below the one before or above the one after it in the same run
    for i, (a, size, name, value) in enumerate(sequence):
        if value is None:
            continue
        prev = next((j for j in range(i - 1, -1, -1) if buckets[j] is not None), None)
        nxt = next((j for j in range(i + 1, len(sequence)) if buckets[j] is not None), None)
        lo = buckets[prev] if prev is not None else 0
        hi = buckets[nxt] if nxt is not None else MASK
        if (prev is not None and runs[prev] != runs[i]) or (nxt is not None and runs[nxt] != runs[i]):
            fits = {why: text for why, text in variants(name).items() if lo <= value_of(text) & MASK <= hi}
            for why, text in fits.items():
                print(f"  {name} {why} ({text}) would have bucket {value_of(text) & MASK:x}, between {lo:x} and {hi:x}")
    windows_index = {label: i for i, (_, label, _, _, _) in enumerate(windows)}
    for text in candidates:
        bucket = value_of(text) & MASK
        fit = [label for a, label, lo, hi, wraps in windows if (lo <= bucket <= hi) or (wraps and (bucket >= lo or bucket <= hi))]
        spans = []
        for label in fit:
            if spans and spans[-1][2] == windows_index[label] - 1:
                spans[-1][1:] = [label, windows_index[label]]
            else:
                spans.append([label, label, windows_index[label]])
        where = ", ".join(a if a == b else f"{a} to {b}" for a, b, _ in spans)
        print(f"candidate {text}: bucket {bucket:x}, fits {where or 'none of the labels'}")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("source", nargs="?")
    parser.add_argument("--nonmatching", action="store_true")
    parser.add_argument("--flags", default="")
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--explain", action="store_true")
    parser.add_argument("--candidate", action="append", default=[])
    parser.add_argument("--hash", nargs="+")
    parser.add_argument("--vc6", action="store_true", help="--hash with VC6's C1 (RenderWare's)")
    parser.add_argument("--pch", action="store_true")
    parser.add_argument("--no-pch", action="store_true")
    options = parser.parse_args()
    # the precompiled header as the build has it (none for a unit whose PrecompiledHeader is NotUsing), unless --no-pch
    listed = options.source and not build.uses_pch(options.source)
    options.pch = not options.no_pch and (options.pch or (build.pch_enabled() and not listed))
    if options.hash:
        value = vc6_value if options.vc6 else name_value
        for text in options.hash:
            print(f"{value(text) & MASK:4x} {value(text):6x} {text}")
        return
    if not options.source:
        parser.error("a source, or --hash")
    rows, inserts = compile_logged(options)
    if options.explain:
        vc6 = build.compiler(options.source)[0] != vc7.VC7
        explain(options.source, rows, options.candidate, vc6_value if vc6 else name_value)
        return
    original = original_addresses(options.source)
    print(f"{'offset':>8}  {'bucket':>6}  {'value':>6}  {'original':>8}  name")
    for at, size, name, value in rows:
        where = original.get(name)
        print(f"{at:8x}  {'' if value is None else f'{value & MASK:6x}':>6}  {'' if value is None else f'{value:6x}':>6}  "
              f"{'' if where is None else f'{where:8x}':>8}  {name}")
    if options.all:
        print("\nthe file scope's table, in insert order: bucket, value, name")
        for text, value in inserts:
            print(f"  {value & MASK:4x} {value:6x} {text}")


if __name__ == "__main__":
    main()
