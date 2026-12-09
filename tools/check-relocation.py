#!/usr/bin/env python3
"""Proves the game can move: links it by LINK 7.0 with padding between its objects and compares it with the original.

usage: check-relocation.py

The moved link is the matching link, LINK's from link/gta_sa.rsp (link7.link_response), with a padding object after
each of its objects from the first of cl's on: ML's object of a few bytes of .text, .rdata, .data and .bss, of growing
size, each section's start a public label. LINK keeps the objects' order within each section, so everything after a
padding moves by a little more than everything before it, and no two stretches move by the same distance (RenderWare's
and the libraries' members come after every object, so they move as one block each). postlink.py's passes but the
header run on it, the SecuROM pass over every dual and equivalent function where it moved to. Every byte of the moved
image has to be the original's, or part of a pointer that moved with what it points to. Addresses are mapped through
the symbols both of LINK's maps have (build/link7/gta_sa.map, the matching link's, and build/link7/gta_sa_moved.map),
and past each padding by its size. Run build.py first for the matching link and its objects; this needs the original
executable only to know what the bytes were, so it's a developer check rather than a pipeline one. It was ld's link
by build.py's script, with padding asm files between asm/'s, until #4478.
"""
import bisect
import collections
import os
import re
import struct
import sys

import pefile
from capstone import CS_ARCH_X86, CS_MODE_32, CS_OP_IMM, CS_OP_MEM, Cs

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build
import libraries
import link7
import linkmap
import placed
import postlink
import securom
import vc7

NAME = "moved"
# LINK's link, and the same after postlink.py's passes but the header
LINKED = os.path.join(link7.OUT, f"gta_sa_{NAME}.exe")
OUTPUT = os.path.join(build.BUILD, "gta_sa_moved.exe")
PADDING = os.path.join(link7.OUT, "padding")
# keeps the alignment of everything that follows, as it's not known what SSE data relies on: D3DX's AMD SSE code
# (rpworld.lib's d3dxplane.obj ...) is 64-aligned
PADDING_SIZE = 0x40
# a padding object's sections, byte-aligned so that each starts where the object before it ends, and what follows
# moves by its size exactly (an aligned one would take the room up to its alignment too: ModelInfo.obj's .bss is
# 8-aligned):
# tools/libraries/imports-data.csv's rows of the import tables LINK writes (the IAT, the import directory, the lookup
# tables and the names)
IMPORT_TABLES = ("imports", "imports.obj")
# ML names _DATA and _BSS's COFF sections .data and .bss
SEGMENTS = [
    ("text", ".text", "byte public use32 'CODE'", "0CCh"),
    ("rdata", ".rdata", "byte public use32 READONLY 'CONST'", "0"),
    ("data", "_DATA", "byte public use32 'DATA'", "0"),
    ("bss", "_BSS", "byte public use32 'BSS'", "?"),
]
PAD_LABEL = re.compile(r"^pad(\d{5})_(\w+)$")
# the response file's first object of cl's: paddings go after each object from it on, so that every output section's
# first object, which decides the sections' order, is the original's
FIRST_PADDED = '"..\\src\\'
REPORT = 40
TABLE_REACH = 0x10000
# how far before or after its symbol a pointer may be computed: an array indexed from one element before its start, a
# loop's end past its last element. An indexed operand's index can have a constant taken off it (a key code's table
# from its first key), so its base may be further from its array
BASE_REACH = 0x100
# arrays whose loops end on a field of an element past the last, further past the array than BASE_REACH: the
# symbol, the array's size and how far past its end such a pointer may be. CRopes' loops compare with &aRopes[8].ID,
# 0x325 bytes past aRopes (CRope is 0x328 bytes; 555dd9 and 20 more bytes like it), so up to one element past the end.
# CSkidmarks' with a point's field of the element one past aSkidmarks' 32 (0x158 bytes each), 0x157 past the end
# (72051f and four more), and 720a93's with one of two past, 0x2ae past it
LOOP_ENDS = {"?aRopes@CRopes@@2PAVCRope@@A": (8 * 0x328, 0x328),
             "?aSkidmarks@CSkidmarks@@2PAVCActiveSkidmark@@A": (32 * 0x158, 2 * 0x158)}
