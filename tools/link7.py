#!/usr/bin/env python3
"""Links the game with VS.NET 2002's LINK.EXE 7.0, as the original was linked (#3736; docs/decompiling.md#linking-with-link-70),
from the checked-in response file link/gta_sa.rsp.

usage: link7.py --matching [--compact]
       link7.py --nonmatching [--fixes]

What LINK is given is what the original's linker was given, as far as the tree has it, all in link/gta_sa.rsp, each
path from build/link7/, where LINK runs:

- **The flags** the original's image says: /FIXED (no .reloc), /OPT:NOREF (it keeps functions nothing calls),
  /FILEALIGN:0x200, /BASE:0x400000, /SUBSYSTEM:WINDOWS,4.0, /STACK and /HEAP of 0x200000,0x1000, /DELAYLOAD of d3d9,
  DINPUT8, DSOUND and DDRAW, and /DEBUG with the PDB's 80-character path (pdb_flags).
- **Objects, unchanged**, in the original's order: cl's objects of src/ as cl wrote them, what's left of asm/
  (HASP4's code, the data at c9e000) as ML's objects (build.py assembles them), libjpeg's objects (the original has
  them among the game's) and the resources as rc.exe's .res. An object's place is where its first function of its own
  is in the original (an inline copy can be another object's, as LINK keeps a COMDAT from the first object that has
  it); one with no code goes after the object whose data comes just before its own. LINK orders the
  output sections by their first object, code first, so HASP4's _TEXT_HA (data) going ahead of RenderWare's
  baprocfp.asm gives the original's .text, _rwcseg, .rdata, .data, _TEXT_HA, _rwdseg, .rsrc.
- **Libraries as archives**, which LINK pulls members out of as it resolves names, after the objects: RenderWare's 13
  archives, which LIB.EXE makes first, each from its checked-in response file, link/lib/<archive>.rsp (#4817: the
  objects of src/RenderWare, ML's of its .asm files and libsource.py's libpng and zlib, in the response file's
  order, last first, as LIB writes them reversed; rpworld.lib has D3DX in it and rwcore.lib d3d9.lib's imports, as
  the RW 3.6 SDK's do), then the rest in LIBRARY_ORDER's order: DirectInput, QuickTime and the GUID libraries from
  deps/, the import libraries (the Platform SDK's, DirectX 9's, the Ogg Vorbis SDK's and Creative's eax.lib),
  rwcore.lib a second time, DELAYIMP, and the C runtime last (by the objects' /DEFAULTLIB; LIBCMT as deps/vc7/LIB/crt's
  copy, with mbtoupr.obj's .text 4-aligned, standing in for the original's build of it, which tools/crt-library.py
  writes once, #4818).
- **No import thunks, import tables or IAT from asm/**: LINK writes them from the import libraries and /DELAYLOAD,
  and postlink.py's passes write the dump's IAT and the delay-load names' padding over them.
- **Weak externals** of link/weak/<stem>.asm (ML's ALIAS), each right after <stem>.obj, the first object that asks for
  its names, where an object asks for a name nothing defines (#4819, #4820). None are left.

--matching is the link (response_objects makes what the response files name that tools still make: the archives,
libjpeg's, libpng's and zlib's objects, the weak externals' objects, the resources' .res by rc.exe), then
postlink.py's passes as build.py runs them,
for build/link7/gta_sa_original.exe, the compact exe (the SecuROM pass over every dual and equivalent function), held
to link/gta_sa.sha256; build/link7/gta_sa_normal.exe, the normal exe, is LINK's own link as it is, with no pass and
no check (the user's ruling of 2026-12-02, #4822). With --compact, only the first. It prints `matches` and exits 0
only if the compact exe matches; otherwise it says where it differs (build.py's compare) or which pass refused the link, and exits 1. build.py links the same way
(link_response, #4477), after compiling src/ (build.compile_placed).

--nonmatching links the non-matching build with LINK (#3749) from the checked-in response file, as the matching link
is (link_nonmatching, #4869): the objects build.py --nonmatching compiles (NONMATCHING defined in the files of a dual or
equivalent function, tools/securom/securom.csv's) in place of cl's matching ones, on the command line and in RenderWare's archives, in the
response file's order, and no SecuROM pass, header or IAT patch. It writes build/link7/gta_sa_nonmatching.exe and its
map, and the exe's symbols file from that map, build/link7/gta_sa_nonmatching.symbols.txt (linksymbols.py, #4750).
A C or C++ file of src/ nothing is placed from, which the matching build hasn't got (a file someone added: a mod's),
is compiled with NONMATCHING and linked after every object of the response file's (new_sources), so a mod's new
files need nothing more.

The IDE projects' Matching links without this: matching.targets (vs2010, vs2025) and VS.NET 2002's solution
(ide/vs2002/) run LIB and LINK on link/'s response files themselves (ide/README.md, #4821).

**The response file is the order's source of truth**: it's what LINK links by, and the build's match proves it. A new
file of src/ goes in it (and in the canonical projects) by hand. Until #4886, `--check-response` (a gate) derived it
and link/lib/'s LIB response files from config/matched/, config/data/, config/libraries/ and config/archives.csv
(config_order) and held the checked-in ones to that, and `--write-response` wrote them: the bookkeeping it was derived
from went, and the sha256 already proves the order.

The tools read LINK's own map of the matching link (build/link7/gta_sa.map, linkmap.py) for names and addresses:
try-func.py, linksymbols.py, export-symbols.py, bss-order.py, build.py's mismatch report, modernlink.py. Until #4869,
build.py also wrote a GNU ld script of the layout and its map (build/obj/gta_sa.map, write_layout), which these read,
and this had a measurement mode against it (--emulate-order, --emulate-copies, --order-file, --objects, --compare;
the measurements are in docs/decompiling.md), which went with it once LINK's link matched from the sources' order.
"""
import collections
import glob
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import archives as archives_  # noqa: E402
import build  # noqa: E402
import libraries  # noqa: E402
import vc7  # noqa: E402

