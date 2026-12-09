#!/usr/bin/env python3
"""The passes that make LINK 7.0's link of the game (build.py, #3737) the compact exe, in order.

usage: postlink.py IN_EXE MAP OUT_EXE [--objects DIR]... [--compact]

What no linker gives, as two C programs that cl 13 and LINK 7.0 build from deps/ (#4822, form B and the user's option
2 of 2026-12-03), so that the compact exe's post-build steps run no Python: the patcher, tools/postlink/postlink.c
(build_patcher, into build/postlink/; VS.NET 2002's postlink project builds it with its own cl 13), and the SecuROM
pass, tools/securom/securom.c, which links capstone's C library built from its release's source
(thirdparty/capstone-5.0.9, prepared with its C89 patches; build_securom, into build/securom/; VS.NET 2002's capstone
and securom projects). The patcher reads only what's checked in beside it in tools/postlink/ (iat.txt,
delay-names.txt, pe-header.bin), and runs:

1. **iat**: the dump's IAT, iat.txt's values, over the linker's, each slot checked to be the same import.
2. **delay names**: the padding of the delay-load hint/name table, the two bytes after the odd-length names, which
   are what was in the original's linker's buffer (LINK 7.0 writes `R` or `*`), as delay-names.txt has them.
3. **debug records**: LINK 7.0's /DEBUG records, the debug directory and the CodeView record, zeroed as the original's
   are.
4. **header**: the game's headers, tools/postlink/pe-header.bin, which the dump has and no linker writes. They describe
   the original's layout: where the link's sections aren't at the same addresses, it says so, as the result can't be
   the game's.
5. **truncate**: the file ends where the game's headers say its last section does (ld wrote the uninitialised data
   into the file until #4478; LINK doesn't).

Then **securom** (tools/securom/securom.c, securom.py's pass in C, byte for byte: securom.py --check-tool compares
them): SecuROM's re-encoding of the dual and equivalent functions tools/securom/securom.csv passes, for the compact exe only.
It needs each one's address and how much of its slot is cl's code. LINK's map only has its symbol and object, so the
size is its COMDAT's code (coff.code_size) in that object, found in the --objects folders by the map's name for it:
build.py's stem (src_Game_..._File.obj), the file's own (File.obj, as an IDE names it), or a library member's name
(game:File.obj). A public function is taken from whichever object LINK kept its COMDAT from, another file's inline copy
too. The C pass finds each function by its address in the map (the matching link's are at their original ones);
securom.py's own pass, which check-relocation.py's moved link takes (run(header=False)), finds them by name and
rewrites them wherever the map has them. It runs on the patcher's output, whose game headers map the file as the
link's own did, the layout being the original's.

The patcher's data is hand-kept, each file saying how it was made. Until #4886 the patcher's passes were also here in
Python (iat.py, fix-pe-header.py and postlink.py's own), --regenerate wrote the data from config/import-tables.csv,
config/libraries/imports-padding.csv and the import libraries (imports.py), and --check held the patcher to the Python
passes byte for byte; the build's sha256 is the check now. run(header=False), check-relocation.py's moved link's, runs
the patcher with /noheader: the link keeps its own headers, and securom.py's pass reads its section table.

--compact compares each rewritten slot with deps/compact/gta_sa_compact.exe's, when it's there, so a wrong one is
named (build.py does this; it means nothing where functions moved). The result is compared with link/gta_sa.sha256,
and the exit status is 1 if it isn't that or a pass failed. A pass that refuses the link (the iat, where its IAT isn't
the original's imports in their order) stops it, 

The normal exe is LINK's link as it is, with no pass (the user's ruling of 2026-12-02, #4822). ld's link wasn't an
exe without the passes, so until #4478 its normal exe had every pass but the SecuROM one and a check (--normal).

tools/build.py runs the passes through run() on its link for the compact exe. The patcher runs natively on Windows
and through wine elsewhere, so this runs as a Visual Studio post-build step on Windows as it does here
(ide/README.md).
"""
import argparse
import hashlib
import os
import re
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build  # noqa: E402
import coff  # noqa: E402
import vc7  # noqa: E402

