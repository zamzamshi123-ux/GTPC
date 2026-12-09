#!/usr/bin/env python3
"""Writes deps/vc7/LIB/crt/LIBCMT.LIB, the C runtime LINK 7.0 links the game with (#4818): deps' LIBCMT.LIB with
mbtoupr.obj's .text 4-aligned, and nothing else changed. It's run once when deps/ is made (tools/extract-deps.sh, or
by hand after copying your own VS.NET 2002 into deps/), and tools/package-deps.py's zip has its output, so the build
only reads it (link7.py's /LIBPATH, link/gta_sa.rsp's).

usage: crt-library.py [--check]

Why: the original has 2 `cc` at 8370ce, between strupr.obj's code and mbtoupr.obj's (`__mbctoupper` at 8370d0, which
chdir.obj calls), which one search of LIBCMT loads one after the other. deps/vc7's LIBCMT.LIB (VS.NET 2002 RTM, and
SP1's is the same) has mbtoupr.obj's .text 1-aligned, so LINK puts it at 8370ce, and everything after it in .text (the
KERNEL32 thunks, the funclets, the initialisers) and every pointer to that is 2 or 0x10 early. Nothing in deps/ has a
mbtoupr.obj aligned otherwise, so this copy stands in for the original's build of LIBCMT: that member's .text
alignment field (IMAGE_SCN_ALIGN_*) raised, which LINK finds through /LIBPATH ahead of LIB's (the objects'
/DEFAULTLIB:LIBCMT.LIB still names it, so the libraries' order and LIBCMT's search are deps' library's). 8370d0 is
16-aligned, so 2, 4, 8 and 16 all give the original's image: 4 it is, the alignment of the RTM's own 4-aligned
members. If the original's LIBCMT ever turns up, it replaces the copy. LIBCMT.PDB is copied next to it where it's
there (LINK's /DEBUG looks for it, LNK4099 otherwise; the zip has no .pdb).

--check only says whether the copy is there and is what this writes.
"""
import os
import shutil
import struct
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE = os.path.join(ROOT, "deps", "vc7", "LIB", "LIBCMT.LIB")
FOLDER = os.path.join(ROOT, "deps", "vc7", "LIB", "crt")
OUTPUT = os.path.join(FOLDER, "LIBCMT.LIB")
ALIGNED = {"build\\intel\\mt_obj\\mbtoupr.obj": 4}
ARCHIVE = b"!<arch>\n"
MEMBER_HEADER = 60


def patched():
    """deps' LIBCMT.LIB with ALIGNED's members' .text aligned as it says."""
    if not os.path.exists(SOURCE):
        sys.exit(f"{os.path.relpath(SOURCE, ROOT)} is missing: README.md's \"Getting started\" says where it comes from")
    with open(SOURCE, "rb") as f:
        data = bytearray(f.read())
    if data[:len(ARCHIVE)] != ARCHIVE:
        sys.exit(f"{os.path.relpath(SOURCE, ROOT)} isn't an archive")
    position, names, left = len(ARCHIVE), b"", dict(ALIGNED)
    while position + MEMBER_HEADER <= len(data):
        header = bytes(data[position:position + MEMBER_HEADER])
        name = header[:16].rstrip()
        size = int(header[48:58])
        body = position + MEMBER_HEADER
        if name == b"//":
            names = bytes(data[body:body + size])
        elif name[:1] == b"/" and name[1:].isdigit():
            start = int(name[1:])
            member = names[start:names.index(b"\0", start)].decode("latin-1")
            if member in left:
                count, optional = struct.unpack_from("<H", data, body + 2)[0], struct.unpack_from("<H", data, body + 16)[0]
                texts = [body + 20 + optional + 40 * i for i in range(count)
                         if data[body + 20 + optional + 40 * i:][:8].rstrip(b"\0") == b".text"]
                if len(texts) != 1:
                    sys.exit(f"{member} in {os.path.relpath(SOURCE, ROOT)} has {len(texts)} .text sections, not 1")
                flags = struct.unpack_from("<I", data, texts[0] + 36)[0]
                align = left.pop(member)
                struct.pack_into("<I", data, texts[0] + 36, flags & ~0xf00000 | (align.bit_length() << 20))
        position = body + size + (size & 1)
    if left:
        sys.exit(f"{os.path.relpath(SOURCE, ROOT)} has no {', '.join(left)}")
    return bytes(data)


def main():
    data = patched()
    if "--check" in sys.argv:
        if not os.path.exists(OUTPUT):
            sys.exit(f"{os.path.relpath(OUTPUT, ROOT)} is missing: run tools/crt-library.py")
        with open(OUTPUT, "rb") as f:
            if f.read() != data:
                sys.exit(f"{os.path.relpath(OUTPUT, ROOT)} isn't deps' LIBCMT.LIB with mbtoupr.obj 4-aligned: run "
                         "tools/crt-library.py")
        print(f"{os.path.relpath(OUTPUT, ROOT)} is up to date")
        return
    os.makedirs(FOLDER, exist_ok=True)
    with open(OUTPUT, "wb") as f:
        f.write(data)
    if os.path.exists(SOURCE[:-4] + ".PDB"):
        shutil.copyfile(SOURCE[:-4] + ".PDB", os.path.join(FOLDER, "LIBCMT.PDB"))
    print(f"wrote {os.path.relpath(OUTPUT, ROOT)}")


if __name__ == "__main__":
    main()
