#!/usr/bin/env python3
"""Writes the names of the game's functions and data, with their addresses, for other tools (a disassembler, a debugger).

usage: export-symbols.py [--format plain|ghidra|x64dbg] [--literals] [--demangle] [-o <file>]

The matching build is the compact exe byte for byte (build/gta_sa.exe and build/gta_sa_original.exe;
build/gta_sa_normal.exe, LINK's own link, has the same layout), so every function and datum it places is at the compact
exe's address: the list is one for the compact gta_sa.exe 1.0, the project's base, whose image base is 0x400000 (it
has no relocations). The names come from what the build places: the link's functions from src/ (by cl's name for them,
from LINK's map, build/link7/gta_sa.map) and its data sections from src/ (by the symbol each starts with, from the
map, the link's PDB and build.py's objects: tools/placed.py), tools/libraries/ (library code and data, by the
library's own symbol) and tools/report/functions.csv (the rest, by the name asm/ has for it). Where two say something of one
address, the opposite order is the order they win in: src/'s data, src/'s functions, the libraries, functions.csv. So
it needs a build (tools/build.py) first. Each name LINK's map has has to be where it says, or nothing is written: the
list can't drift from the exe. (config/matched/ and config/data/ listed src/'s functions and data until #4886.)

Names are the linker's: cl's decorated C++ names (`?Init@CGame@@SA_NPBD@Z`), as a PDB would have them, which IDA,
Ghidra and x64dbg all demangle themselves; a C name loses the underscore cl adds (`_RwEngineInit` is `RwEngineInit`).
What's still asm only has the name the asm has, which is often Android's: those are libGTASA's Itanium names, given
back their leading underscore (`_ZN6CGangs14SetGangWeaponsEsiii`) so the tools demangle them too. --demangle adds a
third column, after a tab, with the readable form, by llvm-undname and llvm-cxxfilt (from the devenv); the second
column stays the linker's name, as a demangled one has spaces in it.

Left out, as they aren't names: IDA's placeholders (`sub_`, `nullsub_`, `loc_`, `unk_`, `dword_`... and a bare
address), the asm's names for unwind funclets and empty stubs (`eh_unwind_`, `eh_handler_`, `dummy_`), cl's names that
hold a `$` (static-init guards, `$SG` strings), and a function's EH table (its data row has the function's name). A name
the naming rule invented, with a placeholder's address in it (`CTask_870290__getId`), is kept: it still says what the
function is. cl's string and floating constants (`??_C@...`, `__real@...`) are named from their bytes, not by the
source, so they're left out too unless --literals.

--format ghidra writes `name 0xaddress f|l` (f a function, l a label), what Ghidra's ImportSymbolsScript.py reads;
--format x64dbg writes an x64dbg script of `lbl address, "name"` lines. The default output is
build/gta_sa.symbols.config.txt (build/gta_sa.symbols.ghidra.txt, build/gta_sa.symbols.x64dbg.txt for the others).
Nothing the build makes is changed: build/gta_sa.symbols.txt is build.py's, which tools/linksymbols.py writes on every
build from these names, checked as here, and the other names LINK's map has (#4750, #4869).
"""
import csv
import glob
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# the original's functions (report.py's list) and the libraries' rows (libraries.py's), config/'s until #4886
FUNCTIONS = os.path.join(ROOT, "tools", "report", "functions.csv")
LIBRARIES = os.path.join(ROOT, "tools", "libraries")
# LINK's map of the matching link (linkmap.py)
MAP = os.path.join(ROOT, "build", "link7", "gta_sa.map")

# IDA's names for what it couldn't name, and the asm's for funclets and stubs: an address, not a name
PLACEHOLDER = re.compile(r"^(sub|nullsub|j_sub|loc|locret|unk|byte|word|dword|qword|off|flt|dbl|stru|asc|algn|"
                         r"eh_unwind|eh_handler|dummy)_[0-9a-fA-F]+(_\d+)?$|^[0-9a-fA-F]{6,8}$")
# cl's constants, named from their bytes
LITERAL = re.compile(r"^(\?\?_C@|__real@|__xmm@)")
# libGTASA's Itanium names, as the asm has them without their first underscore (some cut short by IDA)
ITANIUM = re.compile(r"^Z[NL]?\d|^ZN")


def rows(pattern):
    for path in sorted(glob.glob(pattern, recursive=True)):
        with open(path, newline="") as f:
            yield from csv.DictReader(f)


def linker_name(symbol):
    """A COFF symbol as the source says it: C's underscore off, C++'s decoration kept (the tools demangle it), and cl's
    constants as cl names them."""
    return symbol[1:] if symbol.startswith("_") and not LITERAL.match(symbol) else symbol


def map_name(symbol):
    """A COFF symbol as the map check compares it (check_map), without its first underscore, as ld's map listed it."""
    return symbol[1:] if symbol.startswith("_") else symbol


def asm_name(name):
    """A name of tools/report/functions.csv, or None for a placeholder."""
    if PLACEHOLDER.match(name):
        return None
    return "_" + name if ITANIUM.match(name) else name


def wanted(symbol, literals):
    return symbol and "$" not in symbol and not PLACEHOLDER.match(symbol) and (literals or not LITERAL.match(symbol))