# 4d9cd9's gScriptBanksLookup is indexed from 0x708 elements before its start (0x1c20 bytes)
INDEXED_REACH = 0x2000
ALIGNMENT = 16
UNMOVED_REPORT = os.path.join(build.BUILD, "unmoved.txt")
BRANCHES = {
    "jmp", "call", "je", "jne", "ja", "jae", "jb", "jbe", "jl", "jle", "jg", "jge", "js", "jns", "jo", "jno", "jp",
    "jnp",
}


def padding_object(index, size):
    """ML's source of a padding object: size bytes of each of SEGMENTS, each with a public label at its start."""
    lines = [".686p", "option dotname"]
    for key, name, attributes, fill in SEGMENTS:
        label = f"pad{index:05}_{key}"
        lines += [f"PUBLIC {label}", f"{name} segment {attributes}", f"{label} label byte",
                  f"db {size} dup ({fill})", f"{name} ends"]
    path = os.path.join(PADDING, f"pad{index:05}.asm")
    with open(path, "w") as f:
        f.write("\n".join(lines + ["end"]) + "\n")
    return path


def padded(lines):
    """The response file's lines with a padding object after each object from the first of cl's on, of growing size
    (1 to 7 times PADDING_SIZE, over and over). Gives the lines and each padding's size by its index."""
    os.makedirs(PADDING, exist_ok=True)
    for name in os.listdir(PADDING):
        os.remove(os.path.join(PADDING, name))
    result, sizes, started = [], {}, False
    for line in lines:
        result.append(line)
        started = started or line.startswith(FIRST_PADDED)
        if started and line.lower().endswith('.obj"'):
            index = len(sizes)
            sizes[index] = PADDING_SIZE * (1 + index % 7)
            padding_object(index, sizes[index])
            result.append(f'"padding\\pad{index:05}.obj"')
    errors = vc7.assemble([os.path.join(PADDING, f"pad{i:05}.asm") for i in sizes], PADDING)
    if errors:
        sys.exit(f"padding didn't assemble: {errors[:4]}")
    print(f"{len(sizes)} paddings")
    padded.sizes = sizes
    return result


def file_address(path):
    return int(os.path.basename(path)[:8], 16)


def function_starts(link):
    """Where each function of the matching link starts, which is the original's: every section contribution of its PDB
    (one a function, funclets apart) and every symbol of its map (HASP4's functions in asm/'s one section), as
    tools/placed.py reads them. (config/functions.csv's until #4886.)"""
    return sorted(set(link.starts) | {s.address for s in linkmap.read(link.map_path, statics=True) if linkmap.is_file(s)})


def code_ranges(functions, section, base):
    """Each function's address range, decoded separately so data between functions can't throw the decoder off."""
    start = base + section.VirtualAddress
    end = start + section.SizeOfRawData
    inside = [a for a in functions if start <= a < end]
    return list(zip(inside, inside[1:] + [end]))


def read_map(path):
    """LINK's map's symbols that are there once, by address: a public one by its name, a static one by its name and
    object. A name LINK has twice (one public name from two objects can't be; a static one in one object can) is left
    out, as either could be the other's."""
    found, seen, static = {}, collections.Counter(), False
    with open(path, errors="replace") as f:
        for line in f:
            if line.startswith(" Static symbols"):
                static = True
            m = postlink.LINK_SYMBOL.match(line.rstrip())
            if m and int(m[2], 16):
                key = (m[1], m[3].lower()) if static else m[1]
                seen[key] += 1
                found[key] = int(m[2], 16)
    return {key: address for key, address in found.items() if seen[key] == 1}


def sections_of(path):
    """An image's sections as (start, end) addresses, from its own headers."""
    pe = pefile.PE(path, fast_load=True)
    base = pe.OPTIONAL_HEADER.ImageBase
    return [(base + s.VirtualAddress, base + s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData))
            for s in pe.sections]