ROOT = build.ROOT
OUT = os.path.join(build.BUILD, "link7")
# the folder link/'s response files give their paths from: OUT, but for build.py --pdb's link, which runs in a folder of
# its own (build.pdb_requested), where a path out of it (..\..\deps, ..\obj) is given as this one's (rebased)
RESPONSE_FOLDER = OUT
OUTPUT = os.path.join(OUT, "gta_sa.exe")
ASM_SOURCES = sorted(os.path.relpath(p, ROOT).replace(os.sep, "/") for p in glob.glob(os.path.join(ROOT, "src", "**", "*.asm"), recursive=True))
# /DEBUG, as the original was linked (#3736): LINK writes the debug directory first in the .rdata group (858380, 0x1c
# bytes) and the CodeView record in .rdata$debug, between the .rdata group and .rdata$r (88df44): RSDS, the GUID, the
# age and the PDB's path, 0x69 bytes in the original (its cracked exe's moved debug directory says so), so a path of
# 80 characters, 0x6c with its padding. postlink.py zeroes both, as the original's are. The PDB is written next to the
# exe, and the record names it by its path from the repository, which LINK 7.0's /PDBALTPATH gives as it is, the same
# on every machine (/PDB's own would be the full path); the name is padded to make that path 80 characters. The
# response file has the flags this gives for the matching link (link/gta_sa.rsp's /DEBUG, /PDB, /PDBALTPATH)
PDB_PATH_LENGTH = 80


def pdb_flags(stem):
    name = stem.ljust(PDB_PATH_LENGTH - len("build\\link7\\.pdb"), "_") + ".pdb"
    path = "build\\link7\\" + name
    assert len(path) == PDB_PATH_LENGTH, path
    return ["/DEBUG", f"/PDB:{name}", f"/PDBALTPATH:{path}"]