def collect(literals):
    """{address: (name, the name as ld's map lists it, is a function)}."""
    found = {}
    for row in rows(FUNCTIONS):
        name = asm_name(row["name"])
        if name:
            found[int(row["address"], 16)] = (name, row["name"], True)
    libraries = sorted(path for path in glob.glob(os.path.join(LIBRARIES, "*.csv")) if os.path.basename(path) != "libraries.csv")
    for path in libraries:
        kind = os.path.basename(path)[:-4].rpartition("-")[2]
        if kind in ("references", "padding"):
            continue
        with open(path, newline="") as f:
            for row in csv.DictReader(f):
                if wanted(row["symbol"], literals):
                    found[int(row["address"], 16)] = (linker_name(row["symbol"]), map_name(row["symbol"]), kind != "data")
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import placed

    # src/'s functions, one name an address (placed.by_address), and its data sections but those named after a
    # function (an exception table)
    functions = {function.name for function in placed.functions(MAP)}
    for address, function in placed.by_address(MAP).items():
        if wanted(function.name, True):
            found[address] = (linker_name(function.name), map_name(function.name), True)
    for datum in placed.Link(MAP).data():
        if datum.name not in functions and wanted(datum.name, literals):
            found[datum.address] = (linker_name(datum.name), map_name(datum.name), False)
    return found


def check_map(found, path=MAP):
    """Every name LINK's map has where the map has it, or the reasons it isn't: at an address the map has it at, as a
    public or as a static (two objects can each have a static of one name, as Entity.cpp's and Vehicle.cpp's
    SetCompAlphaCB). A name is compared as map_name gives it, without a COFF name's first underscore."""
    if not os.path.exists(path):
        print(f"no {os.path.relpath(path, ROOT)}: not checked against the link (run tools/build.py first to check)")
        return []
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import linkmap

    listed = {}
    for symbol in linkmap.read(path, statics=True):
        if linkmap.is_file(symbol):
            listed.setdefault(map_name(symbol.name), set()).add(symbol.address)
    wrong = [f"{name} is at {address:08x} here and at {', '.join(f'{a:08x}' for a in sorted(listed[listed_as]))} "
             "in the map"
             for address, (name, listed_as, _) in sorted(found.items())
             if listed_as in listed and address not in listed[listed_as]]
    checked = sum(1 for _, listed_as, _ in found.values() if listed_as in listed)
    print(f"{checked} of the names are in {os.path.relpath(path, ROOT)}, {len(wrong)} elsewhere than here")
    return wrong


def demangled(names):
    """{name: its readable form} for the decorated ones, by llvm-undname (MSVC) and llvm-cxxfilt (Itanium)."""
    readable = {}
    for tool, kind in (("llvm-undname", "?"), ("llvm-cxxfilt", "_Z")):
        exe = shutil.which(tool) or os.path.join(ROOT, ".devenv", "profile", "bin", tool)
        if not os.path.exists(exe):
            sys.exit(f"--demangle needs {tool} (it's in the devenv)")
        todo = sorted(n for n in names if n.startswith(kind))
        out = subprocess.run([exe], input="\n".join(todo) + "\n", capture_output=True, text=True).stdout
        if tool == "llvm-undname":
            # each name echoed, then its result, then a blank line; a name it can't read has only the echo (the error
            # goes to stderr, and it exits 1)
            blocks = [block.split("\n") for block in out.split("\n\n")]
            readable.update((b[0], b[1]) for b in blocks if len(b) > 1 and b[1])
        else:
            # one result a line, a name it can't read as it is
            readable.update((n, r) for n, r in zip(todo, out.split("\n")) if r != n)
    return readable


def main():
    args = sys.argv[1:]
    style = args[args.index("--format") + 1] if "--format" in args else "plain"
    if style not in ("plain", "ghidra", "x64dbg"):
        sys.exit(__doc__)
    suffix = "" if style == "plain" else "." + style
    output = args[args.index("-o") + 1] if "-o" in args else os.path.join(ROOT, "build", f"gta_sa.symbols{suffix or '.config'}.txt")

    found = collect("--literals" in args)
    wrong = check_map(found)
    if wrong:
        sys.exit("\n".join(wrong[:20]) + f"\n{len(wrong)} names aren't where the build puts them: nothing written")
    readable = demangled({n for n, _, _ in found.values()}) if "--demangle" in args and style == "plain" else {}

    os.makedirs(os.path.dirname(os.path.abspath(output)), exist_ok=True)
    with open(output, "w", newline="\n") as f:
        for address, (name, _, function) in sorted(found.items()):
            if style == "ghidra":
                f.write(f"{name} 0x{address:08x} {'f' if function else 'l'}\n")
            elif style == "x64dbg":
                f.write(f'lbl {address:08x}, "{name}"\n')
            else:
                f.write(f"{address:08x} {name}" + (f"\t{readable[name]}" if name in readable else "") + "\n")
    functions = sum(1 for _, _, function in found.values() if function)
    shown = os.path.relpath(output, ROOT) if os.path.abspath(output).startswith(ROOT + os.sep) else output
    print(f"{shown}: {functions} functions, {len(found) - functions} data")


if __name__ == "__main__":
    main()
