"""Where the original has each library's code and data, by the library's own objects (tools/libraries/libraries.csv and
tools/libraries/), and the library files themselves.

tools/libraries/libraries.csv names each library and its path: for a proprietary one, the file of deps/ it's in, with that
file's sha256; for an open-source one, its folder of thirdparty/ (libjpeg, libpng, zlib; no sha256, as
tools/vendor-thirdparty.py checks the folder against the release), its members then being the objects libsource.py
makes of it (jutils.obj of jutils.c) as its project of ide/vs2025 compiles them (#4817); for the import tables,
imports.obj and delayimp.obj, the members tools/imports.py wrote LINK's tables as until #4886.
tools/libraries/<library>.csv has a row per
library function the exe has: its address, the label IDA gave it, the member of the archive and the section of that
member it's in (numbered from 1, as dumpbin numbers them), the library's own name for it, its slot's size and the fill
after it. A member built with /Gy has a section per function; one built without it has one .text for several of
them, and then that section takes its first function's slot and the ones after it, their rows naming the same
section. tools/libraries/<library>-data.csv has the library's data sections the same way, a common symbol (an
uninitialised C global, which has no section) as a row of section 0. (tools/libraries/<library>-references.csv, the
labels the asm called what the library's code referred to outside its slots, went with #4873, as nothing read them.)

LINK links the libraries themselves (link/gta_sa.rsp: the archives of deps/, libjpeg's objects, libpng's and zlib's in
RenderWare's archives), so nothing here is linked: the rows are what tools read of where library code is (try-func.py,
report.py, export-symbols.py's names, check-relocation.py's import tables, link7.py --check-response's place for
libjpeg's objects). Until #4873 labels() gave the names build.py's linker script set for them, which linksymbols.py
left out of the symbols files as the script's layout map did. Until #4869, write() took each member a row names out of its
library and readied it for the script, which placed it at its slot.
"""
import csv
import hashlib
import os
import sys


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIBRARIES = os.path.join(ROOT, "tools", "libraries", "libraries.csv")
FOLDER = os.path.join(ROOT, "tools", "libraries")
ARCHIVE = b"!<arch>\n"
MEMBER_HEADER = 60
IMPORT_OBJECT = b"\0\0\xff\xff"
# <library>-data.csv has the data placed from the objects, as <library>.csv has the code (tools/library-data.py)
DATA_SUFFIX = "-data.csv"
CODE, DATA = "code", "data"
# the section a row of a common has, as COFF numbers a common symbol's: it has none
COMMON = 0


def libraries():
    """tools/libraries/libraries.csv by library."""
    with open(LIBRARIES) as f:
        return {row["library"]: row for row in csv.DictReader(f)}


def read_file(path):
    if not os.path.exists(path):
        return []
    with open(path) as f:
        return list(csv.DictReader(f))


def read():
    """Every library's functions and data by address, each row with its library and its kind."""
    rows = {}
    for library in libraries():
        for kind, suffix in ((CODE, ".csv"), (DATA, DATA_SUFFIX)):
            for row in read_file(os.path.join(FOLDER, library + suffix)):
                rows[int(row["address"], 16)] = dict(row, library=library, kind=kind)
    return rows


def slots(rows=None):
    """The placed sections by the address of their first function: (library, member, section, the slot's size, its fill,
    and the addresses of the functions in it)."""
    rows = read() if rows is None else rows
    found = {}
    for address in sorted(rows):
        row = rows[address]
        key = (row["library"], row["member"], int(row["section"]))
        if key[2] == COMMON:
            # each common is a slot of its own, as a member's commons aren't one section
            key += (address,)
        found.setdefault(key, []).append(address)
    placed = {}
    for key, addresses in found.items():
        library, member, section = key[:3]
        for before, after in zip(addresses, addresses[1:]):
            if before + int(rows[before]["size"]) != after:
                sys.exit(f"{library}: {after:x} is in the section of {addresses[0]:x}, but doesn't come right after {before:x}")
        size = addresses[-1] + int(rows[addresses[-1]]["size"]) - addresses[0]
        placed[addresses[0]] = (library, member, section, size, rows[addresses[-1]]["fill"], addresses)
    return placed


def members(path):
    """An archive's members, as (name, data), with their long names, but for the import objects, which hold no code."""
    with open(path, "rb") as f:
        data = f.read()
    if data[:len(ARCHIVE)] != ARCHIVE:
        sys.exit(f"{path} isn't an archive")
    position = len(ARCHIVE)
    names = b""
    while position + MEMBER_HEADER <= len(data):
        header = data[position:position + MEMBER_HEADER]
        name = header[:16].rstrip()
        size = int(header[48:58])
        body = data[position + MEMBER_HEADER:position + MEMBER_HEADER + size]
        position += MEMBER_HEADER + size + (size & 1)
        if name == b"//":
            names = body
        elif name == b"/":
            continue
        elif name[:1] == b"/" and name[1:].isdigit():
            start = int(name[1:])
            end = min(i for i in (names.find(b"\0", start), names.find(b"/\n", start), len(names)) if i >= 0)
            yield names[start:end].decode("latin-1"), body
        elif body[:4] != IMPORT_OBJECT:
            yield name.decode("latin-1").rstrip("/"), body


def library_file(row):
    """A library's file in deps/, checked, or a clear stop where it isn't there or isn't the one the rows are for."""
    path = os.path.join(ROOT, "deps", *row["path"].split("/"))
    if not os.path.exists(path):
        sys.exit(f"{os.path.relpath(path, ROOT)} isn't there: {row['library']}'s code is linked from it. "
                 "tools/fetch-deps.sh and extract-deps.sh put it there, as does package-deps.py's zip")
    with open(path, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    if digest != row["sha256"]:
        sys.exit(f"{os.path.relpath(path, ROOT)} isn't the library tools/libraries/libraries.csv is for: its sha256 is {digest}")
    return path
