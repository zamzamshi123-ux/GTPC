#!/usr/bin/env python3
"""Reads LINK 7.0's own map of a link (/MAP), which the tools read where they read the layout map build.py wrote from
its linker script before #4869 (build/obj/gta_sa.map).

usage: linkmap.py [<map>] [--statics]

LINK's map has a line for each public symbol of the link, then (after "Static symbols") one for each static one, in
address order:

     0001:00000000       _MD5Init                   00401000 f   00401000_MD5Init.obj

the section and offset, the COFF name as the object has it (a C name with its underscore, a C++ one decorated), the
address (Rva+Base), `f` for a function, `i` for an inline one, and the object, as `<library>:<member>` for one LINK
took out of a library (`rwcore:baimage.obj`, `LIBCMT:ctype.obj`) or the object's file name. Section 0000 is LINK's own
absolute symbols (`___ImageBase`...), and an object of `<common>`, `<absolute>` or `<linker-defined>` isn't a file.

build/link7/gta_sa.map is the matching link's (build.py's, link7.py --matching's), MATCHING here; the compact and the
normal exe have it as theirs, as postlink.py's passes move nothing. Without arguments this prints its publics, one
`address name object` line each (--statics: its static symbols too).
"""
import collections
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MATCHING = os.path.join(ROOT, "build", "link7", "gta_sa.map")
LINE = re.compile(r"^ ([0-9a-f]{4}):([0-9a-f]{8})\s+(\S+)\s+([0-9a-f]{8,16})((?: [fi])*)\s+(\S.*)$")
STATICS = " Static symbols"
Symbol = collections.namedtuple("Symbol", "section offset name address function object static")


def read(path=MATCHING, statics=False):
    """The map's symbols in its order, publics first, as Symbols; with statics, the static ones after them. Exits with
    a clear message when there's no map."""
    if not os.path.exists(path):
        sys.exit(f"no {os.path.relpath(path, ROOT)}: run tools/build.py first (it's LINK's map of the matching link)")
    found = []
    static = False
    with open(path, errors="replace") as f:
        for line in f:
            if line.startswith(STATICS):
                if not statics:
                    break
                static = True
                continue
            m = LINE.match(line.rstrip())
            if m:
                found.append(Symbol(int(m[1], 16), int(m[2], 16), m[3], int(m[4], 16), "f" in m[5], m[6].strip(),
                                    static))
    return found


def stem(symbol):
    """The object's file name without .obj, a library member's without its library: build.py's stem for an object of
    src/ (src_Game_Core_Entity), wherever LINK took it from (RenderWare's archives' members are named so too)."""
    name = symbol.object.rsplit(":", 1)[-1]
    return name[:-4] if name.lower().endswith(".obj") else name


def is_file(symbol):
    """Whether a symbol is an object's (a file's or a library member's), not LINK's own or a common."""
    return symbol.section != 0 and not symbol.object.startswith("<")


def addresses(path=MATCHING, statics=False):
    """{name: address} of the map's symbols defined in an object, the first where a name is there twice."""
    found = {}
    for symbol in read(path, statics):
        if is_file(symbol):
            found.setdefault(symbol.name, symbol.address)
    return found


def by_address(path=MATCHING, statics=False):
    """{address: [names]} of the map's symbols defined in an object, in the map's order."""
    found = collections.defaultdict(list)
    for symbol in read(path, statics):
        if is_file(symbol):
            found[symbol.address].append(symbol.name)
    return found


def main():
    args = sys.argv[1:]
    statics = "--statics" in args
    args = [a for a in args if a != "--statics"]
    if len(args) > 1 or any(a.startswith("-") for a in args):
        sys.exit(__doc__)
    for symbol in read(args[0] if args else MATCHING, statics):
        print(f"{symbol.address:08x} {symbol.name} {symbol.object}")


if __name__ == "__main__":
    main()