# what LINK's /DEBUG loads besides MSPDB70.DLL, from VS.NET 2002's COMMON7/IDE (tools/extract-deps.sh)
MSOBJ = os.path.join(vc7.VC7, "BIN", "MSOBJ10.DLL")
# the libraries after RenderWare's archives, in the order the original's linker searched them, as its import thunks
# and library members are in its image (docs/decompiling.md#linking-with-link-70), as link/gta_sa.rsp has them:
# the project's own (WinMM's timeEndPeriod after rpmatfx's code, then DINPUT8's thunk and members, DSOUND's, DDRAW's,
# vorbisfile's and WS2_32's thunks, QuickTime's members, EAX's thunk; strmiids' GUIDs, which are data, come after
# dinput8's), Visual Studio's inherited ones (KERNEL32's, USER32's, GDI32's, ADVAPI32's and ole32's thunks, Uuid's GUIDs
# after strmiids'), then rwcore.lib again, and DELAYIMP, which the IDE adds for /DELAYLOAD. rwcore.lib is there twice
# as d3d9dxttex.obj, which only rpmatfx's effectPipesD3D9.obj asks for, comes after all of those and before DELAYIMP's
# and LIBCMT's members: LINK searches the libraries in turn, each once, the default libraries (LIBCMT, LIBCPMT) after
# the command line's, and only then starts again from the first. dxguid's GUIDs don't say where it was: it's put with
# the project's. modernlink.py orders its libraries by this (library_order)
LIBRARY_ORDER = ["d3dx9.lib", "WinMM.Lib", "dinput8.lib", "dsound.lib", "ddraw.lib", "vorbisfile.lib", "WS2_32.Lib",
                 "qtmlClient.lib", "eax.lib", "dxguid.lib", "strmiids.lib", "Kernel32.Lib", "User32.Lib", "Gdi32.Lib",
                 "AdvAPI32.Lib", "Ole32.Lib", "Uuid.Lib", "rwcore.lib", "DELAYIMP.LIB"]
# LIBCMT as the original's build of it had mbtoupr.obj's .text aligned (#3736): deps' copy that tools/crt-library.py
# writes once when deps/ is made (#4818), found through /LIBPATH ahead of LIB's
CRT = os.path.join(vc7.VC7, "LIB", "crt")
# the non-matching link's: its own output, beside the matching link's
NONMATCHING_OUTPUT = os.path.join(OUT, "gta_sa_nonmatching.exe")


def named_flags(name):
    """The flags that name a link's output, the exe, its map and its PDB, for a link of its own beside the matching
    one: the non-matching link's, securom.py's trial's (link_response's name), check-relocation.py's moved link's."""
    return {"/OUT:gta_sa.exe": f"/OUT:gta_sa_{name}.exe", "/MAP:gta_sa.map": f"/MAP:gta_sa_{name}.map",
            **dict(zip(pdb_flags("gta_sa"), pdb_flags(f"gta_sa_{name}")))}


# --matching's two exes, the compact one held to link/gta_sa.sha256, and the normal one LINK's own link, as build.py's
# are
MATCHING_ORIGINAL = os.path.join(OUT, "gta_sa_original.exe")
MATCHING_NORMAL = os.path.join(OUT, "gta_sa_normal.exe")
# the matching link's command line, checked in (link_response, #4816): LINK's flags and inputs, each from
# build/link7/; and the sources of the weak externals it names (weak\<stem>.obj: ML's object of link/weak/<stem>.asm,
# given right after <stem>.obj, the first object that asks for those names; none are left)
RESPONSE = os.path.join(ROOT, "link", "gta_sa.rsp")
WEAK_SOURCES = os.path.join(ROOT, "link", "weak")
# RenderWare's archives' LIB response files (response_objects, #4817), each run from build/link7/
LIB_RESPONSES = os.path.join(ROOT, "link", "lib")


def library_order(ours, others, loose):
    """The libraries on LINK's command line: RenderWare's archives (link/gta_sa.rsp's order, archives.read), then the others in
    LIBRARY_ORDER's, any it doesn't name last. An archive whose members all went into one of ours (d3dx9.lib into
    rpworld.lib, d3d9.lib into rwcore.lib) isn't given itself, but for --objects."""
    merged = set() if loose else {archives_.whole_path(source) for source in archives_.whole()}
    others = [path for path in others if path not in merged]
    by_name = {os.path.basename(path).lower(): path for path in others}
    for path in [p for p in ours if os.path.basename(p).lower() in {name.lower() for name in LIBRARY_ORDER}]:
        # one of ours given a second time: LINK searches a library once for each path it's given, and only once for
        # the same path given twice, so the second is a copy in another folder
        again = os.path.join(os.path.dirname(path), "again", os.path.basename(path))
        os.makedirs(os.path.dirname(again), exist_ok=True)
        shutil.copyfile(path, again)
        by_name[os.path.basename(path).lower()] = again
    named = [by_name[name.lower()] for name in LIBRARY_ORDER if name.lower() in by_name]
    return ours + named + [path for path in others if path not in named]