def padding_anchors(pairs, moved_symbols, moved_sections, original_sections, sizes):
    """Where each padding is in the original's addresses, and how far what follows it moved: from the shift of the
    last symbol before it in its section (pairs, sorted (moved address, shift)), or the shift after the padding before
    if there's none since, or the section's own, plus the padding's size. A padding starts where the object before it
    ends (SEGMENTS are byte-aligned), and each is a multiple of PADDING_SIZE, so every shift is too and nothing after
    it is aligned otherwise than it was."""
    pads = sorted((address, sizes[int(PAD_LABEL.match(name)[1])]) for name, address in moved_symbols.items()
                  if isinstance(name, str) and PAD_LABEL.match(name))
    moved_starts = [a for a, _ in pairs]
    anchors = []
    for (start, end), (theirs, _) in zip(moved_sections, original_sections):
        shift, last = start - theirs, start
        for address, size in pads:
            if not start <= address < end:
                continue
            i = bisect.bisect_right(moved_starts, address) - 1
            if i >= 0 and moved_starts[i] >= last:
                shift = pairs[i][1]
            anchors.append((address - shift, shift + size))
            shift += size
            last = address + size
    return anchors


def map_addresses(symbols, names):
    """Where a map's symbols put these names."""
    return {name: symbols[name] for name in names if name in symbols}


class Mapping:
    """Moves an original address, going by the closest symbol or padding at or before it."""

    def __init__(self, before, after, anchors):
        # paddings with nothing between them in a section are at one original address: the last one's shift is
        # what follows them. A symbol's own shift is the word where there's one
        shifts = dict(anchors)
        shifts.update({before[s]: after[s] - before[s] for s in before if s in after})
        pairs = sorted(shifts.items())
        self.starts = [a for a, _ in pairs]
        self.shifts = [b for _, b in pairs]

    def __call__(self, address):
        i = bisect.bisect_right(self.starts, address) - 1
        return address + self.shifts[i] if i >= 0 else None

    def near(self, address, reach=BASE_REACH):
        """The shifts of the symbols a pointer to this address may have been built from: the one it's in, and those
        within reach of it."""
        i = bisect.bisect_left(self.starts, address - reach)
        j = bisect.bisect_right(self.starts, address + reach)
        return set(self.shifts[max(i - 1, 0) : j])


def indexed_displacement(md, image, base, at):
    """Whether the dword at this address is the displacement of an instruction's indexed memory operand."""
    for start in range(at - 1, at - 12, -1):
        for i in md.disasm(image[start - base : start - base + 16], start, 1):
            if i.address + i.disp_offset == at and any(
                op.type == CS_OP_MEM and op.mem.index for op in i.operands
            ):
                return True
    return False