ROOT = build.ROOT
# the patcher (#4822, form B): the iat, delay names, debug records, header and truncate passes in C, from the data
# beside it
PATCHER_SOURCE = os.path.join(ROOT, "tools", "postlink", "postlink.c")
PATCHER_FOLDER = os.path.join(ROOT, "build", "postlink")
PATCHER = os.path.join(PATCHER_FOLDER, "postlink.exe")
# its data files, hand-kept (each says how it was made)
DATA = os.path.join(ROOT, "tools", "postlink")
# cl 13's flags for it: plain C, its C runtime (LIBC) as cl's default, nothing else
PATCHER_CL_FLAGS = ["/nologo", "/O2", "/W4", "/c"]
PATCHER_LINK_FLAGS = ["/NOLOGO", "/SUBSYSTEM:CONSOLE"]
# the SecuROM pass (#4822, the user's option 2 of 2026-12-03): tools/securom/securom.c, linked with capstone's C library
# (capstone.lib), each built by cl 13 and LINK 7.0 (LIB for the library) from deps/, in the root, into SECUROM_FOLDER.
# Paths are from the root, with backslashes, as the IDE projects have them (tools/gen-ide.py)
SECUROM_SOURCE = r"tools\securom\securom.c"
SECUROM_FOLDER = r"build\securom"
SECUROM = SECUROM_FOLDER + r"\securom.exe"
CAPSTONE_LIBRARY = SECUROM_FOLDER + r"\capstone.lib"
# capstone 5.0.9, the release securom.py's Python capstone is: thirdparty/capstone-5.0.9 as it came (its .inc tables
# are compiled from there) and its prepared copy with thirdparty/patches/capstone-5.0.9 applied (tools/libsource.py)
CAPSTONE_UPSTREAM = r"thirdparty\capstone-5.0.9"
CAPSTONE = r"thirdparty\prepared\capstone-5.0.9"
# its x86 disassembler's files, from CAPSTONE (capstone's own x86-only build, Intel syntax only)
CAPSTONE_SOURCES = [
    "cs.c", "MCInst.c", "MCInstrDesc.c", "MCRegisterInfo.c", "Mapping.c", "SStream.c", "utils.c",
    r"arch\X86\X86Disassembler.c", r"arch\X86\X86DisassemblerDecoder.c", r"arch\X86\X86IntelInstPrinter.c",
    r"arch\X86\X86InstPrinterCommon.c", r"arch\X86\X86Mapping.c", r"arch\X86\X86Module.c",
]
# capstone's configuration as its own MSVC project has it (CAPSTONE_HAS_X86 only, the system's malloc, no AT&T syntax),
# and what cl 13's C hasn't: inline (__inline) and vsnprintf (_vsnprintf). /W1 and /wd4616 keep its warnings
# (C4244's conversions, C4616's pragma for a newer compiler's warning) out of the IDEs' error lists. CAPSTONE first: its patched headers and our
# stdint.h; then upstream's arch\X86, which has the .inc tables the prepared copy leaves out
CAPSTONE_CL_FLAGS = ["/nologo", "/O2", "/W1", "/wd4616", "/c", "/Dinline=__inline", "/Dvsnprintf=_vsnprintf", "/DCAPSTONE_HAS_X86",
                     "/DCAPSTONE_USE_SYS_DYN_MEM", "/DCAPSTONE_X86_ATT_DISABLE", rf"/I{CAPSTONE}\include",
                     rf"/I{CAPSTONE}", rf"/I{CAPSTONE_UPSTREAM}\arch\X86"]
SECUROM_CL_FLAGS = ["/nologo", "/O2", "/W4", "/c", rf"/I{CAPSTONE}\include", rf"/I{CAPSTONE}"]
SECUROM_LINK_FLAGS = ["/NOLOGO", "/SUBSYSTEM:CONSOLE"]
# what the C pass prints for a function it can't rewrite
SECUROM_FAILED = re.compile(r"^the SecuROM pass can't rewrite ([0-9a-f]+): (.*)$")
# a symbol of LINK's map: section:offset, name, address, f for a function, and the object (or lib:member)
BACKSLASH = "\\"
LINK_SYMBOL = re.compile(r"^ [0-9a-f]{4}:[0-9a-f]{8}\s+(\S+)\s+([0-9a-f]{8}) (?:f )?(?:i )?\s*(\S+)$")


