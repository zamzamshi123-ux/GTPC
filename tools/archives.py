#!/usr/bin/env python3
"""RenderWare's libraries as LIB.EXE archives, as the original's linker was given them (#3752; docs/decompiling.md#
linking-with-link-70). It's an extra product for tools/link7.py: build.py's ld link doesn't use them.

usage: archives.py

link/lib/'s LIB response files are the archives' source (#4817; they were derived from config/archives.csv until then):
read() gives each archive's members in its order (the first member first), the archives in the order link/gta_sa.rsp
gives them to LINK:

- input `src/...`: the object of that file of src/ (cl's or ML's, unchanged), as member `member`;
- input a library of tools/libraries/libraries.csv that's compiled from thirdparty/ (libpng, zlib), with a member: that
  member of libsource.py's objects;
- input a library of tools/libraries/libraries.csv with no member (d3dx9), or a .lib of deps/: all of that archive's members.

The split and the member order are the RW 3.6 SDK's (deps/rw36, which is reference only, never linked): each of
src/RenderWare's files is a member of the SDK library that has a member of its name, and rtpng.lib has libpng's and
zlib's. The SDK's rwcore.lib has DirectX 9.0b's d3d9.lib in it (its 7 import members, byte for byte) and its
rpworld.lib has DirectX 9.0b's d3dx9.lib (its 205 members, byte for byte), so ours have them too. LIB puts the
members of a library it's given first, and the objects after them in the reverse of its command line's order
(LIB 7.0 does as the SDK's archives show), so the objects are given last first, and the archive's order is checked.

`archives.py` alone builds build/lib/<archive>.lib from build.py's objects (run it first): cl's objects as cl wrote
them (build/src/<stem>.obj), the .asm files of src/ assembled with ML, and libsource.py's objects. link7.py builds
them in build/link7/archives/ from the objects it links.
"""
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vc7  # noqa: E402

ROOT = vc7.ROOT
LINK = os.path.join(ROOT, "link")
FOLDER = os.path.join(ROOT, "build", "lib")
ARCHIVE = b"!<arch>\n"
MEMBER_HEADER = 60
# a response file's /OUT of an archive, and its other lines: a library of deps/ taken whole, cl's object of a file of
# src/, ML's, a library's member (libsource.py's)
OUT = re.compile(r"^/OUT:archives\\([^\\]+)\.lib$", re.I)


def lines_of(path):
    with open(path) as f:
        return [line.strip() for line in f if line.strip()]


def read():
    """RenderWare's archives as link/lib/'s LIB response files have them (#4817: they're the source, as LIB reads
    them), {archive: [(member, input)]}: the archives in the order link/gta_sa.rsp gives them to LINK, each one's
    inputs first member first (its response file has them last first, as LIB writes its command line's objects
    reversed). An input is a library of tools/libraries/libraries.csv or a path of deps/ taken whole (no member), a file of src/
    (member: its object's name), or a library compiled from thirdparty/ with the member its response file names."""
    import build

    by_stem = {stem(source).lower(): source for source in build.unit_sources()}
    responses = {}
    for name in sorted(os.listdir(os.path.join(LINK, "lib"))):
        if not name.endswith(".rsp"):
            continue
        lines = lines_of(os.path.join(LINK, "lib", name))
        out = next((OUT.match(line) for line in lines if OUT.match(line)), None)
        if out:
            responses[out[1].lower()] = (name, lines)
    order = [OUT.match("/OUT:" + line.strip('"'))[1] for line in lines_of(os.path.join(LINK, "gta_sa.rsp"))
             if OUT.match("/OUT:" + line.strip('"'))]
    libraries_by_path = library_paths()
    found = {}
    for archive in order:
        if archive.lower() not in responses:
            sys.exit(f"link/gta_sa.rsp links archives\\{archive}.lib, which no response file of link/lib/ makes")
        name, lines = responses[archive.lower()]
        rows, objects = [], []
        for line in lines:
            if line.startswith("/"):
                continue
            path = line.strip('"')
            parts = path.split("\\")
            if path.lower().endswith(".lib"):
                deps = os.path.normpath(os.path.join(ROOT, "build", "link7", *parts))
                relative = os.path.relpath(deps, ROOT).replace(os.sep, "/")
                rows.append(("", libraries_by_path.get(relative.lower(), relative)))
            elif parts[0] in ("..", "asm") and len(parts) in (2, 3):
                source = by_stem.get(parts[-1][:-4].lower())
                if source is None:
                    sys.exit(f"link/lib/{name} has {path}, which is no Matching unit of ide/vs2025's projects")
                objects.append((os.path.basename(source).rsplit(".", 1)[0] + ".obj", source))
            elif len(parts) == 2:
                objects.append((parts[1], parts[0]))
            else:
                sys.exit(f"link/lib/{name}: can't read {line}")
        found[archive] = rows + objects[::-1]
    return found


def library_paths():
    """{path of a library file of tools/libraries/libraries.csv, from the root, lowercase: its name}."""
    import libraries

    return {f"deps/{row['path']}".lower(): name for name, row in libraries.libraries().items()
            if row["path"].endswith((".lib", ".LIB", ".Lib"))}


def stem(source):
    """The name build.py gives a file of src/'s object: src_RenderWare_world_baclump of src/RenderWare/world/baclump.c."""
    return source.replace("/", "_").rsplit(".", 1)[0]


def sources():
    """{file of src/: (archive, member)}."""
    return {source: (archive, member) for archive, rows in read().items() for member, source in rows
            if source.startswith("src/")}


def library_members():
    """{(library, member): archive} of the members taken from a library of tools/libraries/libraries.csv."""
    return {(source, member): archive for archive, rows in read().items() for member, source in rows
            if member and not source.startswith("src/")}