def crt_library():
    """The /LIBPATH that has LINK take deps/vc7/LIB/crt/LIBCMT.LIB (tools/crt-library.py's) for the objects'
    /DEFAULTLIB:LIBCMT.LIB, or a clear stop where it isn't there."""
    if not os.path.exists(os.path.join(CRT, "LIBCMT.LIB")):
        sys.exit(f"{os.path.relpath(os.path.join(CRT, 'LIBCMT.LIB'), ROOT)} is missing: run tools/crt-library.py once "
                 "(deps zips from before #4818 haven't got it)")
    # quoted, as it's read from the response file (run_link) and the folder may have a space in its name
    return f'/LIBPATH:"{vc7.winpath(CRT)}"'


def unresolved(log):
    return sorted({m[1] or m[2] for m in re.finditer(r"unresolved external symbol (?:\"[^\"]*\" \((\S+)\)|(\S+))", log)})


def response_inputs(lines):
    """The inputs of a response file's lines (its flags left out), unquoted, as it gives them."""
    return [line.strip('"') for line in lines if not line.startswith("/")]


def source_stems():
    """{stem: file of src/} of every C, C++ and asm file of src/, by the stem build.py names its object by."""
    found = {}
    for folder, _, names in os.walk(os.path.join(ROOT, "src")):
        for name in names:
            if name.endswith((".c", ".cpp", ".asm")):
                source = os.path.relpath(os.path.join(folder, name), ROOT).replace(os.sep, "/")
                found[archives_.stem(source)] = source
    return found


def assemble_into(source, folder, stem):
    """ML's object of a .asm file, in folder as stem.obj."""
    os.makedirs(folder, exist_ok=True)
    # build.py --pdb's with ML's debug information, as cl's objects have theirs
    flags = vc7.ML_FLAGS + (["/Zi"] if build.PDB_BUILD else [])
    result = vc7.run("ML.EXE", flags + [f"/Fo{stem}.obj", vc7.winpath(source)], folder)
    if result.returncode:
        sys.exit(result.stdout)
    return os.path.join(folder, stem + ".obj")


def read_response(path):
    with open(path) as f:
        return [line.rstrip("\n") for line in f if line.strip()]


def lib_responses():
    """{name: lines} of link/lib/'s LIB response files, in their names' order."""
    if not os.path.isdir(LIB_RESPONSES):
        return {}
    return {name: read_response(os.path.join(LIB_RESPONSES, name))
            for name in sorted(os.listdir(LIB_RESPONSES)) if name.endswith(".rsp")}


def thirdparty_objects(inputs):
    """libsource.py's objects of libjpeg, libpng and zlib, wherever the response files name one
    (<library>\\<member>.obj), into build/link7/<library>/: compiled from thirdparty/prepared/'s copies (zlib from its
    folder), as the IDE's Matching compiles them (#4817)."""
    import libsource

    found = libraries.libraries()
    wanted = collections.defaultdict(list)
    for path in inputs:
        parts = path.split("\\")
        if len(parts) == 2 and parts[0] in found and libsource.is_source(found[parts[0]]["path"]):
            wanted[parts[0]].append(parts[1])
    for library, members in sorted(wanted.items()):
        os.makedirs(os.path.join(OUT, library), exist_ok=True)
        for member, data in libsource.objects(found[library], sorted(set(members))).items():
            with open(os.path.join(OUT, library, member), "wb") as f:
                f.write(data)