def link_functions(path):
    """LINK's map's symbols as {name: (object, address)} for a public one and {(name, object): (object, address)} for
    a static one, the object as the map spells it (lib:member.obj for a library's member), lowercased."""
    found, static = {}, False
    with open(path, errors="replace") as f:
        for line in f:
            if line.startswith(" Static symbols"):
                static = True
            m = LINK_SYMBOL.match(line.rstrip())
            if m:
                found.setdefault((m[1], m[3].lower()) if static else m[1], (m[3].lower(), int(m[2], 16)))
    return found


def object_names(source):
    """What LINK's map calls the object of a file of src/: build.py's stem, or the file's own name (an IDE's)."""
    return [source.replace("/", "_").rsplit(".", 1)[0].lower() + ".obj",
            os.path.basename(source).rsplit(".", 1)[0].lower() + ".obj"]


def link_layout(path_map, table, folders):
    """For LINK's map: where each function of the table is linked, by its original address, and how much of it is cl's
    code, by that address: its COMDAT's code (coff.code_size), from the object the map has it from. A public one can
    be another object's inline copy (LINK keeps the first object's), a static one is its own file's."""
    symbols = link_functions(path_map)
    # the table's rows (securom.read_table), which say each function's symbol and source
    rows = table
    files = {}
    for folder in folders:
        for name in os.listdir(folder):
            files.setdefault(name.lower(), os.path.join(folder, name))
    objects, at, sizes = {}, {}, {}
    for address in table:
        name = rows[address]["symbol"]
        found = symbols.get(name) or next(
            (symbols[name, obj] for obj in object_names(rows[address]["source"]) if (name, obj) in symbols), None)
        # a library's member is lib:member.obj in the map, and its object is in a folder by its own name
        if found is None or found[0].split(":")[-1] not in files:
            continue
        obj, linked = found
        if obj not in objects:
            objects[obj] = coff.Object(files[obj.split(":")[-1]])
        section = next((s["section"] for s in objects[obj].symbols.values() if s["name"] == name and s["section"] > 0),
                       None)
        if section is not None:
            at[address] = linked
            sizes[linked] = objects[obj].code_size(section - 1)
    return at, sizes


def build_patcher():
    """Builds the patcher with cl 13 and LINK 7.0 from deps/ (through wine on Linux) into build/postlink/, unless it's
    there from the same source already. Returns its path."""
    with open(PATCHER_SOURCE, "rb") as f:
        digest = hashlib.sha256(f.read() + " ".join(PATCHER_CL_FLAGS + PATCHER_LINK_FLAGS).encode()).hexdigest()
    stamp = PATCHER + ".sha256"
    if os.path.exists(PATCHER) and os.path.exists(stamp) and open(stamp).read() == digest:
        return PATCHER
    os.makedirs(PATCHER_FOLDER, exist_ok=True)
    # a folder of the process's own, then renamed: two builds at once don't write one file
    work = os.path.join(PATCHER_FOLDER, f"work-{os.getpid()}")
    shutil.rmtree(work, ignore_errors=True)
    os.makedirs(work)
    try:
        result = vc7.run("CL.EXE", PATCHER_CL_FLAGS + [vc7.winpath(PATCHER_SOURCE)], work)
        if result.returncode or not os.path.exists(os.path.join(work, "postlink.obj")):
            sys.exit(f"cl couldn't compile tools/postlink/postlink.c:\n{result.stdout}{result.stderr}")
        result = vc7.run("LINK.EXE", PATCHER_LINK_FLAGS + ["/OUT:postlink.exe", "postlink.obj"], work)
        if result.returncode or not os.path.exists(os.path.join(work, "postlink.exe")):
            sys.exit(f"LINK couldn't link the patcher:\n{result.stdout}{result.stderr}")
        os.replace(os.path.join(work, "postlink.exe"), PATCHER)
        with open(stamp, "w") as f:
            f.write(digest)
    finally:
        shutil.rmtree(work, ignore_errors=True)
    return PATCHER


