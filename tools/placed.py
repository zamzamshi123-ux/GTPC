#!/usr/bin/env python3
"""What the matching link placed from src/'s objects, and where: its functions, by name and address, and its data
sections, by the symbol each starts with. They're read from the link itself, as the build is the compact exe byte for
byte (#4886): every address LINK gave is the original's. It replaced config/matched/ and config/data/, which said the
same as lists kept by hand.

usage: placed.py [--data]      prints `address name source` for each function (--data: each data section)

- **functions** (functions()): LINK's map of the matching link (build/link7/gta_sa.map, linkmap.py), each function
  symbol an object of src/ defines: its address, its name as the object has it, and the file of src/ it's compiled
  from (the object's stem, src_Game_Core_Entity of src/Game/Core/Entity.cpp; RenderWare's archives' members are named
  so too). One LINK took from another object (an inline function's COMDAT) is that object's.
- **slots** (Link.slot()): how far each function's slot goes, padding included: to the next section contribution of
  the link (the PDB's, LINK's /DEBUG output, which has one for each section of each object it placed) or the next
  function of the map, whichever comes first (a file of src/ written in assembly has several functions in one
  section).
- **data** (Link.data()): each data section of an object of src/ the link placed (.rdata, .data, .bss, .CRT$XCU, an
  exception table), by the symbol at its start, and the common symbols those objects declare (LINK's map has those
  as <common>). The map only lists data that's public; a section is found from its PDB contribution (by its size, its
  bytes' CRC and its kind, within its object's contributions), from a symbol of the map in it, or, where identical
  sections tie, by where their relocations go in LINK's exe.

Run tools/build.py first: everything here is its link's (build/link7/, build/src/).
"""
import bisect
import collections
import os
import struct
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import coff  # noqa: E402
import linkmap  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# build.py's objects of src/ (build.SRC_OBJ) and LINK's exe of the matching link, as the patcher hasn't touched it
OBJECTS = os.path.join(ROOT, "build", "src")
EXE = os.path.join(ROOT, "build", "link7", "gta_sa.exe")
SOURCE_PREFIX = "src_"
SOURCES = (".c", ".cpp", ".asm")
# COFF's section flags: what a section holds and how it's mapped, which a PDB contribution also says
KIND = 0xE00000E0
UNINITIALIZED = 0x80
REMOVE = 0x800
DIR32 = 0x06
REL32 = 0x14
STATIC = 3
EXTERNAL = 2

Function = collections.namedtuple("Function", "address name source static")
Datum = collections.namedtuple("Datum", "address name source size")


def source_stems():
    """{stem lowercased: file of src/} for every C, C++ and asm file of src/, by build.py's name for its object."""
    found = {}
    for folder, _, names in os.walk(os.path.join(ROOT, "src")):
        for name in names:
            if name.endswith(SOURCES):
                source = os.path.relpath(os.path.join(folder, name), ROOT).replace(os.sep, "/")
                found[source.replace("/", "_").rsplit(".", 1)[0].lower()] = source
    return found


def stem_of(source):
    """build.py's name for a file of src/'s object (archives.stem)."""
    return source.replace("/", "_").rsplit(".", 1)[0]


def is_source(symbol):
    """Whether a symbol of the map is an object of src/'s."""
    return linkmap.is_file(symbol) and linkmap.stem(symbol).lower().startswith(SOURCE_PREFIX)


def functions(path=linkmap.MATCHING):
    """Every function symbol of the map an object of src/ defines, as Functions, in the map's order (publics, then
    statics). Two names at one address (a scalar and a vector deleting destructor cl folded) are both there."""
    stems = source_stems()
    found = []
    for symbol in linkmap.read(path, statics=True):
        if symbol.function and is_source(symbol):
            source = stems.get(linkmap.stem(symbol).lower())
            if source:
                found.append(Function(symbol.address, symbol.name, source, symbol.static))
    return found


def by_address(path=linkmap.MATCHING):
    """{address: Function}, one name an address: of two, cl's scalar deleting destructor (??_G), which the vtables
    name, over the vector one (??_E) folded into it."""
    found = {}
    for function in functions(path):
        if function.address not in found or function.name.startswith("??_G"):
            found[function.address] = function
    return found


