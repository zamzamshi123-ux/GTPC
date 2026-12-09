#!/usr/bin/env python3
"""Lists the functions whose bytes the copy protection's crack rewrote, into tools/securom/rewritten.csv.

usage: find-rewritten.py

It compares our base, deps/compact/gta_sa_compact.exe, with the cracked exe it was made from, deps/game/gta_sa.exe.
In the cracked exe, 500 functions start with a jmp into its .HOODLUM section, where their code is (moved), and 707 more
have single instructions replaced by a jmp to a stub (patched). Our base has all of it put back in place, but
reassembled: an instruction can be encoded in a form cl never emits, as docs/decompiling.md describes, and no source
gives those bytes. try-func.py --equivalent accepts such a function when its instructions are cl's other than in those
forms, and only where this file says the bytes were rewritten: all of a moved function, and the patched ranges of one.

The file only changes if deps/ does, so it's kept in tools/securom/ for whoever doesn't have the cracked exe.

It also writes tools/securom/crack-nops.csv: where, in a moved function's .HOODLUM copy, the crack nopped one of SecuROM's
checks. SecuROM pads with one nop or three, never more (500 moved copies, 2026-11-14), so a run of more is the
crack's, and the docs have it nopping one check, in CPlayerPedData::operator=. The run is only listed if our base's
copy is the .HOODLUM copy with those nops dropped and nothing else changed: each instruction the same bytes, and a
branch to the same instruction. Its row has the function, the run's address and length in the cracked exe, and the
compact exe's address of the instruction the nops stood before, which is where try-func.py leaves out the code SecuROM's
check had taken the place of, for a dual function only.
"""
import csv
import os
import sys

import pefile
from capstone import CS_ARCH_X86, CS_GRP_BRANCH_RELATIVE, CS_MODE_32, Cs
from capstone.x86 import X86_OP_IMM

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build

BASE = os.path.join(build.ROOT, "deps", "compact", "gta_sa_compact.exe")
CRACKED = os.path.join(build.ROOT, "deps", "game", "gta_sa.exe")
FUNCTIONS = os.path.join(build.ROOT, "tools", "report", "functions.csv")
OUTPUT = os.path.join(build.ROOT, "tools", "securom", "rewritten.csv")
NOPPED = os.path.join(build.ROOT, "tools", "securom", "crack-nops.csv")
MOVED_TO = b".HOODLUM"
# SecuROM's own padding is one nop or three in a row; a longer run is the crack's
SECUROM_NOPS = 3


def branch_target(i):
    if i.group(CS_GRP_BRANCH_RELATIVE) and i.operands and i.operands[0].type == X86_OP_IMM:
        return i.operands[0].imm & 0xFFFFFFFF
    return None


def nopped_runs(address, size, target, base_image, cracked_image, image_base):
    """The runs of the crack's nops in a moved function's .HOODLUM copy at target, as (start, length, at) where at is our
    base's address of the instruction they were before, if our base is the copy with them dropped and nothing else."""
    md = Cs(CS_ARCH_X86, CS_MODE_32)
    md.detail = True
    copy = list(md.disasm(cracked_image[target - image_base : target - image_base + size], target))
    runs, k = [], 0
    while k < len(copy):
        j = k
        while j < len(copy) and copy[j].mnemonic == "nop" and copy[j].size == 1:
            j += 1
        if j - k > SECUROM_NOPS and j < len(copy):
            runs.append((k, j))
        k = max(j, k + 1)
    if not runs:
        return []
    ours = list(md.disasm(base_image[address - image_base : address - image_base + size], address))
    dropped = {n for k, j in runs for n in range(k, j)}
    kept = [i for n, i in enumerate(copy) if n not in dropped]
    index = {i.address: n for n, i in enumerate(kept)}
    # the dropped nops' addresses are the next kept instruction's
    for k, j in runs:
        for n in range(k, j):
            index[copy[n].address] = index[copy[j].address]
    our_index = {i.address: n for n, i in enumerate(ours)}
    reached = 0
    for n, (a, b) in enumerate(zip(ours, kept)):
        ta, tb = branch_target(a), branch_target(b)
        if ta is not None or tb is not None:
            inside = (ta in our_index, tb in index)
            if ta is None or tb is None or inside[0] != inside[1]:
                print(f"{address:x}: our base's {a.mnemonic} {a.op_str} at {a.address:x} isn't the copy's {b.mnemonic} {b.op_str}")
                return []
            if inside[0] and our_index[ta] != index[tb] or not inside[0] and ta != tb:
                print(f"{address:x}: our base's branch at {a.address:x} doesn't go where the copy's does")
                return []
            if inside[0]:
                reached = max(reached, our_index[ta])
        elif a.bytes != b.bytes:
            print(f"{address:x}: our base has {a.mnemonic} {a.op_str} at {a.address:x}, the copy {b.mnemonic} {b.op_str}")
            return []
        # what's after the last ret nothing branches past is junk, the cracked exe's own bytes there
        if a.mnemonic in ("ret", "jmp") and reached <= n:
            break
    else:
        print(f"{address:x}: our base and the copy don't end together")
        return []
    return [(copy[k].address, j - k, ours[index[copy[j].address]].address) for k, j in runs]