def securom_commands():
    """The SecuROM pass's build, in the root: [(tool, args)], capstone's objects into SECUROM_FOLDER\\capstone,
    capstone.lib, securom.obj and securom.exe (the IDEs' too, tools/gen-ide.py)."""
    objects = SECUROM_FOLDER + "\\capstone"
    return [
        ("CL.EXE", CAPSTONE_CL_FLAGS + [f"/Fo{objects}\\"] + [f"{CAPSTONE}\\{s}" for s in CAPSTONE_SOURCES]),
        ("LIB.EXE", ["/NOLOGO", f"/OUT:{CAPSTONE_LIBRARY}"]
         + [f"{objects}\\{s.rsplit(BACKSLASH, 1)[-1][:-2]}.obj" for s in CAPSTONE_SOURCES]),
        ("CL.EXE", SECUROM_CL_FLAGS + [f"/Fo{SECUROM_FOLDER}\\securom.obj", SECUROM_SOURCE]),
        ("LINK.EXE", SECUROM_LINK_FLAGS + [f"/OUT:{SECUROM}", f"{SECUROM_FOLDER}\\securom.obj", CAPSTONE_LIBRARY]),
    ]


def securom_inputs():
    """Every file the SecuROM pass's build reads, from the root with backslashes: securom.c, capstone's prepared copy
    and upstream's .inc tables."""
    found = [SECUROM_SOURCE]
    for base, pattern in ((CAPSTONE, None), (CAPSTONE_UPSTREAM + "\\arch\\X86", ".inc")):
        top = os.path.join(ROOT, *base.split(BACKSLASH))
        for folder, directories, names in os.walk(top):
            directories.sort()
            for name in sorted(names):
                if (pattern is None and name.endswith((".c", ".h"))) or (pattern and name.endswith(pattern)):
                    found.append(os.path.relpath(os.path.join(folder, name), ROOT).replace(os.sep, BACKSLASH))
    return found


def build_securom():
    """Builds the SecuROM pass with cl 13, LIB and LINK 7.0 from deps/ (through wine on Linux) into build/securom/,
    unless it's there from the same files and flags already. Returns its path."""
    digest = hashlib.sha256()
    for tool, args in securom_commands():
        digest.update(tool.encode() + b"\0" + " ".join(args).encode() + b"\0")
    for path in securom_inputs():
        with open(os.path.join(ROOT, *path.split(BACKSLASH)), "rb") as f:
            digest.update(path.encode() + b"\0" + hashlib.sha256(f.read()).digest())
    folder = os.path.join(ROOT, *SECUROM_FOLDER.split(BACKSLASH))
    exe = os.path.join(ROOT, *SECUROM.split(BACKSLASH))
    stamp = exe + ".sha256"
    if os.path.exists(exe) and os.path.exists(stamp) and open(stamp).read() == digest.hexdigest():
        return exe
    os.makedirs(os.path.join(folder, "capstone"), exist_ok=True)
    if os.path.exists(stamp):
        os.remove(stamp)
    for tool, args in securom_commands():
        result = vc7.run(tool, args, ROOT)
        if result.returncode:
            sys.exit(f"{tool} failed building the SecuROM pass:\n{result.stdout[-3000:]}{result.stderr[-1000:]}")
    with open(stamp, "w") as f:
        f.write(digest.hexdigest())
    return exe


def run_securom(output, path_map, folders, compact=False, securom=None, log=print, dump=None):
    """The C SecuROM pass over output in place (tools/securom/securom.c). securom: an exe built elsewhere (the IDE's),
    else build_securom's. compact: compare each slot with the compact exe's (build.ORIGINAL). Returns why it couldn't
    rewrite a function, for those it couldn't."""
    securom = securom or build_securom()
    vc7.keep_server()
    command = [securom, vc7.winpath(output), vc7.winpath(path_map), vc7.winpath(ROOT)]
    for folder in folders:
        command += ["--objects", vc7.winpath(folder)]
    if compact:
        command += ["--compact", vc7.winpath(build.ORIGINAL)]
    if dump:
        command += ["--dump-ml", vc7.winpath(dump)]
    if not vc7.WINDOWS:
        command.insert(0, "wine")
    result = subprocess.run(command, env=vc7.env(), capture_output=True, text=True, errors="replace")
    failed, rewrote = {}, False
    for line in result.stdout.splitlines():
        m = SECUROM_FAILED.match(line.rstrip())
        if m:
            failed[int(m[1], 16)] = m[2]
        elif line.startswith("the SecuROM pass rewrote "):
            rewrote = True
    if not rewrote:
        sys.exit(f"the SecuROM pass failed ({result.returncode}): {result.stdout[-1000:]}{result.stderr[-1000:]}")
    return failed