def sections_of(data):
    """(address, end) of each section of a PE image, in order."""
    pe = struct.unpack_from("<I", data, 0x3c)[0]
    count, optional = struct.unpack_from("<H", data, pe + 6)[0], struct.unpack_from("<H", data, pe + 20)[0]
    base = struct.unpack_from("<I", data, pe + 24 + 28)[0]
    found = []
    for i in range(count):
        at = pe + 24 + optional + 40 * i
        size, address, raw_size, raw = struct.unpack_from("<IIII", data, at + 8)
        found.append((base + address, base + address + max(size, raw_size), raw, raw_size))
    return base, found


def pdb_streams(path):
    """A PDB's (MSF 7.00's) streams, as bytes."""
    with open(path, "rb") as f:
        data = f.read()
    if not data.startswith(b"Microsoft C/C++ MSF 7.00\r\n\x1aDS\0\0\0"):
        sys.exit(f"{os.path.relpath(path, ROOT)} isn't a PDB that LINK 7.0 writes")
    block, _, _, size, _, where = struct.unpack_from("<IIIIII", data, 32)
    count = (size + block - 1) // block
    blocks = struct.unpack_from(f"<{count}I", data, where * block)
    directory = b"".join(data[b * block:(b + 1) * block] for b in blocks)[:size]
    n = struct.unpack_from("<I", directory)[0]
    sizes = struct.unpack_from(f"<{n}I", directory, 4)
    at = 4 + 4 * n
    streams = []
    for length in sizes:
        if length == 0xffffffff:
            streams.append(b"")
            continue
        k = (length + block - 1) // block
        numbers = struct.unpack_from(f"<{k}I", directory, at)
        at += 4 * k
        streams.append(b"".join(data[b * block:(b + 1) * block] for b in numbers)[:length])
    return streams


def contributions(path):
    """The PDB's section contributions (its DBI stream's), as {module's stem lowercased: [(section number, offset, size,
    characteristics, data CRC)]}: the module's file name without .obj, a library member's without its library."""
    dbi = pdb_streams(path)[3]
    modules_size, contributions_size = struct.unpack_from("<ii", dbi, 24)
    names, at, end = [], 64, 64 + modules_size
    while at < end:
        # a module's record: 4 bytes, its first contribution (28), flags, stream, 3 sizes, files, padding, 3 offsets,
        # then its name and its object's (or library's) name
        name_at = at + 4 + 28 + 4 + 12 + 4 + 12
        stop = dbi.index(b"\0", name_at)
        name = dbi[name_at:stop].decode("latin-1")
        stop = dbi.index(b"\0", stop + 1)
        at = (stop + 1 + 3) & ~3
        name = name.replace("/", "\\").rsplit("\\", 1)[-1]
        names.append(name[:-4].lower() if name.lower().endswith(".obj") else name.lower())
    version = struct.unpack_from("<I", dbi, end)[0]
    # V2 records have the COFF section's index in the object too
    size = 32 if version == 0xeffe0000 + 20140516 else 28
    found = collections.defaultdict(list)
    for at in range(end + 4, end + contributions_size, size):
        number, _, offset, length, characteristics, module, _, crc = struct.unpack_from("<HHiiIHHI", dbi, at)
        found[names[module]].append((number, offset, length, characteristics, crc))
    return found


def crc(data):
    """The CRC a PDB contribution has of its section's bytes: CRC-32 from 0, with no final inversion."""
    return zlib.crc32(data, 0xffffffff) ^ 0xffffffff


