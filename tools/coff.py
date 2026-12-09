"""Reads COFF objects (and readied what cl compiled for build.py's linker script to place function by function, until
#4869)."""
import os
import re
import struct

HEADER_SIZE = 20
SECTION_SIZE = 40
SYMBOL_SIZE = 18
RELOCATION_SIZE = 10
LNK_COMDAT = 0x1000
UNINITIALIZED = 0x80
EXECUTE = 0x20000000
WRITE = 0x80000000
ALIGNMENT = 0x00f00000
ALIGN_1 = 0x00100000
EXTERNAL = 2
STATIC = 3
ASSOCIATIVE = 5
FUNCTION_TYPE = 0x20
# what a compiled object has that isn't placed: data, tables and the functions nobody asked for are the asm's for now
UNPLACED = (".text", ".rdata", ".data", ".bss", ".xdata$x", ".text$x", ".drectve", ".CRT$XCU", ".text$yc", ".text$yd")
UNUSED = ".unused"
WEAK_EXTERNAL = 105
# a dynamic initialiser, and what it has atexit call: cl's _$E<n>, numbered through the file, headers included
INITIALISERS = ".text$yc"
FINALISERS = ".text$yd"
NUMBERED = re.compile(r"_\$E\d+$")
KEY = re.compile(r"_\$Ed?\[(.+)\]$")
TABLE = ".xdata$x"
FUNCLETS = ".text$x"
NOP = b"\x90"
# of a section header: its data, relocations and line numbers
FILE_POINTERS = (20, 24, 28)