def rebased(line):
    """A response file's line as LINK or LIB take it in OUT: as it is, but where OUT isn't RESPONSE_FOLDER (build.py
    --pdb's link), a path out of the folder (..\\), an input's or /LIBPATH's, as RESPONSE_FOLDER's, absolute. cl's
    objects (..\\src\\) are left to response_objects' compiled ones."""
    if os.path.normpath(OUT) == os.path.normpath(RESPONSE_FOLDER):
        return line
    flag = "/LIBPATH:" if line.upper().startswith("/LIBPATH:") else ""
    path = line[len(flag):].strip('"')
    if not path.startswith("..\\") or path.startswith("..\\src\\"):
        return line
    absolute = os.path.normpath(os.path.join(RESPONSE_FOLDER, *path.split("\\")))
    return f'{flag}"{vc7.winpath(absolute)}"'


def response_objects(compiled_folder=None, compiled=None):
    """--matching's inputs that are made before LINK runs, where the checked-in response files name them, all under
    build/link7/: RenderWare's archives, each by LIB.EXE from its response file of link/lib/ (rwcore.lib a second time
    into archives/again/, as LINK searches one path once), from cl's objects, ML's of src/'s .asm files (asm\\) and
    libpng's and zlib's; libjpeg's, libpng's and zlib's objects (thirdparty_objects) and the weak externals' objects (ML's of link/weak/). Gives the response file's lines as LINK takes them: with
    compiled_folder, cl's objects (..\\src\\<stem>.obj) are that folder's instead (compiled_objects), in the LIB
    response files too; compiled, if given, is {stem: object} of cl's objects to give instead (the non-matching
    link's, nonmatching_objects)."""
    lines = read_response(RESPONSE)
    libs = lib_responses()
    inputs = response_inputs(lines) + [p for rows in libs.values() for p in response_inputs(rows)]
    stems = source_stems()
    if compiled is None and compiled_folder:
        wanted = [stems[p.split("\\")[-1][:-4]] for p in inputs if p.startswith("..\\src\\")]
        compiled = compiled_objects(sorted(set(wanted)), compiled_folder)

    def given(rows):
        if not compiled:
            return [rebased(line) for line in rows]
        result = []
        for line in map(rebased, rows):
            path = line.strip('"')
            if path.startswith("..\\src\\"):
                stem = path.split("\\")[-1][:-4]
                if stem not in compiled:
                    sys.exit(f"no object of cl's for {path}")
                line = f'"{vc7.winpath(compiled[stem])}"'
            result.append(line)
        return result

    thirdparty_objects(inputs)
    # the resources' .res the response file names, rc.exe's (build.compile_resources, done again only when the
    # script or the icon changed): build.py's script compiled it for its own object until #4869
    if "..\\rsrc\\gta_sa.res" in inputs:
        build.compile_resources()
    shutil.rmtree(os.path.join(OUT, "weak"), ignore_errors=True)
    shutil.rmtree(os.path.join(OUT, "asm"), ignore_errors=True)
    for path in inputs:
        stem = path.split("\\")[-1][:-4]
        if path.startswith("asm\\") and not os.path.exists(os.path.join(OUT, "asm", stem + ".obj")):
            assemble_into(os.path.join(ROOT, stems[stem]), os.path.join(OUT, "asm"), stem)
        elif path.startswith("weak\\"):
            assemble_into(os.path.join(WEAK_SOURCES, stem + ".asm"), os.path.join(OUT, "weak"), stem)
    folder = os.path.join(OUT, "lib")
    shutil.rmtree(folder, ignore_errors=True)
    os.makedirs(folder)
    for name, rows in libs.items():
        out = next(line[len("/OUT:"):] for line in rows if line.startswith("/OUT:"))
        target = os.path.join(OUT, *out.split("\\"))
        os.makedirs(os.path.dirname(target), exist_ok=True)
        if os.path.exists(target):
            os.remove(target)
        with open(os.path.join(folder, name), "w") as f:
            f.write("\n".join(given(rows)) + "\n")
        result = vc7.run("LIB.EXE", [f"@lib\\{name}"], OUT)
        if result.returncode or not os.path.exists(target):
            sys.exit(f"LIB didn't make {out} from link/lib/{name}: {result.stdout[-2000:]}{result.stderr[-500:]}")
    crt_library()
    return given(lines)