class Link:
    """The matching link's layout: build/link7/gta_sa.map, its PDB, LINK's exe and build.py's objects."""

    def __init__(self, map_path=linkmap.MATCHING, objects=OBJECTS, exe=EXE, pdb=None):
        self.map_path, self.objects_folder, self.exe = map_path, objects, exe
        self.pdb = pdb or self.pdb_of(map_path)
        with open(exe, "rb") as f:
            self.image = f.read()
        self.base, self.pe_sections = sections_of(self.image)
        self.parts = contributions(self.pdb)
        starts = {self.pe_sections[number - 1][0] + offset
                  for parts in self.parts.values() for number, offset, length, _, _ in parts if length}
        self.function_starts = sorted({f.address for f in functions(map_path)})
        self.starts = sorted(starts)
        self._objects, self._placed, self._map_symbols = {}, {}, None

    @staticmethod
    def pdb_of(map_path):
        """The PDB LINK wrote with a map: its /PDB name has build/link7's long run of underscores (link7.py)."""
        folder, stem = os.path.dirname(map_path), os.path.basename(map_path)[:-4]
        found = sorted(name for name in os.listdir(folder) if name.startswith(stem + "_") and name.endswith(".pdb"))
        if not found:
            sys.exit(f"no PDB of {os.path.relpath(map_path, ROOT)} in {os.path.relpath(folder, ROOT)}: run tools/build.py "
                     "first (LINK writes it with the map)")
        return os.path.join(folder, found[0])

    def section_end(self, address):
        """Where the section an address is in ends, as a slot sees it: at the next section's start (the original's
        _rwcseg runs on to .rdata's page, past its own size), or its own end for the last."""
        for i, (start, end, _, _) in enumerate(self.pe_sections):
            if start <= address < end:
                return self.pe_sections[i + 1][0] if i + 1 < len(self.pe_sections) else end
        return address

    def slot(self, address):
        """How far what starts at an address goes, padding included: to the next contribution or function."""
        ends = [self.section_end(address)]
        for starts in (self.starts, self.function_starts):
            i = bisect.bisect_right(starts, address)
            if i < len(starts):
                ends.append(starts[i])
        return min(ends) - address

    def read(self, address, size):
        for start, end, raw, raw_size in self.pe_sections:
            if start <= address < end:
                offset = address - start
                return self.image[raw + offset:raw + min(offset + size, raw_size)].ljust(size, b"\0")
        return b"\0" * size

    def sections(self):
        """{(stem, section index): address} of every section of build/src's objects the link placed."""
        found = {}
        for name in sorted(os.listdir(self.objects_folder)):
            if name.lower().endswith(".obj"):
                stem = name[:-4]
                found.update({(stem, index): address for index, address in self.object_sections(stem).items()})
        return found

    def objects(self):
        """{stem: coff.Object} of the objects sections() read."""
        return self._objects

    def object(self, stem):
        """build/src's object of a stem (coff.Object), read once."""
        if stem not in self._objects:
            self._objects[stem] = coff.Object(os.path.join(self.objects_folder, stem + ".obj"))
        return self._objects[stem]

    def _symbols(self):
        if self._map_symbols is None:
            publics, statics = {}, {}
            for symbol in linkmap.read(self.map_path, statics=True):
                if not linkmap.is_file(symbol):
                    continue
                if symbol.static:
                    statics.setdefault((linkmap.stem(symbol).lower(), symbol.name), symbol)
                else:
                    publics.setdefault(symbol.name, symbol)
            self._map_symbols = publics, statics
        return self._map_symbols

    def object_sections(self, stem):
        """{section index: address} of the sections of build/src's object of a stem the link placed: by its PDB
        contribution (size, bytes' CRC, kind), anchored by a symbol of the map in it, identical ones told apart by where
        their relocations go in LINK's exe, then in the object's order."""
        if stem in self._placed:
            return self._placed[stem]
        publics, statics = self._symbols()
        obj = self.object(stem)

        def target(symbol):
            if symbol["storage"] == EXTERNAL:
                return publics.get(symbol["name"])
            return statics.get((obj.stem.lower(), symbol["name"]))

        def agrees(index, address):
            # where its relocations go in LINK's exe is where they should, for every target the map has
            section = obj.sections[index]
            for offset, number, kind in section["relocations"]:
                found = target(obj.symbols[number])
                if found is None or kind not in (DIR32, REL32):
                    continue
                addend = struct.unpack_from("<i", section["data"], offset)[0]
                got = struct.unpack_from("<I", self.read(address + offset, 4))[0]
                want = found.address + addend - (address + offset + 4 if kind == REL32 else 0)
                if got != want & 0xffffffff:
                    return False
            return True

        placed = {}
        lower = obj.stem.lower()
        free = collections.defaultdict(list)
        for number, offset, length, characteristics, check in sorted(self.parts.get(lower, ())):
            free[length, check, characteristics & KIND].append(self.pe_sections[number - 1][0] + offset)
        # a section with a symbol the map has is where the map says, or another object's copy (None)
        anchors = {}
        for symbol in obj.symbols.values():
            if symbol["section"] <= 0 or symbol["storage"] not in (EXTERNAL, STATIC):
                continue
            found = target(symbol)
            if found is not None:
                own = linkmap.stem(found).lower() == lower
                anchors.setdefault(symbol["section"] - 1, found.address - symbol["value"] if own else None)
        groups = collections.defaultdict(list)
        for index, section in enumerate(obj.sections):
            if section["name"] == ".drectve" or section["name"].startswith(".debug") or section["flags"] & REMOVE:
                continue
            check = 0 if section["flags"] & UNINITIALIZED else crc(section["data"])
            groups[len(section["data"]), check, section["flags"] & KIND].append(index)
        # what's associated with a COMDAT (its funclets, its exception table) is placed only with it, so those last
        ordered = sorted(groups.items(), key=lambda item: any(obj.sections[i]["parent"] is not None for i in item[1]))
        for key, indices in ordered:
            left = list(free.get(key, ()))
            rest = []
            for index in indices:
                parent = obj.sections[index]["parent"]
                if parent is not None and placed.get(parent) is None:
                    continue
                if index in anchors:
                    if anchors[index] is not None:
                        placed[index] = anchors[index]
                        if anchors[index] in left:
                            left.remove(anchors[index])
                    continue
                rest.append(index)
            if len(rest) > 1 and len(rest) == len(left):
                # identical sections, told apart by where their relocations go
                fits = {index: [a for a in left if agrees(index, a)] for index in rest}
                progress = True
                while progress:
                    progress = False
                    for index in list(rest):
                        candidates = [a for a in fits[index] if a in left]
                        if len(candidates) == 1:
                            placed[index] = candidates[0]
                            left.remove(candidates[0])
                            rest.remove(index)
                            progress = True
            # the rest in order: LINK keeps an object's sections of one kind in its order
            if len(rest) == len(left):
                placed.update(zip(rest, left))
        self._placed[stem] = placed
        return placed

    def data(self):
        """Every data section of build/src's objects the link placed, as Datums by the symbol at its start (an
        exception table by its function's name, as cl names its table $T<n>), and the commons those objects declare,
        sorted by address."""
        stems = source_stems()
        found = []
        functions_of = {}
        for (stem, index), address in self.sections().items():
            obj = self.objects()[stem]
            section = obj.sections[index]
            if section["flags"] & coff.EXECUTE:
                continue
            source = stems.get(stem.lower())
            first = next((s for s in obj.symbols.values()
                          if s["section"] == index + 1 and s["value"] == 0 and s["name"] != section["name"]), None)
            if source is None or first is None:
                continue
            name = first["name"]
            parent = section["parent"]
            if section["name"] == ".xdata$x" and parent is not None:
                if stem not in functions_of:
                    functions_of[stem] = {i: n for n, i in obj.functions().items() if n not in obj.stable.values()}
                name = functions_of[stem].get(parent, name)
            found.append(Datum(address, name, source, len(section["data"])))
        declared = {}
        for stem, obj in self.objects().items():
            for symbol in obj.symbols.values():
                if symbol["storage"] == EXTERNAL and symbol["section"] == 0 and symbol["value"]:
                    declared.setdefault(symbol["name"], (stems.get(stem.lower()), symbol["value"]))
        for symbol in linkmap.read(self.map_path):
            if symbol.object == "<common>" and symbol.name in declared:
                source, size = declared[symbol.name]
                found.append(Datum(symbol.address, symbol.name, source, size))
        return sorted(found)


def main():
    args = sys.argv[1:]
    if args not in ([], ["--data"]):
        sys.exit(__doc__)
    if args:
        for datum in Link().data():
            print(f"{datum.address:08x} {datum.name} {datum.source}")
        return
    for function in functions():
        print(f"{function.address:08x} {function.name} {function.source}")


if __name__ == "__main__":
    main()