def run_patcher(linked, output, patcher=None, log=print, header=True):
    """The patcher's passes, from linked to output: the iat, delay names, debug records, header and truncate (without
    header, the last two left out: /noheader). patcher: an exe built elsewhere (the IDE's project), else
    build_patcher's. Exits if it refuses the link."""
    patcher = patcher or build_patcher()
    vc7.keep_server()
    command = [patcher, vc7.winpath(linked), vc7.winpath(output), vc7.winpath(DATA)] + ([] if header else ["/noheader"])
    if not vc7.WINDOWS:
        command.insert(0, "wine")
    result = subprocess.run(command, env=vc7.env(), capture_output=True, text=True, errors="replace")
    for line in result.stdout.splitlines():
        log(line)
    if result.returncode:
        sys.exit(result.stderr.strip() or f"the patcher failed ({result.returncode})")


def securom_pass(output, path_map, rewritten, compact, folders, log):
    """securom.py's SecuROM pass over output in place, for a link that may have moved functions (check-relocation.py's,
    run(header=False)). Returns why it couldn't rewrite a function, for those."""
    import securom

    if not rewritten:
        return {}
    at, sizes = link_layout(path_map, rewritten, folders)
    moved = sum(at[address] != address for address in at)
    if moved:
        log(f"{moved} of the SecuROM pass's {len(rewritten)} functions are elsewhere than the original's "
            "address: the pass rewrites them there")
    return securom.apply(output, rewritten, securom.function_sizes(rewritten), sizes, compact, moves=at.get)


def run(linked, path_map, output, rewritten, compact=None, folders=(), log=print, header=True, patcher=None,
        securom=None):
    """The passes, from linked (with its map) to output. rewritten has the SecuROM pass's rows by address (empty, or
    None, for none). Returns why the pass couldn't rewrite a function, for those it couldn't.

    The build's: the patcher (tools/postlink/postlink.c, cl-built: the iat, delay names, debug records, header and
    truncate), then the SecuROM pass on its output (tools/securom/securom.c, cl-built), which the game's headers
    describe as they do the link when it has the original's layout. patcher and securom: the IDE's builds of them,
    else build_patcher's and build_securom's.

    Without header (the link keeps its own headers and length, so a link with another layout can be compared by
    address: check-relocation.py's moved link), the patcher runs with /noheader and securom.py's own SecuROM pass
    after it, which finds each function by name wherever the map has it. (Until #4886 the patcher's passes were also
    here in Python, for that and for postlink.py --check.)"""
    run_patcher(linked, output, patcher, log, header)
    if not header:
        return securom_pass(output, path_map, rewritten, compact, folders, log)
    if not rewritten:
        return {}
    return run_securom(output, path_map, folders, compact is not None, securom, log)


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("linked")
    parser.add_argument("map")
    parser.add_argument("output")
    parser.add_argument("--objects", action="append", default=[])
    parser.add_argument("--compact", action="store_true")
    options = parser.parse_args()
    import securom

    rewritten = securom.linked(securom.read_table())
    failed = run(options.linked, options.map, options.output, rewritten,
                 build.read_original() if options.compact else None, options.objects)
    for address, why in sorted(failed.items()):
        print(f"the SecuROM pass can't rewrite {address:x}: {why}")
    print(f"the SecuROM pass rewrote {len(rewritten) - len(failed)} of {len(rewritten)} functions")
    with open(options.output, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    if digest != build.wanted(build.TARGET):
        sys.exit(f"{options.output} isn't {os.path.relpath(build.TARGET, ROOT)}'s: sha256 {digest}")
    print(f"{options.output} matches {os.path.relpath(build.TARGET, ROOT)}")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