def link_response(compiled_folder=None, name="", edit=None, compiled=None):
    """--matching's link (and build.py's): LINK given the checked-in response file, link/gta_sa.rsp (RESPONSE,
    #4816), which has the original's command line as far as the tree has it: the flags, the objects in the original's
    order, the libraries in LIBRARY_ORDER's (rwcore.lib twice), each path from build/link7/, where LINK runs. Nothing of
    config/'s placement, no ld script or map: response_objects makes what the file names that tools still make.
    A link with a name (securom.py's trial, check-relocation.py's moved link) writes gta_sa_<name>.exe, its map and
    its PDB (named_flags) and its own response file and log, so the matching link's stay; edit, if given, gets the
    response file's lines and gives those LINK takes (check-relocation.py puts its padding objects in). Returns the
    exe's path."""
    if not os.path.exists(MSOBJ):
        sys.exit(f"{os.path.relpath(MSOBJ, ROOT)} is missing, which LINK's /DEBUG needs: run tools/extract-deps.sh again, "
                 "or unzip a deps zip that has it")
    os.makedirs(OUT, exist_ok=True)
    lines = response_objects(compiled_folder, compiled)
    suffix = f"_{name}" if name else ""
    if name:
        renamed = named_flags(name)
        lines = [renamed.get(line, line) for line in lines]
    if edit:
        lines = edit(lines)
    rsp = f"link{suffix}.rsp"
    with open(os.path.join(OUT, rsp), "w") as f:
        f.write("\n".join(lines) + "\n")
    result = vc7.run("LINK.EXE", [f"@{rsp}"], OUT)
    log = result.stdout + result.stderr
    with open(os.path.join(OUT, f"link{suffix}.log"), "w") as f:
        f.write(log)
    print(build.tail(log, 3000), end="")
    output = os.path.join(OUT, f"gta_sa{suffix}.exe")
    if result.returncode or unresolved(log):
        sys.exit("LINK failed")
    print(f"linked {os.path.relpath(output, ROOT)} from {os.path.relpath(RESPONSE, ROOT)}")
    return output


def is_library(line):
    return line.strip('"').lower().endswith(".lib")


def new_sources():
    """--nonmatching: the C and C++ files of src/ the canonical projects' Matching hasn't got (build.unit_sources),
    which the reference link hasn't either: a file someone added (a mod's). gen-ide.py --check holds every file of src/
    to the projects, so this is empty in the tree itself."""
    known = set(build.unit_sources())
    found = []
    for folder, _, names in os.walk(os.path.join(ROOT, "src")):
        for name in names:
            source = os.path.relpath(os.path.join(folder, name), ROOT).replace(os.sep, "/")
            if name.endswith((".c", ".cpp")) and source not in known:
                found.append(source)
    return sorted(found)


def nonmatching_objects(new=()):
    """cl's objects as build.py --nonmatching compiles them: every unit of src/ the projects' Matching has, with
    NONMATCHING defined in the files of a dual or equivalent function (tools/securom/securom.csv's sources, cl's code
    as compiled, as config/matched/ had them until #4886), by the stem the reference link's objects are named by, and
    new's files (new_sources), with NONMATCHING."""
    import securom

    rewritten = {row["source"] for row in securom.read_table().values()}
    sources = sorted(source for source in set(build.unit_sources()) | set(new) if not source.endswith(".asm"))
    jobs = [(source, source in new or source in rewritten) for source in sources]
    paths = build.compile_sources(jobs)
    failed = [source for source, path in paths.items() if not path]
    if failed:
        sys.exit(f"didn't compile: {', '.join(source for source, _ in failed)}")
    # kept, as compile_sources' folder is this process's and goes when it ends
    folder = os.path.join(OUT, "nonmatching")
    os.makedirs(folder, exist_ok=True)
    found = {}
    for (source, _), path in paths.items():
        found[source.replace("/", "_").rsplit(".", 1)[0]] = os.path.join(folder, os.path.basename(path))
        shutil.copyfile(path, found[source.replace("/", "_").rsplit(".", 1)[0]])
    return found