def main():
    matching_map = link7.OUTPUT[:-4] + ".map"
    if not os.path.exists(matching_map) or not os.path.isdir(build.SRC_OBJ):
        sys.exit(f"{os.path.relpath(matching_map, build.ROOT)} is missing: run tools/build.py first, as the moved link "
                 "is its link with padding put in")
    original = pefile.PE(build.ORIGINAL, fast_load=True)
    rewritten = securom.linked(securom.read_table())
    # the matching link's objects, build.py's (no drafts, which would be differences it can't explain), with paddings
    link7.link_response(name=NAME, edit=padded)
    symbols = read_map(matching_map)
    moved_symbols = read_map(LINKED[:-4] + ".map")
    original_sections = sections_of(link7.OUTPUT)
    moved_sections = sections_of(LINKED)
    if len(original_sections) != len(moved_sections):
        sys.exit(f"the moved link has {len(moved_sections)} sections, and the matching link {len(original_sections)}")
    pairs = sorted((moved_symbols[s], moved_symbols[s] - symbols[s]) for s in symbols if s in moved_symbols)
    anchors = padding_anchors(pairs, moved_symbols, moved_sections, original_sections, padded.sizes)
    moves = Mapping(symbols, moved_symbols, anchors)
    link = placed.Link(matching_map)
    functions = function_starts(link)
    # the shift of each LOOP_ENDS array, for the pointers past its end
    arrays = map_addresses(symbols, LOOP_ENDS)
    moved_arrays = map_addresses(moved_symbols, LOOP_ENDS)
    loop_ends = [
        (arrays[name] + size, arrays[name] + size + reach, moved_arrays[name] - arrays[name])
        for name, (size, reach) in LOOP_ENDS.items()
        if name in arrays and name in moved_arrays
    ]
    # postlink.py's passes but the header: the SecuROM pass rewrites each function where LINK moved it to (its map and
    # build.py's objects say where, and how much of it is cl's code), as build.py's does where it is
    failed = postlink.run(LINKED, LINKED[:-4] + ".map", OUTPUT, rewritten, folders=[build.SRC_OBJ], header=False)
    for address, why in sorted(failed.items()):
        print(f"the SecuROM pass can't rewrite {address:x} where it moved to: {why}")
    print(f"the SecuROM pass rewrote {len(rewritten) - len(failed)} of {len(rewritten)} functions where they moved to")
    moved_exe = OUTPUT
    moved = pefile.PE(moved_exe, fast_load=True)
    base = original.OPTIONAL_HEADER.ImageBase
    before = bytes(original.get_memory_mapped_image())
    after = bytes(moved.get_memory_mapped_image())
    symbol_addresses = set(symbols.values())
    first, last = base + 0x1000, base + original.OPTIONAL_HEADER.SizeOfImage

    # the import tables (tools/libraries/imports-data.csv's rows of them), each to the next thing the link places from
    # src/ or a library (a function or data section of src/, tools/placed.py; a row of tools/libraries/), as the
    # section's zeros after them are the linker's too: LINK writes them from the import libraries, its hint/name RVAs
    # and all, wherever it puts them. (To the next file of asm/ until #4869, which was .rdata's, .data's and .bss's end
    # once asm/ had none of their files left.)
    library_rows = libraries.read()
    starts = sorted({f.address for f in placed.functions(matching_map)} | {datum.address for datum in link.data()}
                    | set(library_rows))
    tables = [
        (address, next((a for a in starts if a > address), address + int(row["size"])))
        for address, row in library_rows.items()
        if (row["library"], row["member"]) == IMPORT_TABLES
    ]
    # and SecuROM's tails (tools/securom/securom.csv's tail column, offsets from the function's start), the bytes the pass
    # copies from asm/securom/ after a function's code: the compact exe's own, a jump into the original's layout that
    # nothing relocates, as the compact exe isn't meant to move (the normal and non-matching exes have no pass). The
    # check decodes each function on its own since #4869 and sees them (it decoded .text as one run from 401000 once
    # asm/text/ had only HASP4's file left, which hid them)
    for address, row in securom.read_table().items():
        for tail in filter(None, row["tail"].split()):
            low, high = (int(x, 16) for x in tail.split("-"))
            tables.append((address + low, address + high + 1))
    skipped = lambda address: any(a <= address < b for a, b in tables)

    unexplained = []
    unmoved = collections.defaultdict(list)
    md = Cs(CS_ARCH_X86, CS_MODE_32)
    md.detail = True
    for section in original.sections:
        name = section.Name.rstrip(b"\0").decode()
        start = base + section.VirtualAddress
        end = start + min(section.SizeOfRawData, section.Misc_VirtualSize)
        code = bool(section.Characteristics & 0x20000000)
        pos = start
        while pos < end:
            if skipped(pos):
                pos += 1
                continue
            new = moves(pos)
            if new is None or new - base >= len(after):
                unexplained.append((name, pos, "unmapped"))
                pos += 1
                continue
            if before[pos - base] == after[new - base]:
                pos += 1
                continue
            # a dword holding a pointer or an RVA, which the differing byte may be in the middle of
            for back in range(4):
                at = pos - back
                value = struct.unpack_from("<I", before, at - base)[0]
                got = struct.unpack_from("<I", after, moves(at) - base)[0]
                target = moves(value) if first <= value < last else None
                rva = moves(value + base) if first <= value + base < last else None
                relative = moves((at + 4 + value) & 0xffffffff) if first <= (at + 4 + value) & 0xffffffff < last else None
                # a pointer past the end of its symbol's section, or before its start, moved with that symbol
                # rather than with whatever is at the address it comes to
                built = first <= value < last and (
                    got - value in moves.near(value)
                    or any(a <= value < b and got - value == shift for a, b, shift in loop_ends)
                    or code
                    and got - value in moves.near(value, INDEXED_REACH)
                    and indexed_displacement(md, before, base, at)
                )
                if (
                    target == got
                    or built
                    or (rva is not None and rva - base == got)
                    or (relative is not None and (relative - moves(at) - 4) & 0xffffffff == got)
                ):
                    pos = at + 4
                    break
            else:
                unexplained.append((name, pos, f"{before[pos - base]:02x} became {after[new - base]:02x}"))
                pos += 1

        # what didn't change but looks like an address
        if code:
            for function in code_ranges(functions, section, base):
                for i in md.disasm(before[function[0] - base : function[1] - base], function[0]):
                    if skipped(i.address):
                        continue
                    # a relative branch keeps its bytes if it moved along with its target, so comparing can't tell
                    if i.mnemonic in BRANCHES and i.size >= 5 and i.operands[0].type == CS_OP_IMM:
                        at = moves(i.address)
                        target = i.operands[0].imm & 0xffffffff
                        got = at + i.size + struct.unpack_from("<i", after, at + i.size - 4 - base)[0]
                        if first <= target < last and got != moves(target):
                            unexplained.append((name, i.address, f"{i.mnemonic} {i.op_str} goes to {got:x}"))
                    for op in i.operands:
                        value = None
                        if op.type == CS_OP_IMM and i.imm_size == 4 and i.mnemonic not in BRANCHES:
                            value = op.imm & 0xffffffff
                        elif op.type == CS_OP_MEM and i.disp_size == 4:
                            value = op.mem.disp & 0xffffffff
                        if value is not None and first <= value < last and moves(value) != value:
                            at = moves(i.address)
                            image = after[at - base : at - base + i.size]
                            if struct.pack("<I", value) in image:
                                unmoved[name].append((i.address, f"{i.mnemonic} {i.op_str}"))

        for pos in range((start + 3) & ~3, end - 3, 4):
            if skipped(pos):
                continue
            value = struct.unpack_from("<I", before, pos - base)[0]
            # plenty of text and colours fall in the address range, a symbol's exact address is a lot less likely.
            # jump tables go to addresses with no symbol, but they're runs of addresses close to themselves
            near = lambda at: abs(struct.unpack_from("<I", before, at - base)[0] - at) < TABLE_REACH
            run = code and near(pos) and (near(pos - 4) or near(pos + 4))
            if (run if code else value in symbol_addresses) and moves(value) != value:
                if struct.unpack_from("<I", after, moves(pos) - base)[0] == value:
                    unmoved[name].append((pos, f"dd {value:x}"))

    # a pointer to SSE data can be right and still fault. Imports are excluded as the linker lays them out, not us
    data = min(base + s.VirtualAddress for s in original.sections if not s.Characteristics & 0x20000000)
    misaligned = [
        name for name, address in symbols.items()
        if address >= data and address % ALIGNMENT == 0 and moved_symbols.get(name, 0) % ALIGNMENT
        and not (name if isinstance(name, str) else name[0]).lstrip("_").startswith("imp_")
    ]
    print(f"{len(misaligned)} aligned data labels lost their alignment: {misaligned[:8]}")
    print(f"{len(unexplained)} bytes differ with no pointer to explain them")
    for name, address, what in unexplained[:REPORT]:
        print(f"  {name} {address:x} {what}")
    with open(UNMOVED_REPORT, "w") as f:
        for name, items in unmoved.items():
            print(f"{name}: {len(items)} address-like values didn't move")
            for address, what in items:
                f.write(f"{name} {address:x} {what}\n")
    print(f"they're in {UNMOVED_REPORT}, for going through by hand as integers can look like addresses")
    if unexplained or misaligned or failed:
        sys.exit(1)


main()