class Object:
    def __init__(self, path):
        self.stem = os.path.basename(path).split(".")[0]
        with open(path, "rb") as f:
            self.data = bytearray(f.read())
        data = self.data
        self.count, _, self.table, self.symbol_count = struct.unpack_from("<HIII", data, 2)
        self.strings = self.table + self.symbol_count * SYMBOL_SIZE
        self.extra = bytearray()
        self.sections = []
        for i in range(self.count):
            offset = HEADER_SIZE + i * SECTION_SIZE
            size, raw, relocations, _, number, _, flags = struct.unpack_from("<4xIIIIHHI", data, offset + 12)
            self.sections.append({
                "name": self.name_at(offset), "flags": flags, "header": offset,
                "data": bytes(size) if flags & UNINITIALIZED else bytes(data[raw : raw + size]),
                "relocations": [struct.unpack_from("<IIH", data, relocations + j * RELOCATION_SIZE) for j in range(number)],
                "parent": None,
            })
        self.symbols = {}
        i = 0
        while i < self.symbol_count:
            offset = self.table + i * SYMBOL_SIZE
            value, section, kind, storage, aux = struct.unpack_from("<IhHBB", data, offset + 8)
            name = self.name_at(offset)
            self.symbols[i] = {"name": name, "section": section, "value": value, "storage": storage, "type": kind}
            if storage == WEAK_EXTERNAL and aux:
                # what it stands for when nothing defines it: a vtable's ??_E is cl's ??_G
                self.symbols[i]["default"] = struct.unpack_from("<I", data, offset + SYMBOL_SIZE)[0]
            if storage == STATIC and aux and name == self.sections[section - 1]["name"]:
                number, selection = struct.unpack_from("<HB", data, offset + SYMBOL_SIZE + 12)
                if selection == ASSOCIATIVE:
                    self.sections[section - 1]["parent"] = number - 1
            i += 1 + aux
        self.keys = self.initialiser_keys()
        # the numbered names that have a key of their own
        self.stable = {names[0]: key for key, names in self.keys.items() if len(names) == 1}

    def local_name(self, name):
        """The name a static variable goes by once it has to be reachable from outside its object, and a static function
        too, an initialiser's by its key."""
        return f"__local_{self.stem}_{self.stable.get(name, name)}"

    def initialiser_keys(self):
        """cl calls its dynamic initialisers (.text$yc) and the functions they hand atexit (.text$yd) _$E<n>, counting
        every one in the file, a header's too, so one more above renumbers the rest. These are names that stay, as
        {key: [_$E<n>, ...]}, and a key is only good with one: _$E[global] is the initialiser whose last reference to data
        is that global, as what it builds or stores comes last, or if it has none, the global of the function it hands
        atexit. _$Ed[global] is the function _$E[global] hands atexit, or for one no initialiser hands over (a function's
        static object's destructor), the one whose own last reference to data is that global. One with no data either
        way gets its key from an /Od compile (borrow_keys)."""
        numbered = {
            s["section"] - 1: s["name"] for s in self.symbols.values() if s["section"] > 0 and NUMBERED.match(s["name"])
        }

        def last_data(section):
            found = [self.symbols[index]["name"] for _, index, _ in sorted(self.sections[section]["relocations"])
                     if not self.symbols[index]["type"] & FUNCTION_TYPE]
            return found[-1] if found else None

        def finaliser(section):
            for _, index, _ in self.sections[section]["relocations"]:
                home = self.symbols[index]["section"] - 1
                if home in numbered and self.sections[home]["name"] == FINALISERS:
                    return home
            return None

        keys = {}
        registered = {}
        for section, name in numbered.items():
            if self.sections[section]["name"] == INITIALISERS:
                thunk = finaliser(section)
                target = last_data(section)
                if target is None and thunk is not None:
                    target = last_data(thunk)
                if target:
                    keys.setdefault(f"_$E[{target}]", []).append(name)
                    if thunk is not None:
                        registered[thunk] = target
        for section, name in numbered.items():
            if self.sections[section]["name"] == FINALISERS:
                target = registered.get(section) or last_data(section)
                if target:
                    keys.setdefault(f"_$Ed[{target}]", []).append(name)
        return keys

    def keyless(self):
        """The initialisers and atexit functions no key here names: one that only hands atexit a bare ret, as an empty
        inline destructor leaves it (CRGBA's), refers to no data, and neither does the ret."""
        named = {name for names in self.keys.values() for name in names}
        return {s["name"] for s in self.symbols.values() if s["section"] > 0 and NUMBERED.match(s["name"])} - named

    def borrow_keys(self, other):
        """Gives the keyless ones the keys another compile of the file has for them: at /Od the atexit function calls
        the destructor on the global, and the front end numbers _$E<n> the same at any /O. A key one here has already
        isn't taken."""
        for name in sorted(self.keyless()):
            key = other.stable.get(name)
            if key and key not in self.keys:
                self.keys[key] = [name]
                self.stable[name] = key

    def missing(self, symbol):
        """Why a key isn't one of functions(), or None for a name that isn't a key."""
        key = KEY.match(symbol)
        if not key:
            return None
        names = self.keys.get(symbol, [])
        if not names:
            return f"no initialiser or atexit function here is for {key[1]}"
        return f"{len(names)} functions here are for {key[1]} ({', '.join(sorted(names))}): give its _$E<n> instead"

    def extent(self, section, value):
        """Where what starts at an offset of a section ends, going by the symbols in it."""
        size = len(self.sections[section]["data"])
        after = [s["value"] for s in self.symbols.values() if s["section"] == section + 1 and s["value"] > value]
        return min(after + [size])

    def name_at(self, offset):
        raw = bytes(self.data[offset : offset + 8])
        if raw[:4] == b"\0\0\0\0":
            start = self.strings + struct.unpack("<I", raw[4:8])[0]
            return self.data[start : self.data.index(b"\0", start)].decode()
        return raw.rstrip(b"\0").decode()

    def functions(self):
        """Function symbols defined here, as {name: section index}, initialisers by their keys too."""
        found = {
            s["name"]: s["section"] - 1 for s in self.symbols.values()
            if s["section"] > 0 and s["storage"] in (EXTERNAL, STATIC) and s["type"] & FUNCTION_TYPE
            and self.sections[s["section"] - 1]["flags"] & EXECUTE
        }
        found.update({key: found[name] for name, key in self.stable.items() if name in found})
        return found

    def funclets(self, section):
        """The funclets section of the function in a section, or None."""
        for i, candidate in enumerate(self.sections):
            if candidate["name"] == FUNCLETS and candidate["parent"] == section:
                return i
        return None

    def code_size(self, section):
        """How much of a section is code, as cl pads them to 16 bytes with nops, whatever the original was padded with."""
        data = self.sections[section]["data"]
        return max([len(data.rstrip(NOP))] + [offset + 4 for offset, _, _ in self.sections[section]["relocations"]])

    def trim(self, section):
        """Leaves a section with just its code, starting wherever it's put, so that the script can do the padding."""
        header = self.sections[section]["header"]
        struct.pack_into("<I", self.data, header + 16, self.code_size(section))
        flags = struct.unpack_from("<I", self.data, header + 36)[0] & ~ALIGNMENT | ALIGN_1
        struct.pack_into("<I", self.data, header + 36, flags)

    def align(self, section, alignment):
        """Gives a section another alignment (ALIGN_1 and the like)."""
        header = self.sections[section]["header"]
        flags = struct.unpack_from("<I", self.data, header + 36)[0] & ~ALIGNMENT | alignment
        struct.pack_into("<I", self.data, header + 36, flags)

    def rename(self, section, name):
        """Renames a section, which stops being a COMDAT, as the script says where it goes and that it's kept."""
        header = self.sections[section]["header"]
        self.data[header : header + 8] = name.encode().ljust(8, b"\0")
        flags = struct.unpack_from("<I", self.data, header + 36)[0] & ~LNK_COMDAT
        struct.pack_into("<I", self.data, header + 36, flags)

    def externalise(self, index, name):
        """Makes a symbol an undefined external one, so what's in the asm stands in for what it was."""
        offset = self.table + index * SYMBOL_SIZE
        length = struct.unpack_from("<I", self.data, self.strings)[0]
        self.data[offset : offset + 8] = b"\0\0\0\0" + struct.pack("<I", length + len(self.extra))
        struct.pack_into("<IhHBB", self.data, offset + 8, 0, 0, 0, EXTERNAL, 0)
        self.extra += name.encode() + b"\0"
        self.symbols[index].update(name=name, section=0, storage=EXTERNAL)

    def localise(self, index):
        """Makes a symbol this object's own, so that others defining the same name don't clash with it."""
        struct.pack_into("<B", self.data, self.table + index * SYMBOL_SIZE + 16, STATIC)
        self.symbols[index]["storage"] = STATIC

    def save(self, path):
        length = struct.unpack_from("<I", self.data, self.strings)[0]
        end = self.strings + length
        # cl can leave sections after the string table, which only has room to grow at its end
        for section in self.sections:
            for field in FILE_POINTERS:
                pointer = struct.unpack_from("<I", self.data, section["header"] + field)[0]
                if pointer >= end:
                    struct.pack_into("<I", self.data, section["header"] + field, pointer + len(self.extra))
        struct.pack_into("<I", self.data, self.strings, length + len(self.extra))
        with open(path, "wb") as f:
            f.write(self.data[:end] + self.extra + self.data[end:])