def compiled_objects(sources, folder):
    """Each source's object in folder (or below it), a link's other than build.py's (securom.py's trial compiles into a
    folder of its own, build.compile_placed): by its stem, else by its file's own name."""
    on_disk = {}
    for here, _, names in os.walk(folder):
        for name in sorted(names):
            if name.lower().endswith(".obj"):
                on_disk.setdefault(name[:-4].lower(), os.path.join(here, name))
    found, missing = {}, []
    for source in sources:
        stem = source.replace("/", "_").rsplit(".", 1)[0]
        path = on_disk.get(stem.lower()) or on_disk.get(os.path.basename(source).rsplit(".", 1)[0].lower())
        if path:
            found[stem] = path
        else:
            missing.append(source)
    if missing:
        sys.exit(f"no object in {os.path.relpath(folder, ROOT)} for {len(missing)} files ({', '.join(missing[:5])}"
                 f"{', ...' if len(missing) > 5 else ''}): was it compiled? (every file of src/ is a unit of ide/vs2025's projects: tools/gen-ide.py --check)")
    return found


def response_layout():
    """What link/gta_sa.rsp gives LINK, for a link by another linker in its order (modernlink.py's, #4869): the
    objects as (kind, ...) in the response file's order, each of RenderWare's archives' members where the archive
    first comes, in link/lib/'s order (archives.read): ("src", stem) for cl's object of a file of src/, ("asm", stem) for a
    .asm file of src/, ("file", path) for one of build/obj/ (asm/'s), ("res", path) for the resources, ("member",
    library, member) for a library's member compiled from thirdparty/ (libjpeg's on the command line, libpng's and
    zlib's in RenderWare's archives); and the libraries of deps/ as paths, in its order (an archive given whole into one
    of RenderWare's, d3dx9.lib, where that one comes), DELAYIMP's too."""
    archive_rows = archives_.read()
    objects, libs, seen = [], [], set()

    def local(line):
        return os.path.normpath(os.path.join(OUT, *line.strip('"').split("\\")))

    for line in read_response(RESPONSE):
        if line.startswith("/"):
            continue
        path = line.strip('"')
        parts = path.split("\\")
        if parts[0] == "archives":
            archive = parts[-1][:-4]
            if archive in seen:
                continue
            seen.add(archive)
            for member, source in archive_rows[archive]:
                if not member:
                    libs.append(archives_.whole_path(source))
                elif source.startswith("src/"):
                    objects.append(("asm" if source.endswith(".asm") else "src", archives_.stem(source)))
                else:
                    objects.append(("member", source, member))
        elif is_library(path):
            libs.append(local(path))
        elif parts[:2] == ["..", "src"]:
            objects.append(("src", parts[2][:-4]))
        elif parts[:2] == ["..", "rsrc"]:
            objects.append(("res", local(path)))
        elif parts[0] == "weak":
            continue
        elif len(parts) == 2 and parts[0] in libraries.libraries():
            objects.append(("member", parts[0], parts[1]))
        else:
            objects.append(("file", local(path)))
    return objects, list(dict.fromkeys(libs))


def link_nonmatching():
    """--nonmatching: the non-matching build linked by LINK from the checked-in response file, as the matching link is
    (link_response), with cl's objects of the non-matching build (nonmatching_objects: NONMATCHING defined in every file
    with something not matching) in place of the matching build's, on the command line and in
    RenderWare's archives alike, and the files of src/ nothing is placed from (new_sources, a mod's) after every
    object. It writes build/link7/gta_sa_nonmatching.exe, its map and PDB (named_flags). The objects' order is the
    response file's, the matching build's, so nothing of the matching build's layout is read (#4869)."""
    new = new_sources()
    compiled = nonmatching_objects(new)
    extra = []
    for source in new:
        print(f"{source}: not in the matching build, linked after every object of its")
        extra.append(f'"{vc7.winpath(compiled[archives_.stem(source)])}"')

    def after_objects(lines):
        at = next((i for i, line in enumerate(lines) if is_library(line)), len(lines))
        return lines[:at] + extra + lines[at:]

    return link_response(name="nonmatching", edit=after_objects, compiled=compiled)