def whole():
    """{library or path of deps/: archive} of the archives whose members all go in one of ours."""
    return {source: archive for archive, rows in read().items() for member, source in rows if not member}


def whole_path(source):
    """The .lib of deps/ a row with no member takes: a library of tools/libraries/libraries.csv (checked by its sha256) or a
    path of deps/."""
    if source.startswith("deps/"):
        path = os.path.join(ROOT, *source.split("/"))
        if not os.path.exists(path):
            sys.exit(f"{source} isn't there: a response file of link/lib/ takes its members")
        return path
    import libraries
    return libraries.library_file(libraries.libraries()[source])


def member_names(path):
    """An archive's members' names, in order, import objects too."""
    with open(path, "rb") as f:
        data = f.read()
    if data[:len(ARCHIVE)] != ARCHIVE:
        sys.exit(f"{path} isn't an archive")
    position, names, found = len(ARCHIVE), b"", []
    while position + MEMBER_HEADER <= len(data):
        header = data[position:position + MEMBER_HEADER]
        name = header[:16].rstrip()
        size = int(header[48:58])
        if name == b"//":
            names = data[position + MEMBER_HEADER:position + MEMBER_HEADER + size]
        elif name != b"/":
            if name[:1] == b"/" and name[1:].isdigit():
                start = int(name[1:])
                name = names[start:names.index(b"\0", start)]
            found.append(name.decode("latin-1").rstrip("/"))
        position += MEMBER_HEADER + size + (size & 1)
    return found


def build(object_of, folder=FOLDER):
    """Writes each archive of link/lib/ (read) into folder, its members' objects copied into folder/<archive>/
    under their member names. object_of gives an input's object, a path or its bytes: a file of src/ by its path, a
    library's member by (library, member). Returns the archives' paths in command-line order."""
    made = []
    for archive, rows in read().items():
        work = os.path.join(folder, archive)
        shutil.rmtree(work, ignore_errors=True)
        os.makedirs(work)
        libraries_, objects, expected = [], [], []
        for member, source in rows:
            if not member:
                path = whole_path(source)
                libraries_.append(vc7.winpath(path))
                # LIB writes a library's members in the reverse of their order in it
                expected += reversed(member_names(path))
                continue
            found = object_of(source if source.startswith("src/") else (source, member))
            target = os.path.join(work, member)
            if os.path.exists(target):
                sys.exit(f"{archive} has two members {member}")
            if isinstance(found, bytes):
                with open(target, "wb") as f:
                    f.write(found)
            else:
                shutil.copyfile(found, target)
            objects.append(member)
            expected.append(member)
        output = os.path.join(folder, archive + ".lib")
        if os.path.exists(output):
            os.remove(output)
        # the objects last first: LIB writes them in the reverse of its command line's order
        result = vc7.run("LIB.EXE", ["/NOLOGO", "/MACHINE:X86", f"/OUT:{vc7.winpath(output)}"] + libraries_
                         + list(reversed(objects)), work)
        if result.returncode or not os.path.exists(output):
            sys.exit(f"LIB didn't make {archive}.lib: {result.stdout[-2000:]}{result.stderr[-500:]}")
        if member_names(output) != expected:
            sys.exit(f"{archive}.lib's members aren't in its response file's order")
        made.append(output)
    return made


def build_objects():
    """object_of for build.py's objects: cl's as it wrote them, ML's of the .asm files, libsource.py's."""
    import libraries
    import libsource

    found = libraries.libraries()
    asm = os.path.join(FOLDER, "asm")

    def object_of(key):
        if isinstance(key, tuple):
            library, member = key
            return libsource.objects(found[library], [member])[member]
        if key.endswith(".asm"):
            os.makedirs(asm, exist_ok=True)
            result = vc7.run("ML.EXE", vc7.ML_FLAGS + [f"/Fo{stem(key)}.obj", vc7.winpath(os.path.join(ROOT, key))], asm)
            if result.returncode:
                sys.exit(result.stdout)
            return os.path.join(asm, stem(key) + ".obj")
        path = os.path.join(ROOT, "build", "src", stem(key) + ".obj")
        if not os.path.exists(path):
            sys.exit(f"no object of cl's for {key}: run tools/build.py first")
        return path
    return object_of



def problems():
    """Whether link/lib/'s LIB response files, which are RenderWare's archives' source (#4817), and the canonical
    projects agree: every Matching unit of renderware, zlib and libpng is in exactly one archive, and every member of
    one is such a unit. A problem a line. gen-ide.py --check runs it (link7.py --check-response did until #4886)."""
    import collections

    import build

    found = []
    members = collections.Counter(source for rows in read().values() for member, source in rows
                                  if member and source.startswith("src/"))
    for library_name, member in library_members():
        members[f"{library_name}/{member}"] += 1
    wanted = collections.Counter()
    for unit in build.matching_units().values():
        if unit.project == "renderware" and not unit.path.lower().endswith(".rc"):
            wanted[unit.path] += 1
        elif unit.project in ("zlib", "libpng") and unit.toolchain:
            wanted[f"{unit.project}/{os.path.basename(unit.path).rsplit('.', 1)[0]}.obj"] += 1
    for name in sorted(set(members) | set(wanted)):
        if members[name] != wanted[name]:
            where = "in no archive" if not members[name] else f"in {members[name]} archives"
            found.append(f"{name} is {where} of link/lib/, and {'a' if wanted[name] else 'no'} Matching unit of "
                         "ide/vs2025's renderware, zlib or libpng")
    return found


def main():
    for path in build(build_objects()):
        print(f"{os.path.relpath(path, ROOT)}: {len(member_names(path))} members")


if __name__ == "__main__":
    main()