# cl's names for what ML's segments are, by their flags, so that hand-written asm is readied as cl's code is
CL_NAMES = ((EXECUTE, ".text"), (UNINITIALIZED, ".bss"), (WRITE, ".data"), (0, ".rdata"))
KEPT = (".debug$S", ".drectve")
DIR32 = 6


def split_functions(path, output):
    """Writes what ML made of hand-written asm with each function in a section of its own, as cl's /Gy gives them, so
    that the script can place them one by one: ML puts all of a segment's code in one section. A function is a public
    symbol of a code section, and runs to the next one or to the section's end. Sections get cl's names (CL_NAMES).
    Returns what's wrong, and writes nothing if anything is: code before a section's first function, a relocation that
    straddles two, a relative one to the section itself, and above all a branch from one function to another, which ML
    fills in itself within a segment and would go wrong once they're placed apart."""
    from capstone import CS_ARCH_X86, CS_GRP_BRANCH_RELATIVE, CS_MODE_32, Cs
    from capstone.x86 import X86_OP_IMM

    obj = Object(path)
    problems = []
    pieces = []
    for index, section in enumerate(obj.sections):
        starts = sorted({s["value"] for s in obj.symbols.values() if s["section"] == index + 1 and s["storage"] == EXTERNAL})
        if not section["flags"] & EXECUTE or not starts:
            starts = [0]
        elif starts[0]:
            problems.append(f"{section['name']} has {starts[0]:#x} bytes before its first public label")
        pieces.append(list(zip(starts, starts[1:] + [len(section["data"])])))
    # new section numbers, 0-based, by (section, piece)
    numbers = {}
    for index, spans in enumerate(pieces):
        for k in range(len(spans)):
            numbers[index, k] = len(numbers)

    def piece_of(index, offset, end_too=True):
        for k, (start, end) in enumerate(pieces[index]):
            if start <= offset < end or (end_too and offset == end and k == len(pieces[index]) - 1):
                return k
        return None

    def section_symbol(i):
        s = obj.symbols[i]
        return (s["storage"] == STATIC and s["section"] > 0 and s["value"] == 0
                and s["name"] == obj.sections[s["section"] - 1]["name"])

    def cl_name(section):
        if section["name"] in KEPT:
            return section["name"]
        return next(name for flag, name in CL_NAMES if section["flags"] & flag or not flag)

    sections = [
        {"name": cl_name(section), "flags": section["flags"], "data": bytearray(section["data"][start:end]), "relocations": []}
        for index, section in enumerate(obj.sections) for start, end in pieces[index]
    ]

    def raw(i):
        return bytearray(obj.data[obj.table + i * SYMBOL_SIZE : obj.table + (i + 1) * SYMBOL_SIZE])

    # the symbol table again, aux records included, with a section symbol for each piece
    records = []
    renumbered = {}
    piece_symbols = {}
    for i, s in obj.symbols.items():
        aux = obj.data[obj.table + i * SYMBOL_SIZE + 17]
        renumbered[i] = len(records)
        if section_symbol(i):
            index = s["section"] - 1
            for k in range(len(pieces[index])):
                number = numbers[index, k]
                piece_symbols[number] = len(records)
                record = raw(i)
                record[:8] = sections[number]["name"].encode().ljust(8, b"\0")
                struct.pack_into("<IhHBB", record, 8, 0, number + 1, 0, STATIC, 1)
                detail = bytearray(SYMBOL_SIZE)
                struct.pack_into("<IH", detail, 0, len(sections[number]["data"]), 0)
                records += [record, detail]
            continue
        record = raw(i)
        if s["section"] > 0:
            index = s["section"] - 1
            k = piece_of(index, s["value"])
            if k is None:
                problems.append(f"{s['name']} is past the end of {obj.sections[index]['name']}")
                k = 0
            start = pieces[index][k][0]
            function = s["storage"] == EXTERNAL and obj.sections[index]["flags"] & EXECUTE and s["value"] == start
            struct.pack_into("<IhH", record, 8, s["value"] - start, numbers[index, k] + 1, FUNCTION_TYPE if function else s["type"])
        records.append(record)
        records += [raw(i + 1 + j) for j in range(aux)]
    md = Cs(CS_ARCH_X86, CS_MODE_32)
    md.detail = True
    for index, section in enumerate(obj.sections):
        for offset, symbol, kind in section["relocations"]:
            k = piece_of(index, offset, False)
            if k is None or offset + 4 > pieces[index][k][1]:
                problems.append(f"{section['name']}+{offset:x}: a relocation across two functions")
                continue
            start = pieces[index][k][0]
            new = sections[numbers[index, k]]
            target = obj.symbols[symbol]["section"] - 1
            if section_symbol(symbol) and len(pieces[target]) > 1:
                # to a split section itself, by the addend in the field: to whichever piece that lands in now
                addend = struct.unpack_from("<I", new["data"], offset - start)[0]
                q = piece_of(target, addend)
                if kind != DIR32 or q is None:
                    problems.append(f"{section['name']}+{offset:x}: a reference to its own section that can't move")
                    continue
                struct.pack_into("<I", new["data"], offset - start, addend - pieces[target][q][0])
                new["relocations"].append((offset - start, piece_symbols[numbers[target, q]], kind))
            else:
                new["relocations"].append((offset - start, renumbered[symbol], kind))
        if not section["flags"] & EXECUTE:
            continue
        for start, end in pieces[index]:
            relocated = {offset for offset, _, _ in section["relocations"] if start <= offset < end}
            for i in md.disasm(section["data"][start:end], start):
                if not i.group(CS_GRP_BRANCH_RELATIVE) or i.address + i.size - 4 in relocated:
                    continue
                target = next((op.imm for op in i.operands if op.type == X86_OP_IMM), None)
                if target is not None and not start <= target < end:
                    problems.append(f"{section['name']}+{i.address:x}: {i.mnemonic} {i.op_str} goes to another function "
                                    "of its segment without a relocation, which breaks once they're placed apart")
    if problems:
        return problems
    for number, section in enumerate(sections):
        detail = records[piece_symbols[number] + 1] if number in piece_symbols else None
        if detail is not None:
            struct.pack_into("<IH", detail, 0, len(section["data"]), len(section["relocations"]))
    # the file: header, section headers, each section's data and relocations, the symbols, and the strings as they were
    length = struct.unpack_from("<I", obj.data, obj.strings)[0]
    strings = bytes(obj.data[obj.strings : obj.strings + length])
    body = bytearray()
    headers = bytearray()
    at = HEADER_SIZE + SECTION_SIZE * len(sections)
    for section in sections:
        data = b"" if section["flags"] & UNINITIALIZED else bytes(section["data"])
        relocations = b"".join(struct.pack("<IIH", *r) for r in section["relocations"])
        raw_at = at + len(body) if data else 0
        body += data
        reloc_at = at + len(body) if relocations else 0
        body += relocations
        headers += section["name"].encode().ljust(8, b"\0") + struct.pack(
            "<IIIIIIHHI", 0, 0, len(section["data"]), raw_at, reloc_at, 0, len(section["relocations"]), 0, section["flags"])
    machine, _, stamp = struct.unpack_from("<HHI", obj.data, 0)
    header = struct.pack("<HHIIIHH", machine, len(sections), stamp, at + len(body), len(records), 0, 0)
    with open(output, "wb") as f:
        f.write(header + headers + body + b"".join(records) + strings)
    return []