def check_matching(normal=True):
    """--matching: postlink.py's passes over LINK's link of the real objects, as build.py's main runs them: the compact
    exe, held to its sha256, and unless normal is False the normal exe, LINK's link as it is (#4822). Whether the
    compact exe passes."""
    import postlink
    import securom

    rewritten = securom.linked(securom.read_table())
    compact = build.read_original()
    matches = True
    try:
        # build.py's objects: where link_layout finds the functions the SecuROM pass rewrites, as build.py does
        failed = postlink.run(OUTPUT, OUTPUT[:-4] + ".map", MATCHING_ORIGINAL, rewritten, compact,
                              folders=[build.SRC_OBJ])
    except SystemExit as e:
        print(f"postlink.py refused LINK's link for {os.path.relpath(MATCHING_ORIGINAL, ROOT)}: {e.code}")
        return False
    for address, why in sorted(failed.items()):
        print(f"the SecuROM pass can't rewrite {address:x} in {os.path.relpath(MATCHING_ORIGINAL, ROOT)}: {why}")
    if build.compare(MATCHING_ORIGINAL, build.TARGET, build.read_original) and not failed:
        print(f"{os.path.relpath(MATCHING_ORIGINAL, ROOT)} matches {os.path.relpath(build.TARGET, ROOT)}")
    else:
        matches = False
    if not normal:
        return matches
    shutil.copyfile(OUTPUT, MATCHING_NORMAL)
    print(f"{os.path.relpath(MATCHING_NORMAL, ROOT)} is LINK's own link, with none of postlink.py's passes")
    return matches

def main():
    if "--check-response" in sys.argv or "--write-response" in sys.argv:
        sys.exit("--check-response and --write-response went with config/matched/ and config/data/ (#4886): "
                 "link/gta_sa.rsp is the order's source of truth, and the build's sha256 proves it")
    if not any(flag in sys.argv for flag in ("--matching", "--nonmatching")):
        sys.exit("link7.py takes --matching or --nonmatching: the measurement "
                 "(--emulate-order, --emulate-copies, --order-file, --objects, --compare) read build.py's layout "
                 "map, which went with its linker script in #4869\n" + __doc__.split("\n\n")[1])
    if not os.path.isdir(build.OBJ):
        # the checked-in response file names the objects of asm/ build.py assembles, which a build that didn't match
        # has too (#4713)
        sys.exit("run tools/build.py first: this links the objects of asm/ it assembles")
    elif "--matching" in sys.argv and os.path.exists(build.DOESNT_MATCH):
        sys.exit("run tools/build.py first: this links its objects, and it has to match")
    if "--check" in sys.argv:
        sys.exit("--check went with GNU ld's link (#4478)")
    # --fixes: GTA_FIXES in the non-matching build's compiles (build.py's FIXES)
    build.fixes_requested(sys.argv)
    if "--compiled" in sys.argv or "--only-link" in sys.argv or "--only-passes" in sys.argv:
        sys.exit("--compiled, --only-link and --only-passes went with VS.NET 2002's old link step: ide/vs2002/ runs LIB "
                 "and LINK on link/'s response files itself (#4821)")
    if "--nonmatching" in sys.argv:
        link_nonmatching()
        # its symbols file, from its own map (#4750)
        import linksymbols

        if not linksymbols.run(NONMATCHING_OUTPUT):
            sys.exit(1)
        return
    if "--matching" in sys.argv:
        link_response()
        if not check_matching(normal="--compact" not in sys.argv):
            print("doesn't match")
            sys.exit(1)
        # their symbols files: the matching build's, from LINK's map of it and what it places (#4750, #4869)
        import linksymbols

        exes = [MATCHING_ORIGINAL] + ([] if "--compact" in sys.argv else [MATCHING_NORMAL])
        if not all([linksymbols.run(exe, linksymbols.MATCHING_MAP) for exe in exes]):
            sys.exit("the exes match, but their symbols files weren't written")
        print("matches")
        return
    sys.exit(__doc__)

if __name__ == "__main__":
    main()