def image(path):
    pe = pefile.PE(path, fast_load=True)
    return pe, bytes(pe.get_memory_mapped_image()), pe.OPTIONAL_HEADER.ImageBase


def main():
    if not os.path.exists(CRACKED):
        sys.exit(f"{CRACKED} is needed, which is the cracked 1.0 US exe")
    _, base_image, image_base = image(BASE)
    cracked_pe, cracked_image, _ = image(CRACKED)
    moved_to = [
        (image_base + s.VirtualAddress, image_base + s.VirtualAddress + s.Misc_VirtualSize)
        for s in cracked_pe.sections if s.Name.rstrip(b"\0") == MOVED_TO
    ]
    if not moved_to:
        sys.exit(f"{CRACKED} has no {MOVED_TO.decode()} section, so it isn't the cracked exe")
    rows = []
    nopped = []
    with open(FUNCTIONS) as f:
        for row in csv.DictReader(f):
            address, size = int(row["address"], 16), int(row["size"])
            ours = base_image[address - image_base : address - image_base + size]
            theirs = cracked_image[address - image_base : address - image_base + size]
            if ours == theirs:
                continue
            if theirs[0] == 0xE9:
                target = (address + 5 + int.from_bytes(theirs[1:5], "little", signed=True)) & 0xFFFFFFFF
                if any(start <= target < end for start, end in moved_to):
                    rows.append({"address": f"{address:x}", "kind": "moved", "ranges": ""})
                    for start, length, at in nopped_runs(address, size, target, base_image, cracked_image, image_base):
                        nopped.append({"address": f"{address:x}", "hoodlum": f"{start:x}", "nops": length, "at": f"{at:x}"})
                    continue
            # each run of bytes that differ, as the address it starts at and the one after it ends
            ranges, start = [], None
            for i in range(size + 1):
                differs = i < size and ours[i] != theirs[i]
                if differs and start is None:
                    start = i
                elif not differs and start is not None:
                    ranges.append(f"{address + start:x}-{address + i:x}")
                    start = None
            rows.append({"address": f"{address:x}", "kind": "patched", "ranges": " ".join(ranges)})
    with open(OUTPUT, "w", newline="") as f:
        writer = csv.DictWriter(f, ["address", "kind", "ranges"], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    with open(NOPPED, "w", newline="") as f:
        writer = csv.DictWriter(f, ["address", "hoodlum", "nops", "at"], lineterminator="\n")
        writer.writeheader()
        writer.writerows(nopped)
    moved = sum(row["kind"] == "moved" for row in rows)
    print(f"wrote {OUTPUT}: {moved} moved and {len(rows) - moved} patched functions")
    print(f"wrote {NOPPED}: {len(nopped)} checks the crack nopped")


if __name__ == "__main__":
    main()
