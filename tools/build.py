#!/usr/bin/env python3
"""Builds the game and compares it against the original.

usage: build.py [--link-only] [--compact] [--nonmatching [--fixes]] [--no-pch]
       build.py --pdb       the compact exe again with a PDB of types, line numbers and locals (pdb_build), in build/pdb

Every function and datum is cl's code of src/ but HASP4's code and data (asm/text/00401000_MD5Init.asm,
asm/text_ha/00c9e000_unk_c9e000.asm), which ML assembles (asm_files). VS.NET 2002's LINK.EXE 7.0 links them, as the
original's was (#3736, #4477; below), from the checked-in response file link/gta_sa.rsp: the objects in the
original's order, which LINK lays out as they come, then the libraries (RenderWare's archives, the library files of
deps/, libjpeg's objects compiled from thirdparty/). LINK writes the import thunks and tables itself. The resources are
src/Game/win/gta_sa.rc compiled by rc.exe into the .res LINK links (compile_resources). A .asm file of src/ is
hand-written asm, for the few functions that were assembly in the original (RenderWare's x86 maths): link7.py
assembles it with ML into its archive. Until #4478 GNU ld linked, by a linker script that put each function at the
original's address and gave it any name, and until #4869 the script was still written for its layout's map
(config/aliases/ and config/labels/, gone since #4873, readied objects, thunks.py's and imports.py's objects; thunks.py
and config/link.txt went in #4886).

Dual functions (try-func.py --dual) are cl 13's code but where SecuROM re-encoded the original's, so no compiler gives
the compact exe's bytes for them, and equivalent ones are the same where VC10 isn't compared. The build links all of
them tools/securom/securom.csv says the SecuROM pass handles from src/, placed as matching ones are, and makes two exes of
that one link (#3736, the user's decision of 2026-11-30):
- **the compact exe**, build/gta_sa.exe, the default and what the project delivers: held to link/gta_sa.sha256, the
  game's compact exe byte for byte. The SecuROM pass rewrites those functions' slots with SecuROM's re-encoding of
  cl's code (tools/securom/securom.c, securom.py's pass in C), which is the compact exe's bytes: cl's code
  disassembled (by capstone's C library, thirdparty/capstone-5.0.9) and assembled again by ML,
  all of it in one run, as SecuROM's was by an ML of the time. What ML doesn't give, SecuROM's inline sequences and
  its bytes after a moved function's code, the pass takes from asm/securom/, data at the offsets the table has
  (securom_bytes.py). build/gta_sa_original.exe is the same file, kept by that name for the tools that read the
  original's bytes from it (try-func.py, report.py, check-relocation.py).
- **the normal exe**, build/gta_sa_normal.exe: no SecuROM pass at all. It's LINK's own output, with none of
  postlink.py's passes, and nothing checks it (the user's ruling of 2026-12-02, #4822: the Normal exe "just builds
  and links everything and doesn't care about matching"). Each of those functions is cl's code as LINK placed it, so
  it's the compact exe's layout.
No game exe is read to build: deps/compact/gta_sa_compact.exe only says where a build differs, when it's there, down
to the slot for what the pass writes.
When the compact exe matches, each gets its symbols file from the link's map and what it placed, build/gta_sa.symbols.txt and
build/gta_sa_normal.symbols.txt (linksymbols.py, #4750).
--compact makes only the compact exe. What's done to the compact exe after the link is tools/postlink.py's run(): the
cl-built patcher tools/postlink/postlink.c (the dump's IAT, the delay-load names' padding, the debug records, the game's
headers, the file's end, from tools/postlink/; #4822), then the cl-built SecuROM pass, tools/securom/securom.c: the
compact exe's post-build steps run no Python (the user's option 2 of 2026-12-03).

The link is LINK 7.0's (--link7 is still accepted and is the same): tools/link7.py links the objects from the
checked-in response file, link/gta_sa.rsp (link7.link_response, #4816), after compile_placed compiles every unit
of src/ the canonical projects' Matching has. postlink.py's passes run on LINK's exe and map for the compact exe. LINK's own link
is the original's layout, with no order taken from anything but the sources (#3750, #4475). The tools read LINK's own
map of it, build/link7/gta_sa.map (linkmap.py: try-func.py's labels, the symbols files, bss-order.py, modernlink.py's
names, #4869). When the compact exe doesn't match, compare says where the bytes differ, by the function of
tools/report/functions.csv each is in (config/matched/'s functions and config/data/'s data LINK's map had elsewhere were
named too until #4886). With --nonmatching, it's link7.py --nonmatching's link of the
non-matching build by LINK, in build/link7/gta_sa_nonmatching.exe, from the checked-in response file as the matching
link is, with the matching build's objects of asm/, so a matching build has to have been made first.

--nonmatching links everything in src/, matching or not, with NONMATCHING defined, wherever it ends up, so what moves
things around has to work: the import tables are LINK's, the header is the linker's own, and there's nothing
to compare against. --fixes (only with --nonmatching) also defines GTA_FIXES: the fixes of PC's own bugs, which no
matching build has (docs/decompiling.md, "Fixes (GTA_FIXES)").

What's compiled, and how, is the canonical projects' (#4817, the user's decision of 2026-12-03: projects as the
source): ide/vs2025/*.vcxproj, which Visual Studio 2022 and 2026 open, read here by tools/project.py. Their Matching
configuration has every unit (compile_placed compiles those of src/), each project's compiler (MatchingToolchain: cl 13
for the game, VC6 for RenderWare), the flags and include folders (AdditionalOptions, PreprocessorDefinitions,
AdditionalIncludeDirectories), and the precompiled header each unit makes or uses (PrecompiledHeader,
PrecompiledHeaderFile, ForcedIncludeFiles), with each setting's evidence next to it (compiler, pch_flags). A new file
is added to the project, in Visual Studio or by hand, and gets the project's definitions.

The game's cl 13 files are compiled with a precompiled header (pch_flags), as the original was built with one (#2746):
that's what gives a file's .bss the original's order. Its text is src/Game/precompiled.h's, the headers the original's
.bss says were in it, which come ahead of each file's own includes in its symbol numbers too. It's made by compiling
src/Game/win/event.cpp /Yc (PCH_CREATOR), the project's "Create Precompiled Header" file as the original's .bss says,
and that compile is event.obj. The no-PCH exception's units (#3750) have PrecompiledHeader NotUsing, and the units that
use one of the other headers (src/Game/precompiled_*.h, #3751, #4475, each listed with its evidence: the user's
standing approval (2) of 2026-11-29) name it as their PrecompiledHeaderFile; those headers, and C's, are made by the
projects' units of ide/pch/ (make_c_pch).
--no-pch (or GTASA_PCH=0 for any tool that compiles through build.py) compiles them without it, for comparison only: that build doesn't match. GTASA_PCH_FILE=<header> makes the precompiled
header that file's text instead, for experiments only (2026-11-20, pchbss): its `#include "..."` lines are found from
src/, and what they reach of src/ is in the cache keys (pch_digest).
"""
import atexit
import bisect
import collections
import contextlib
import csv
import hashlib
import os
import re
import shutil
import struct
import sys
import tempfile
import threading
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import coff
import project
import vc7

ROOT = vc7.ROOT
ORIGINAL = os.path.join(ROOT, "deps", "compact", "gta_sa_compact.exe")
BUILD = os.path.join(ROOT, "build")
OBJ = os.path.join(BUILD, "obj")
# the compact exe, the default output
OUTPUT = os.path.join(BUILD, "gta_sa.exe")
# the same file, which try-func.py and the other tools take the original's bytes and labels from
REFERENCE = os.path.join(BUILD, "gta_sa_original.exe")
# the normal exe: LINK's own link, with no SecuROM pass nor any other of postlink.py's
NORMAL_OUTPUT = os.path.join(BUILD, "gta_sa_normal.exe")
TARGET = os.path.join(ROOT, "link", "gta_sa.sha256")
MATCHING = "matching"
DUAL = "dual"
EQUIVALENT = "equivalent"
HEADER = os.path.join(ROOT, "tools", "postlink", "pe-header.bin")
SRC_OBJ = os.path.join(BUILD, "src")
DRAFT_OBJ = os.path.join(BUILD, "src-nonmatching")
# /Od compiles, only for the keys of initialisers whose /O2 code has none (keyed_object)
UNOPTIMISED_OBJ = os.path.join(BUILD, "src-od")
# build.py's own link is the only thing that compiles into the three above. Every other run, try-func.py's, il-dump.py's,
# securom.py's, compiles into a folder of its process's own under this, removed when it ends: runs of one source at
# once in a worktree would otherwise read each other's objects, and cache them under their own keys
# (docs/symptoms/2026-11-15-0251-*)
TEMP = os.path.join(BUILD, "tmp")
# a folder of TEMP that old, left by a run that was killed, is removed by the next one
TEMP_AGE = 24 * 3600
SHARED = False
_private = {}
_private_lock = threading.Lock()
# one file per source file, so that work on different ones can't conflict
# objects by what they were assembled from, shared between builds. Pipelines have one, as almost no file changes per run
OBJECT_CACHE = os.environ.get("GTASA_OBJ_CACHE") or ("/tmp/gtasa-obj-cache" if "GITHUB_ACTIONS" in os.environ else None)
CONSTANTS = ("__real@", "??_C@")
LINK_FAILED = os.path.join(BUILD, "link-failed")
# a tool's output is printed from its end, the last 2,000 characters or so, unless GTASA_FULL_OUTPUT is set, for every
# one of cl's errors, the first included
FULL_OUTPUT = bool(os.environ.get("GTASA_FULL_OUTPUT"))


def tail(text, size):
    """The end of a tool's output to print: all of it with GTASA_FULL_OUTPUT."""
    return text if FULL_OUTPUT else text[-size:]


DOESNT_MATCH = os.path.join(BUILD, "doesnt-match")
COMPILE_CACHE = os.path.join(OBJECT_CACHE or BUILD, "compiled")
# what in extra flags names a file or folder that decides the object: a forced include, and an include folder
FORCED_INCLUDE = ("/FI", "-FI")
INCLUDE_FOLDER = ("/I", "-I")
# a listing's frame line: _name$ or _name$<n> for a local, $T<n> for a front end temporary and tv<n> for one of C2's
FRAME_SLOT = re.compile(r"^(\S+\$\S*|\$T\d+|tv\d+)\s+= (-?\d+)")
INCLUDE_LINE = re.compile(rb'^\s*#\s*include\s*["<]([^">]+)[">]', re.M)
# what's compiled and how is the canonical projects' (tools/project.py, #4817: the user's decision of 2026-12-03,
# "projects as the source"): ide/vs2025/*.vcxproj's Matching configuration has every unit, its project's compiler
# (MatchingToolchain), the flags (AdditionalOptions, PreprocessorDefinitions, AdditionalIncludeDirectories) and the
# precompiled header each unit makes or uses (PrecompiledHeader, PrecompiledHeaderFile, ForcedIncludeFiles), each
# setting's evidence next to it. A file no project has (a scratch copy, a file not added yet) gets the definitions of
# the project whose units share the longest folder with it (unit_settings)
TOOLCHAINS = {"vc7": vc7.VC7, "vc6": vc7.VC6}
# the folder name tools tell RenderWare's files by (try-func.py, modern.py), not a build setting
RENDERWARE = "RenderWare"
# what every cl run is given before a unit's own switches
BASE_FLAGS = ["/nologo", "/c"]
PCH_USE, PCH_CREATE, PCH_NONE = "Use", "Create", "NotUsing"
# build.py --pdb (pdb_build): a build of its own with every compile's debug information, never the default nor a gate.
# Its compiles get DEBUG_INFO on top of their units' flags (settings_of), and go into PDB_FOLDER with their own cache
# and precompiled headers, so that nothing of the matching build's objects or caches changes (pdb_requested)
PDB_BUILD = False
PDB_FOLDER = os.path.join(BUILD, "pdb")
# CodeView in each object (cl 13's and VC6's alike), which LINK's /DEBUG puts into the PDB: no compile PDB (/Zi's
# vc70.pdb) to share between the parallel compiles
DEBUG_INFO = ["/Z7"]
# the objects of the /Yc compiles of ide/pch/ that made the precompiled headers --pdb's units used, which LINK is given
# too (make_c_pch)
PCH_OBJECTS = set()
UnitSettings = collections.namedtuple("UnitSettings", "path project toolchain flags includes pch header forced")


def project_path(path):
    """A path a project names (relative to the root or absolute, \\ or /) as an absolute one of this side."""
    return os.path.normpath(os.path.join(ROOT, path.replace("\\", os.sep)))


def settings_of(unit_project, settings, path):
    """UnitSettings from a project and the metadata a unit has (or its project's definitions)."""
    options = settings.get("AdditionalOptions", "").split()
    defines = [f"/D{d}" for d in project.split_list(settings.get("PreprocessorDefinitions", ""))]
    includes = [project_path(p) for p in project.split_list(settings.get("AdditionalIncludeDirectories", ""))]
    pch = settings.get("PrecompiledHeader", PCH_NONE) or PCH_NONE
    header = settings.get("PrecompiledHeaderFile", "")
    forced = settings.get("ForcedIncludeFiles", "")
    if len(project.split_list(forced)) > 1:
        sys.exit(f"{unit_project.relative()}: {path} forces in more than one file, which build.py doesn't do")
    return UnitSettings(path, unit_project.name, TOOLCHAINS[unit_project.toolchain()],
                        BASE_FLAGS + options + defines + (DEBUG_INFO if PDB_BUILD else []), includes, pch, header, forced)


_units = {}


def matching_units():
    """{path from the root, lowercase: UnitSettings} of every unit of the projects' Matching configuration."""
    if not _units:
        for unit in project.units():
            if unit.kind == "ClCompile":
                _units[unit.path.lower()] = settings_of(project.projects()[unit.project], unit.settings, unit.path)
            else:
                # ML's (MASM) and RC's units: their toolchain is the tool's own
                _units[unit.path.lower()] = UnitSettings(unit.path, unit.project, None, [], [], PCH_NONE, "", "")
    return _units


def unit_sources(prefix="src/"):
    """The projects' Matching units of src/ (cl's and ML's), paths from the root: what's compiled."""
    return sorted(s.path for s in matching_units().values()
                  if s.path.startswith(prefix) and not s.path.lower().endswith(".rc"))


def unit_settings(source):
    """A file's UnitSettings: its unit's, else the definitions of the project whose units share the longest folder
    with it (a file of src/RenderWare gets renderware's), the game's where none shares any."""
    relative = os.path.relpath(os.path.abspath(os.path.join(ROOT, source)), ROOT).replace(os.sep, "/")
    found = matching_units().get(relative.lower())
    if found and found.toolchain is not None:
        return found
    best, depth = "gtasa", 0
    for unit in matching_units().values():
        if unit.toolchain is None:
            continue
        common = os.path.commonprefix([unit.path.lower().split("/")[:-1], relative.lower().split("/")[:-1]])
        if len(common) > depth:
            best, depth = unit.project, len(common)
    return project_settings(best, relative)


def project_settings(name, path=""):
    """A project's Matching definitions as UnitSettings: what a unit of it with no metadata of its own is compiled with."""
    owner = project.projects()[name]
    return settings_of(owner, owner.definitions.get("ClCompile", {}), path)


def _creators():
    """The projects' units that make a precompiled header (PrecompiledHeader Create), by (forced header, language)."""
    found = {}
    for unit in matching_units().values():
        if unit.pch == PCH_CREATE:
            found[(unit.forced.replace("\\", "/"), pch_language(unit.path))] = unit
    return found


def creator_of(header, language):
    """The unit that makes the precompiled header of a forced include (Game/precompiled.h) for a language."""
    found = _creators().get((header, language))
    if found is None:
        sys.exit(f"no unit of ide/vs2025's projects makes {header}'s precompiled header for {language} (a "
                 "PrecompiledHeader Create item forcing it in)")
    return found


# the game's C++ precompiled header is made by compiling event.cpp /Yc with no name, through the #pragma hdrstop it
# starts with, right after the forced include, and that compile is event.obj: it's the project's "Create Precompiled
# Header" file, as a VS.NET 2002 project has one (maintainer, 2026-11-24, #3736). /Yc compiles the rest of the unit
# without the precompiled header, which is what gives its .bss the original's order (GAME_ACCELERATION_CONST first,
# c8cdb8 on: docs/decompiling.md#linking-with-link-70). The other precompiled headers, and C's, are made by the
# projects' other Create units (ide/pch/), whose objects nothing links. A compile that makes one writes it into a
# folder of its own (PCH_MADE), and it's then moved into build/pch
PCH_CREATOR = next((project_path(u.path) for u in matching_units().values()
                    if u.pch == PCH_CREATE and u.path.startswith("src/")), None)
if PCH_CREATOR is None:
    sys.exit("no unit of src/ makes the game's precompiled header (PrecompiledHeader Create) in ide/vs2025/gtasa.vcxproj")
# the header it forces in and precompiles: the game's precompiled header, which a unit uses unless it names another
MAIN_PCH = unit_settings(PCH_CREATOR).forced.replace("\\", "/")
INCLUDES = unit_settings(PCH_CREATOR).includes
PCH_MADE = "created.pch"
# the game's files are compiled with the precompiled header (pch_flags) unless GTASA_PCH is 0, as build.py --no-pch
# sets it for the tools it runs too
PCH_VARIABLE = "GTASA_PCH"
PCH_FOLDER = os.path.join(BUILD, "pch")
with open(os.path.join(ROOT, "src", *MAIN_PCH.split("/"))) as f:
    PCH_HEADER = f.read()
# GTASA_PCH_FILE, for experiments only: a header to precompile instead (docs/decompiling.md#a-real-precompiled-header)
if os.environ.get("GTASA_PCH_FILE"):
    with open(os.environ["GTASA_PCH_FILE"]) as f:
        PCH_HEADER = f.read()
# what an experiment's precompiled header, which no project has a unit for, is made from (bss-order.py's too): /Yc with
# no name, through #pragma hdrstop. Through the name, cl compiles the class templates' members the header's inlines use
# (CPool<CEntryExit>::GetSlot, for entryexits.h's GetEntryExit) into the .pch, and a unit's later callers stop waiting
# for them; through the pragma each unit compiles them at its end with its own instances, as the original's objects show
# (docs/symptoms/2026-11-23-0700-*)
PCH_UNIT = '#include "{name}"\n#pragma hdrstop\n'
# what every compile that makes a precompiled header holds, in every process of the worktree (pch_lock)
PCH_LOCK = "pch.lock"
_pch_making = threading.Lock()
HDRSTOP_LINE = re.compile(r"^[ \t]*#[ \t]*pragma[ \t]+hdrstop\b.*$\n?", re.M)
_pch = {}
# taken again by compile_source as it makes the header for pch_flags
_pch_lock = threading.RLock()
# hand-written asm in src/, for the few functions that were assembly in the original, assembled as asm/ is
ASM = ".asm"
# what deps/ has to hold, one file of each piece the build can't do without, and what that piece is: README.md's
# "Getting started" says where each comes from. main() checks them before it starts
DEPS = [("deps/vc7/BIN/CL.EXE", "VS.NET 2002's cl 13"), ("deps/vc7/BIN/ML.EXE", "VS.NET 2002's ML 7"),
        ("deps/vc7/BIN/LINK.EXE", "VS.NET 2002's LINK 7.0"),
        ("deps/vc7/PLATFORMSDK/Include/Windows.h", "VS.NET 2002's Platform SDK"),
        ("deps/vc6/BIN/CL.EXE", "VC6 SP5's cl, RenderWare's"),
        ("deps/vc6/BIN/C2.DLL", "the VC6 Processor Pack's C2.DLL"),
        ("deps/dx90bsdk/sdk/Include/d3d9.h", "the DirectX 9.0b SDK"),
        ("deps/rw36/RW36/Graphics/rwsdk/include/d3d9", "the RenderWare 3.6 SDK"),
        ("deps/qt6sdk/QT6 SDK (Win)/Interfaces & Libraries/QTDevWin/Libraries/qtmlClient.lib",
         "the QuickTime 6 SDK for Windows"),
        ("deps/wmfsdk9/sdk/include/wmsdk.h", "the Windows Media Format 9 Series SDK"),
        ("deps/oggvorbis-win32sdk-1.0.1/lib/vorbisfile.lib", "the Ogg Vorbis SDK"),
        ("deps/eax40/include/eax.h", "the EAX 4.0 SDK's eax.h"),
        ("deps/eax-unified/lib/eax.lib", "Creative's EAX Unified eax.lib")]


def missing_prerequisites():
    """What a build needs and hasn't got, one line each (README.md, "Getting started"): deps/'s pieces, wine where
    this isn't Windows, and capstone. Checked first, so that nothing is left to fail on after minutes of compiling."""
    problems = [f"{path} is missing ({what})" for path, what in DEPS
                if not os.path.exists(os.path.join(ROOT, *path.split("/")))]
    if not vc7.WINDOWS and not shutil.which("wine"):
        problems.append("wine isn't on the PATH: the compilers in deps/ are Windows programs")
    try:
        import capstone  # noqa: F401
    except ImportError:
        problems.append(f"capstone isn't installed for {sys.executable}: python -m pip install capstone")
    return problems


LAUNCH_ATTEMPTS = 3
LAUNCH_FAILURE = "ShellExecuteEx failed"
# the resources: a script rc.exe compiles into the .res LINK links, as Microsoft's linker has it do, with its icon
RESOURCE_SCRIPT = os.path.join(ROOT, "src", "Game", "win", "gta_sa.rc")
RESOURCE_ICON = os.path.join(ROOT, "src", "Game", "win", "gta_sa.ico")
RESOURCE_FOLDER = os.path.join(BUILD, "rsrc")
# modernlink.py's (#4686): the script with NONMATCHING defined, whose device selection dialog has the renderer
RESOURCE_NONMATCHING_FOLDER = os.path.join(BUILD, "rsrc-nonmatching")
ASSEMBLE_ATTEMPTS = 3


def object_path(path):
    return os.path.join(OBJ, os.path.basename(path)[:-4] + ".obj")


def running(pid):
    """Whether a process of that id is there, as far as this can tell."""
    try:
        os.kill(int(pid), 0)
    except (ValueError, ProcessLookupError):
        return False
    except OSError:
        return True
    return True


def private_folder(kind):
    """A folder of TEMP for this process alone, removed when it ends, with a subfolder per kind of compile."""
    with _private_lock:
        if "root" not in _private:
            os.makedirs(TEMP, exist_ok=True)
            for old in os.listdir(TEMP):
                if not vc7.WINDOWS and running(old.split("-")[0]):
                    continue
                old = os.path.join(TEMP, old)
                try:
                    if time.time() - os.path.getmtime(old) > TEMP_AGE:
                        shutil.rmtree(old, ignore_errors=True)
                except OSError:
                    pass
            _private["root"] = tempfile.mkdtemp(prefix=f"{os.getpid()}-", dir=TEMP)
            atexit.register(shutil.rmtree, _private["root"], True)
        path = os.path.join(_private["root"], kind)
        os.makedirs(path, exist_ok=True)
        return path


def store_in_cache(path, cached):
    """Copies an object into a cache under a name of its own first, then renames it, as other builds may be reading it
    and other threads writing it. On Windows a file another process has open can't be replaced: the one there is then
    kept, as it was made from the same key."""
    os.makedirs(os.path.dirname(cached), exist_ok=True)
    handle, partial = tempfile.mkstemp(prefix=os.path.basename(cached) + ".", suffix=".partial", dir=os.path.dirname(cached))
    try:
        with os.fdopen(handle, "wb") as f, open(path, "rb") as source:
            shutil.copyfileobj(source, f)
        try:
            os.replace(partial, cached)
        except PermissionError:
            if not os.path.exists(cached):
                raise
            os.remove(partial)
    except BaseException:
        if os.path.exists(partial):
            os.remove(partial)
        raise


def cached_object(path):
    with open(os.path.join(ROOT, "asm", path), "rb") as f:
        key = hashlib.sha256(os.path.basename(path).encode() + b"\0" + f.read()).hexdigest()
    return os.path.join(OBJECT_CACHE, key[:2], key + ".obj")


def store_objects(files):
    """Only after a build has matched, as a batch that died can leave a bad object that would then stay around."""
    for path in files:
        cached = cached_object(path)
        if not os.path.exists(cached):
            store_in_cache(object_path(path), cached)


def assemble(files):
    stale = []
    for path in files:
        source = os.path.join(ROOT, "asm", path)
        obj = object_path(path)
        if not os.path.exists(obj) or os.path.getmtime(obj) < os.path.getmtime(source):
            stale.append(path)
    if OBJECT_CACHE:
        os.makedirs(OBJ, exist_ok=True)
        cached = {path: cached_object(path) for path in stale}
        for path, source in cached.items():
            if os.path.exists(source):
                shutil.copyfile(source, object_path(path))
        print(f"{sum(os.path.exists(source) for source in cached.values())} objects came from the cache")
        stale = [path for path in stale if not os.path.exists(cached[path])]
    print(f"assembling {len(stale)} of {len(files)} files")
    # a fatal error stops the rest of ML's batch, so what's left gets further tries
    for attempt in range(ASSEMBLE_ATTEMPTS):
        if not stale:
            return
        errors = vc7.assemble([os.path.join(ROOT, "asm", path) for path in stale], OBJ)
        stale = [path for path in stale if not os.path.exists(object_path(path))]
    for name, line in errors:
        print(f"{name}({line}): error")
    if stale:
        sys.exit(f"nothing was assembled for {len(stale)} files, the first {stale[0]}")


def read_file(path):
    if not os.path.exists(path):
        return []
    with open(path) as f:
        return list(csv.DictReader(f))


def library_slot(address, slots, starts=None):
    """The start of the library slot an address is in (libraries.slots), or None. starts is sorted(slots), for a caller
    that asks of many addresses."""
    starts = sorted(slots) if starts is None else starts
    i = bisect.bisect_right(starts, address) - 1
    if i >= 0 and address < starts[i] + slots[starts[i]][3]:
        return starts[i]
    return None


def compile_resources(nonmatching=False):
    """The resources' .res, which LINK links: the script compiled by rc.exe, with the icon copied next to it first. Done
    again only when the script or the icon changed. nonmatching: modernlink.py's (NONMATCHING defined for rc.exe: the
    device selection dialog with the renderer's list, #4686), in a folder of its own, RESOURCE_NONMATCHING_FOLDER.
    build.py --nonmatching keeps PC's, as its osw.cpp is compiled as the matching build's (every function of it
    matches, so NONMATCHING isn't defined there). (cvtres.exe made an object of it for build.py's linker script until
    #4869.)"""
    folder = RESOURCE_NONMATCHING_FOLDER if nonmatching else RESOURCE_FOLDER
    resource = os.path.join(folder, "gta_sa.res")
    os.makedirs(folder, exist_ok=True)
    with open(RESOURCE_SCRIPT, "rb") as f:
        script = f.read()
    with open(RESOURCE_ICON, "rb") as f:
        icon = f.read()
    digest = hashlib.sha256(script + b"\0" + icon).hexdigest()
    stamp = resource + ".sha256"
    if os.path.exists(resource) and os.path.exists(stamp) and open(stamp).read() == digest:
        return resource
    for name, data in (("gta_sa.rc", script), ("gta_sa.ico", icon)):
        with open(os.path.join(folder, name), "wb") as f:
            f.write(data)
    for path in (stamp, resource):
        if os.path.exists(path):
            os.remove(path)
    defines = ["/d", "NONMATCHING"] if nonmatching else []
    result = vc7.run("RC.EXE", [*defines, "/fo", "gta_sa.res", "gta_sa.rc"], folder)
    if result.returncode or not os.path.exists(resource):
        sys.exit(f"rc.exe failed on {os.path.relpath(RESOURCE_SCRIPT, ROOT)}: {result.stdout[-1500:]}")
    with open(stamp, "w") as f:
        f.write(digest)
    return resource


def asm_files():
    """What's still linked from asm/, which link/gta_sa.rsp names as ..\\obj\\<file>.obj: every file of asm/ but
    SecuROM's bytes (asm/securom/, which postlink.py's pass writes), HASP4's code (asm/text/00401000_MD5Init.asm) and
    the data at c9e000 (asm/text_ha/), as paths from asm/. LINK places them by the response file's order, as it places
    cl's objects (#4869)."""
    found = []
    for folder in sorted(os.listdir(os.path.join(ROOT, "asm"))):
        path = os.path.join(ROOT, "asm", folder)
        if folder == "securom" or not os.path.isdir(path):
            continue
        found += [f"{folder}/{name}" for name in sorted(os.listdir(path)) if name.endswith(ASM)]
    return found


def file_ranges(data):
    """(start, end, file offset) of what each section of an executable has in the file."""
    pe = struct.unpack_from("<I", data, 0x3c)[0]
    count = struct.unpack_from("<H", data, pe + 6)[0]
    base = struct.unpack_from("<I", data, pe + 52)[0]
    table = pe + 24 + struct.unpack_from("<H", data, pe + 20)[0]
    ranges = []
    for i in range(count):
        size, address, raw_size, raw = struct.unpack_from("<IIII", data, table + i * 40 + 8)
        ranges.append((base + address, base + address + min(size or raw_size, raw_size), raw))
    return ranges


def file_offset(ranges, address):
    for start, end, raw in ranges:
        if start <= address < end:
            return raw + address - start
    sys.exit(f"{address:x} isn't in the file")


def wanted(target):
    with open(target) as f:
        return f.read().strip()


def read_original():
    """The compact exe, checked, or None where it isn't."""
    if not os.path.exists(ORIGINAL):
        return None
    with open(ORIGINAL, "rb") as f:
        data = f.read()
    if hashlib.sha256(data).hexdigest() != wanted(TARGET):
        sys.exit(f"{ORIGINAL} isn't the compact exe: its sha256 isn't {os.path.relpath(TARGET, ROOT)}'s")
    return data


def flag_value(flags, i, prefixes):
    """The value of flags[i] if it's one of the options prefixes names, written as /FIpath or as /FI path, with how many
    flags it took, or (None, 1)."""
    for prefix in prefixes:
        if flags[i].startswith(prefix):
            value = flags[i][len(prefix):]
            if value:
                return value, 1
            if i + 1 < len(flags):
                return flags[i + 1], 2
    return None, 1


def local_file(path):
    """A path cl was given, as this side reads it: a Z: path under wine is the Unix one."""
    if not vc7.WINDOWS and re.match(r"^[zZ]:[\\/]", path):
        return path[2:].replace("\\", "/")
    return path


def resolve_flags(extra):
    """Extra flags with each /FI file and /I folder that's there from where the tool was run given as cl's absolute path:
    cl runs in a folder of its own and would look for a relative one there, and under wine takes /FI/tmp/x.h for
    /FI with no argument."""
    flags = list(extra)
    i = 0
    while i < len(flags):
        for prefixes in (FORCED_INCLUDE, INCLUDE_FOLDER):
            value, taken = flag_value(flags, i, prefixes)
            if value is not None and local_file(value) == value and os.path.exists(value):
                flags[i:i + taken] = [flags[i][:len(prefixes[0])] + vc7.winpath(os.path.abspath(value))]
                taken = 1
            if value is not None:
                break
        i += taken
    return flags


def flag_inputs(extra):
    """The files extra flags force in (/FI) and the folders they add to the search (/I), as this side reads them."""
    forced, folders = [], []
    i = 0
    while i < len(extra):
        value, taken = flag_value(extra, i, INCLUDE_FOLDER)
        if value is not None:
            folders.append(os.path.abspath(local_file(value)))
        else:
            value, taken = flag_value(extra, i, FORCED_INCLUDE)
            if value is not None:
                forced.append(local_file(value))
        i += taken
    return forced, folders


def include_tree(source, extra=()):
    """What a compile reads of src/, in a fixed order: the file and the headers it reaches, as the SDKs' don't change, and
    with extra flags each file they force in and the headers it and the folders they add reach. A header is looked for
    as cl looks for one in quotes: next to the file that includes it, next to each file that included that one, in the
    flags' folders and in src/. One that isn't anywhere is left out, as the SDKs' are. Gives (path, contents) for each,
    and (name, None) for a forced file that isn't anywhere."""
    forced, folders = flag_inputs(extra)
    search = tuple(folders) + (INCLUDES[0],)
    seen = set()
    pending = [(os.path.abspath(source), ())]
    for name in reversed(forced):
        # as cl finds a /FI file: where it's given, else in the include folders
        found = [os.path.normpath(os.path.join(folder, name)) for folder in (os.getcwd(),) + search + tuple(INCLUDES[1:])]
        found = next((path for path in found if os.path.isfile(path)), None)
        if found is None:
            yield name, None
        else:
            pending.insert(0, (found, ()))
    while pending:
        path, chain = pending.pop()
        if path in seen:
            continue
        seen.add(path)
        with open(path, "rb") as f:
            text = f.read()
        yield path, text
        chain = (os.path.dirname(path),) + chain
        for name in INCLUDE_LINE.findall(text):
            name = name.decode("utf-8", "replace")
            for folder in chain + search:
                found = os.path.normpath(os.path.join(folder, name))
                if os.path.isfile(found):
                    pending.append((found, chain))
                    break


def inputs_digest(source, extra=()):
    """A digest of what a compile reads of src/ (include_tree). Without extra flags that name files, it's what it was
    before those were looked for, so the cache's keys stay (docs/symptoms/2026-11-15-0251-*)."""
    digest = hashlib.sha256()
    for path, text in include_tree(source, extra):
        if text is None:
            digest.update(b"missing\0" + path.encode() + b"\0")
        else:
            digest.update(os.path.relpath(path, ROOT).encode() + b"\0" + hashlib.sha256(text).digest())
    return digest.digest()


# GTA_FIXES: the fixes of PC's own bugs (the user's ruling, 2026-12-01), defined in a non-matching build only, on request:
# build.py --nonmatching --fixes or link7.py --nonmatching --fixes set it (fixes_requested). Never in a matching build,
# so never for a draft compiled into one
FIXES = False


# a function's static's scope in its decorated name: ?name@?<scope>??function..., the scope a digit or letters ending
# in @ (?1??, ?CO@??)
STATIC_SCOPE = re.compile(r"@\?(?:[0-9]|[A-P]+@)(?=\?\?)")


def compile_defines(nonmatching):
    """What a compile of src/ defines: NONMATCHING for a NONMATCHING compile (a draft's file), and GTA_FIXES in every
    compile when --fixes asked for it, a file whose functions all match too, as its fixes are part of the build (#4851:
    they were left out of such files when only NONMATCHING compiles had it). Those files stay without NONMATCHING, as in
    the build without --fixes: its own code there (osw.cpp's selection dialog, its static helpers) isn't in a link
    that places only the matching functions."""
    return (["/DNONMATCHING"] if nonmatching else []) + (["/DGTA_FIXES"] if FIXES else [])


def fixes_requested(argv):
    """Sets FIXES for --fixes, which needs --nonmatching (exits without it), in this module and in the one tools import
    as build (they're two when build.py is the script)."""
    global FIXES
    if "--fixes" not in argv:
        return False
    if "--nonmatching" not in argv:
        sys.exit("--fixes is for the non-matching build only: GTA_FIXES is never defined in a matching one")
    import build as imported

    FIXES = imported.FIXES = True
    return True


def compile_key(source, nonmatching=False, extra=()):
    """What compile_source compiles a file with, extra flags made absolute (resolve_flags): (toolchain, flags, stem, the
    compile cache's file for it). The cache's name for an object covers the toolchain, the flags, the object's stem and
    everything of src/ the compile reads (inputs_digest), the files extra flags name included."""
    stem = os.path.relpath(os.path.abspath(source), ROOT).replace(os.sep, "_").replace("/", "_").rsplit(".", 1)[0]
    extra = resolve_flags(extra)
    toolchain, flags = compiler(source)
    flags = flags + compile_defines(nonmatching) + extra
    pch = pch_flags(toolchain, flags, source)
    # the precompiled header by what it is, not where it is, so that a shared cache serves every checkout
    digest = empty_pch_digest(source) if second_pch_header(source) else pch_digest(pch_language(source))
    keyed = flags + ([f"{'/Yc' if '/Yc' in pch else '/Yu'}:{digest[:16]}"] if pch else [])
    if PDB_BUILD and pch and "/Yc" not in pch:
        # --pdb's objects name the precompiled header's types by the signature its /Yc compile gave it, which is new
        # each time: an object is kept for the header it was compiled with, not just for its text
        keyed.append(pch_signature(local_file(next(f[3:] for f in pch if f.startswith("/Fp")))))
    key = b"\0".join([os.path.basename(toolchain).encode(), " ".join(keyed).encode(), stem.encode(), inputs_digest(source, extra)])
    return toolchain, flags + pch, stem, cached_path(hashlib.sha256(key).hexdigest())


_pch_signatures = {}


def pch_signature(path):
    """--pdb: a precompiled header file's digest, by its path, size and time (compile_key)."""
    stat = os.stat(path)
    key = (path, stat.st_size, stat.st_mtime_ns)
    if key not in _pch_signatures:
        with open(path, "rb") as f:
            _pch_signatures[key] = hashlib.sha256(f.read()).hexdigest()[:16]
    return _pch_signatures[key]


def cached_path(key):
    return os.path.join(COMPILE_CACHE, key[:2], key + ".obj")


def compiler(source):
    """The toolchain a file is built with and its flags: its project's MatchingToolchain and its unit's
    AdditionalOptions and PreprocessorDefinitions (unit_settings)."""
    settings = unit_settings(source)
    return settings.toolchain, list(settings.flags)


def pch_enabled():
    """Whether the game's cl 13 files are compiled with the precompiled header (pch_flags): unless GTASA_PCH is 0."""
    return os.environ.get(PCH_VARIABLE, "1") != "0"


_pch_digest = {}


def pch_language(source):
    return ".c" if source.endswith(".c") else ".cpp"


def uses_pch(source):
    """Whether a game cl 13 file is compiled with a precompiled header: its unit's PrecompiledHeader isn't NotUsing
    (the no-PCH exception's units are; source: a path, or one relative to the root)."""
    return unit_settings(source).pch != PCH_NONE


def pch_forced(source):
    """The header a unit forces in and uses the precompiled header of (Game/precompiled.h), or "" for none."""
    return unit_settings(source).forced.replace("\\", "/")


def second_pch_header(source):
    """The header of src/ a game cl 13 file is compiled with /Yu of in place of the game's precompiled header
    (MAIN_PCH): its unit's PrecompiledHeaderFile where it names another one (Game/precompiled_maths.h...), else None
    (source: a path, or one relative to the root)."""
    settings = unit_settings(source)
    header = (settings.header if settings.pch == PCH_USE else settings.forced).replace("\\", "/")
    if settings.pch == PCH_NONE or not header or header == MAIN_PCH:
        return None
    return os.path.join(ROOT, "src", *header.split("/"))


def pch_text(source):
    """The text of the precompiled header a game cl 13 file is compiled with (pch_flags): second_pch_header's, else
    PCH_HEADER."""
    header = second_pch_header(source)
    if header:
        with open(header) as f:
            return f.read()
    return PCH_HEADER


def is_pch_creator(source):
    return os.path.normcase(os.path.abspath(source)) == os.path.normcase(PCH_CREATOR)


def creator_prefix():
    """PCH_CREATOR's text up to and including its #pragma hdrstop line: what of it goes into the precompiled header."""
    with open(PCH_CREATOR, "rb") as f:
        text = f.read().decode("utf-8", "replace").replace("\r\n", "\n")
    stop = HDRSTOP_LINE.search(text)
    if not stop:
        sys.exit(f"{os.path.relpath(PCH_CREATOR, ROOT)} makes the precompiled header (/Yc) and needs a #pragma hdrstop")
    return text[:stop.end()]


def pch_digest(language=".cpp"):
    """The precompiled header by what it is: its text, everything of src/ its includes reach, and how it's made: for C,
    its unit of ide/pch/; for C++, PCH_CREATOR's text up to its #pragma hdrstop and what that part includes. The rest of
    PCH_CREATOR isn't in the header (/Yc snapshots the compile at the pragma), so editing it doesn't recompile the game."""
    if language not in _pch_digest:
        made_from = creator_text(pch_header_name(), ".c") if language == ".c" else creator_prefix()
        digest = hashlib.sha256(PCH_HEADER.encode() + made_from.encode())
        for name in re.findall(r'^\s*#\s*include\s+"([^"]+)"', PCH_HEADER, re.M):
            digest.update(inputs_digest(os.path.join(INCLUDES[0], name)))
        if language != ".c":
            for name in re.findall(r'^\s*#\s*include\s+"([^"]+)"', made_from, re.M):
                found = [os.path.join(folder, name) for folder in (os.path.dirname(PCH_CREATOR), INCLUDES[0])]
                digest.update(inputs_digest(next((path for path in found if os.path.isfile(path)), found[0])))
        _pch_digest[language] = digest.hexdigest()
    return _pch_digest[language]


def pch_header_name():
    return "precompiled.h" if not os.environ.get("GTASA_PCH_FILE") else f"pch-{hashlib.sha256(PCH_HEADER.encode()).hexdigest()[:16]}.h"


def creator_text(name, language):
    """What a precompiled header (by its name in build/pch) is made from, for the cache keys: its creator unit's text
    (pch_creator_unit), else PCH_UNIT's."""
    creator = pch_creator_unit(os.path.join(PCH_FOLDER, name), language)
    if creator is None:
        return PCH_UNIT
    with open(project_path(creator.path), "rb") as f:
        return f.read().decode("utf-8", "replace")


def pch_header():
    """build/pch's copy of PCH_HEADER's text, written if it isn't there or is another's: its path."""
    # the build's header is precompiled.h; an experiment's (GTASA_PCH_FILE) is named by what it is
    name = pch_header_name()
    header = os.path.join(PCH_FOLDER, name)
    with _pch_lock:
        if not os.path.exists(header) or open(header).read() != PCH_HEADER:
            os.makedirs(PCH_FOLDER, exist_ok=True)
            handle, partial = tempfile.mkstemp(prefix=name + ".", dir=PCH_FOLDER)
            with os.fdopen(handle, "w") as f:
                f.write(PCH_HEADER)
            os.replace(partial, header)
    return header


def empty_pch_digest(source):
    """source's second_pch_header by what it is: its text, everything of src/ its includes reach (as pch_digest's) and
    its unit's text, which it's made from (creator_text)."""
    text = pch_text(source)
    if text not in _pch_digest:
        digest = hashlib.sha256(text.encode() + creator_text(os.path.basename(second_pch_header(source)), ".cpp").encode())
        for name in re.findall(r'^\s*#\s*include\s+"([^"]+)"', text, re.M):
            digest.update(inputs_digest(os.path.join(INCLUDES[0], name)))
        _pch_digest[text] = digest.hexdigest()
    return _pch_digest[text]


def empty_pch_flags(flags, source):
    """/FI and /Yu of build/pch's copy of source's second_pch_header (pch_flags). The header is made once per set of
    flags by /Yc of its unit of ide/pch/, as C's is (make_c_pch), into build/pch."""
    text = pch_text(source)
    name = os.path.basename(second_pch_header(source))
    header = os.path.join(PCH_FOLDER, name)
    digest = hashlib.sha256(" ".join(list(flags) + [empty_pch_digest(source)]).encode()).hexdigest()[:16]
    pch = os.path.join(PCH_FOLDER, os.path.splitext(name)[0] + "-" + digest + ".pch")
    key = os.path.basename(pch)
    with _pch_lock:
        if key not in _pch:
            if not os.path.exists(header) or open(header).read() != text:
                os.makedirs(PCH_FOLDER, exist_ok=True)
                handle, partial = tempfile.mkstemp(prefix=name + ".", dir=PCH_FOLDER)
                with os.fdopen(handle, "w") as f:
                    f.write(text)
                os.replace(partial, header)
            if not pch_ready(pch):
                with pch_lock():
                    if not pch_ready(pch):
                        work = tempfile.mkdtemp(prefix="pch.", dir=PCH_FOLDER)
                        try:
                            make_c_pch(flags, ".cpp", header, pch, work)
                        finally:
                            shutil.rmtree(work, ignore_errors=True)
            _pch[key] = [f"/FI{vc7.winpath(header)}", f"/Yu{vc7.winpath(header)}", f"/Fp{vc7.winpath(pch)}"]
            PCH_OBJECTS.add(pch_object(pch))
        return list(_pch[key])


def pch_object(pch):
    """--pdb: where the object of the /Yc compile that made a precompiled header of ide/pch/'s is kept (make_c_pch)."""
    return pch[:-len(".pch")] + ".obj"


def pch_ready(pch):
    """Whether a precompiled header of make_c_pch's is made: for --pdb, with its object (PCH_OBJECTS)."""
    return os.path.exists(pch) and (not PDB_BUILD or os.path.exists(pch_object(pch)))


def pch_path(flags, language):
    """Where build/pch keeps the precompiled header made with these flags (pch_flags) for this language."""
    key = hashlib.sha256(" ".join(list(flags) + [language, pch_digest(language)]).encode()).hexdigest()[:16]
    return os.path.join(PCH_FOLDER, key + ".pch")


@contextlib.contextmanager
def pch_lock():
    """Held by every compile that makes a precompiled header (PCH_CREATOR's, ide/pch/'s), by a thread of this process
    and by one process of the worktree at a time (a lock on build/pch/pch.lock, which the system drops if the process
    dies). Under it, a header only goes into build/pch if none is there, so that no two compiles write one .pch path and
    none replaces one that another process's cl has open, which fails on Windows. Take it after _pch_lock, never
    before."""
    with _pch_making:
        os.makedirs(PCH_FOLDER, exist_ok=True)
        with open(os.path.join(PCH_FOLDER, PCH_LOCK), "a+b") as f:
            if vc7.WINDOWS:
                import msvcrt
                f.seek(0)
                while True:
                    try:
                        # LK_LOCK tries for 10 seconds, then fails
                        msvcrt.locking(f.fileno(), msvcrt.LK_LOCK, 1)
                        break
                    except OSError:
                        pass
            else:
                import fcntl
                fcntl.flock(f, fcntl.LOCK_EX)
            try:
                yield
            finally:
                if vc7.WINDOWS:
                    f.seek(0)
                    msvcrt.locking(f.fileno(), msvcrt.LK_UNLCK, 1)
                else:
                    fcntl.flock(f, fcntl.LOCK_UN)


def pch_flags(toolchain, flags, source):
    """Unless GTASA_PCH is 0 (build.py --no-pch), what the game's cl 13 files are compiled with on top of flags to use
    the precompiled header, as the original was built with one (#2746: it's what gives a file's .bss the original's
    order): /FI and /Yu of PCH_HEADER's text, made by /Yc with the same flags (cl ignores an /Od that the header wasn't
    made with), once per set of flags and language (a C file can't use C++'s), into build/pch. C++'s is made by
    compiling PCH_CREATOR (compile_source), through its #pragma hdrstop, and C's by its unit of ide/pch/ (make_c_pch).
    PCH_CREATOR itself gets /FI and /Yc, into PCH_MADE in the folder cl runs in. They're in the cache key (compile_key).
    Nothing for RenderWare's VC6 files, nor for a unit whose PrecompiledHeader is NotUsing. A unit that names another
    header gets that one (empty_pch_flags)."""
    if not pch_enabled() or toolchain != vc7.VC7 or not uses_pch(source):
        return []
    if second_pch_header(source):
        return empty_pch_flags(flags, source)
    language = pch_language(source)
    header = pch_header()
    if language == ".cpp" and is_pch_creator(source):
        return [f"/FI{vc7.winpath(header)}", "/Yc", f"/Fp{PCH_MADE}"]
    pch = pch_path(flags, language)
    key = os.path.basename(pch)
    with _pch_lock:
        if key not in _pch:
            if not (pch_ready(pch) if language == ".c" else os.path.exists(pch)):
                make_pch(flags, language, header, pch)
            _pch[key] = [f"/FI{vc7.winpath(header)}", f"/Yu{vc7.winpath(header)}", f"/Fp{vc7.winpath(pch)}"]
            if language == ".c":
                PCH_OBJECTS.add(pch_object(pch))
        return list(_pch[key])


def make_pch(flags, language, header, pch):
    """Makes the precompiled header for these flags: C++'s by compiling PCH_CREATOR with them (compile_creator, which
    keeps the object in the compile cache, so that the build's object is that compile's), C's by /Yc of its unit of
    ide/pch/ (make_c_pch)."""
    if language == ".cpp":
        # the flags are compiler()'s, compile_defines' and the extra ones, in that order (compile_key)
        base = compiler(PCH_CREATOR)[1]
        rest = list(flags[len(base):])
        nonmatching = rest[:len(compile_defines(True))] == compile_defines(True)
        extra = rest[len(compile_defines(nonmatching)):]
        _, creator_flags, stem, cached = compile_key(PCH_CREATOR, nonmatching, extra)
        work = tempfile.mkdtemp(prefix="pch.", dir=PCH_FOLDER)
        try:
            path = compile_creator(creator_flags, stem, cached, work, True, pch)
        finally:
            shutil.rmtree(work, ignore_errors=True)
        if not path or not os.path.exists(pch):
            sys.exit(f"the precompiled header didn't compile: {os.path.relpath(PCH_CREATOR, ROOT)} didn't")
        return
    with pch_lock():
        if pch_ready(pch):
            # another process made it while this one waited
            return
        work = tempfile.mkdtemp(prefix="pch.", dir=PCH_FOLDER)
        try:
            make_c_pch(flags, language, header, pch, work)
        finally:
            shutil.rmtree(work, ignore_errors=True)


def pch_creator_unit(header, language):
    """The projects' unit that makes a precompiled header (header: build/pch's copy, named as the one of src/Game it
    is), or None for an experiment's (GTASA_PCH_FILE), which no project has."""
    if os.path.basename(header).startswith("pch-"):
        return None
    for (forced, unit_language), unit in _creators().items():
        if unit_language == language and os.path.basename(forced) == os.path.basename(header):
            return unit
    return None


def make_c_pch(flags, language, header, pch, work):
    """A precompiled header but the game's C++ one (C's, the projects' other headers'), by /Yc of the projects' unit
    that makes it (ide/pch/'s, forcing in build/pch's copy of the header), else of PCH_UNIT for an experiment's, in
    work, into build/pch (under pch_lock)."""
    creator = pch_creator_unit(header, language)
    if creator is None:
        source = "empty" + language
        with open(os.path.join(work, source), "w") as f:
            f.write(PCH_UNIT.format(name=os.path.basename(header)))
        forced = []
    else:
        source = vc7.winpath(project_path(creator.path))
        forced = [f"/FI{vc7.winpath(header)}"]
    made = os.path.join(work, "empty.pch")
    for _ in range(LAUNCH_ATTEMPTS):
        result = vc7.run("CL.EXE", list(flags) + [f"/I{vc7.winpath(PCH_FOLDER)}"] + [f"/I{vc7.winpath(path)}" for path in INCLUDES]
                         + forced + ["/Yc", f"/Fp{vc7.winpath(made)}", "/Foempty.obj", source], work)
        if LAUNCH_FAILURE not in result.stdout + result.stderr:
            break
    if result.returncode or not os.path.exists(made):
        sys.exit(f"the precompiled header didn't compile: {tail(result.stdout, 2000)}")
    os.replace(made, pch)
    if PDB_BUILD:
        # the header's debug information (its types) is in this object, which the units' objects refer to: LINK
        # needs it among its inputs, or it links them as if they had none (LNK4206)
        os.replace(os.path.join(work, "empty.obj"), pch_object(pch))


def compile_creator(flags, stem, cached, output, cache, pch):
    """PCH_CREATOR's compile (/Yc, pch_flags), which makes the C++ precompiled header for its flags (pch, in build/pch)
    and event.obj. It runs under pch_lock, so one at a time in the worktree whatever asks for it (compile_source, or
    make_pch for a /Yu unit), in a folder of its own, and its header goes into build/pch only if none is there yet. The
    object comes from the cache only if the header is there too, else it's compiled again to make it. Returns the
    object's path in output, or None if it didn't compile."""
    path = os.path.join(output, stem + ".obj")
    if os.path.exists(path):
        os.remove(path)
    with pch_lock():
        if cache and os.path.exists(cached) and os.path.exists(pch):
            shutil.copyfile(cached, path)
            return path
        work = tempfile.mkdtemp(prefix="creator.", dir=PCH_FOLDER)
        try:
            includes = [f"/I{vc7.winpath(folder)}" for folder in INCLUDES]
            for _ in range(LAUNCH_ATTEMPTS):
                result = vc7.run("CL.EXE", flags + includes + [f"/Fo{stem}.obj", vc7.winpath(PCH_CREATOR)], work)
                if LAUNCH_FAILURE not in result.stdout + result.stderr:
                    break
            print(tail(result.stdout, 2000), end="")
            made, obj = os.path.join(work, PCH_MADE), os.path.join(work, stem + ".obj")
            if result.returncode or not os.path.exists(obj) or not os.path.exists(made):
                return None
            if not os.path.exists(pch):
                os.replace(made, pch)
            if cache:
                store_in_cache(obj, cached)
            shutil.copyfile(obj, path)
            return path
        finally:
            shutil.rmtree(work, ignore_errors=True)


def compile_folder(kind):
    """Where a compile of this kind goes: build/<kind> for build.py's own link, a folder of this process's own for
    anything else (private_folder). With --fixes, build/<kind>-fixes: its objects of a matching file aren't the
    matching build's, which LINK and the SecuROM pass take from build/src (#4851)."""
    kind += "-fixes" if FIXES else ""
    return os.path.join(PDB_FOLDER if PDB_BUILD else BUILD, kind) if SHARED else private_folder(kind)


def compile_source(source, nonmatching=False, extra=(), output=None, cache=True):
    """Compiles a file of src/, with its drafts if nonmatching and any extra flags, into output, else into build/src for
    build.py's link and a folder of the process's own for anything else (compile_folder). Returns its object's path, or
    None if it didn't compile. Without cache, cl compiles it whatever the cache has, and nothing is stored."""
    output = output or compile_folder("src-nonmatching" if nonmatching else "src")
    os.makedirs(output, exist_ok=True)
    if source.endswith(ASM):
        stem = os.path.relpath(os.path.abspath(source), ROOT).replace(os.sep, "_").replace("/", "_").rsplit(".", 1)[0]
        return assemble_source(source, stem, output, nonmatching, resolve_flags(extra))
    toolchain, flags, stem, cached = compile_key(source, nonmatching, extra)
    if f"/Fp{PCH_MADE}" in flags:
        # PCH_CREATOR, which makes the precompiled header (pch_flags)
        base = compiler(source)[1] + compile_defines(nonmatching) + resolve_flags(extra)
        return compile_creator(flags, stem, cached, output, cache, pch_path(base, ".cpp"))
    includes = [f"/I{vc7.winpath(path)}" for path in unit_settings(source).includes]
    path = os.path.join(output, stem + ".obj")
    if cache and os.path.exists(cached):
        shutil.copyfile(cached, path)
        return path
    # what's stored is what this compile made, never an object from before it
    if os.path.exists(path):
        os.remove(path)
    # wine can fail to start it right as another of its programs is ending
    for _ in range(LAUNCH_ATTEMPTS):
        result = vc7.run("CL.EXE", flags + includes + [f"/Fo{stem}.obj", vc7.winpath(source)], output, toolchain)
        if LAUNCH_FAILURE not in result.stdout + result.stderr:
            break
    print(tail(result.stdout, 2000), end="")
    if result.returncode or not os.path.exists(path):
        # an old object would pass for this one
        if os.path.exists(path):
            os.remove(path)
        return None
    if cache:
        store_in_cache(path, cached)
    return path


def assemble_source(source, stem, output, nonmatching=False, extra=()):
    """Hand-written asm of src/, for a function whose original was assembly: assembled by ML as asm/ is, and then each
    function given a section of its own (coff.split_functions), so that it's placed and compared as cl's code is."""
    flags = vc7.ML_FLAGS + compile_defines(nonmatching) + list(extra)
    path = os.path.join(output, stem + ".obj")
    assembled = os.path.join(output, stem + ".ml.obj")
    for old in (path, assembled):
        if os.path.exists(old):
            os.remove(old)
    for _ in range(LAUNCH_ATTEMPTS):
        result = vc7.run("ML.EXE", flags + [f"/Fo{stem}.ml.obj", vc7.winpath(source)], output)
        if LAUNCH_FAILURE not in result.stdout + result.stderr:
            break
    print(tail(result.stdout, 2000), end="")
    if result.returncode or not os.path.exists(assembled):
        return None
    problems = coff.split_functions(assembled, path)
    os.remove(assembled)
    for problem in problems:
        print(f"{os.path.relpath(source, ROOT)}: {problem}")
    return None if problems else path


def keyed_object(source, path, nonmatching=False, extra=()):
    """A compiled file of src/ read, with keys for the initialisers whose code has nothing to key them by
    (coff.Object.keyless), from the file compiled again at /Od."""
    obj = coff.Object(path)
    if obj.keyless():
        # --fixes' in folders of its own (compile_folder), as its objects aren't the matching build's
        kind = "src-od-nonmatching" if nonmatching else "src-od"
        output = compile_folder(kind) if FIXES else UNOPTIMISED_OBJ if SHARED else private_folder(kind)
        unoptimised = compile_source(source, nonmatching, list(extra) + ["/Od"], output)
        if unoptimised:
            obj.borrow_keys(coff.Object(unoptimised))
    return obj


def frame_table(source, symbol, nonmatching=False, extra=(), output=None):
    """A function's stack frame from cl's listing: (offset, name) lowest first, as locals are negative and arguments aren't.
    The listing is made in output, else in a folder of the process's own."""
    output = output or private_folder("frame")
    os.makedirs(output, exist_ok=True)
    toolchain, flags = compiler(source)
    flags = flags + compile_defines(nonmatching) + resolve_flags(extra)
    flags = flags + pch_flags(toolchain, flags, source)
    includes = [f"/I{vc7.winpath(path)}" for path in INCLUDES]
    listing = os.path.join(output, "frame.asm")
    if os.path.exists(listing):
        os.remove(listing)
    vc7.run("CL.EXE", flags + includes + ["/FAs", "/Faframe.asm", "/Foframe.obj", vc7.winpath(source)], output, toolchain)
    if not os.path.exists(listing):
        return []
    frame = []
    with open(listing, errors="replace") as f:
        for line in f:
            slot = FRAME_SLOT.match(line)
            if slot:
                frame.append((int(slot[2]), slot[1]))
            elif line.startswith(symbol + "\t") or line.startswith(symbol + " "):
                if " PROC" in line or "\tPROC" in line:
                    return sorted(frame)
            elif line.strip():
                frame = []
    return []


def compile_sources(jobs):
    """Compiles (source, nonmatching) pairs of src/ at the same time, as most of each is wine starting up. Returns their
    objects' paths by pair, None for one that didn't compile."""
    import concurrent.futures

    with concurrent.futures.ThreadPoolExecutor(vc7.JOBS) as pool:
        paths = pool.map(lambda job: compile_source(os.path.join(ROOT, job[0]), job[1]), jobs)
        return dict(zip(jobs, paths))


def compile_placed():
    """Compiles every unit of src/ the canonical projects' Matching has (unit_sources), as the matching link has them (into build/src
    for build.py's own run, a folder of the process's own for another tool's: compile_folder), for LINK's link from
    link/gta_sa.rsp, which names their objects by their stem. Nothing is compiled with NONMATCHING: the build is the
    record, and what it places is matching (#4886; a file with a draft of config/matched/ had NONMATCHING defined
    until then). Returns the folder. (It also readied each object and wrote a linker script for the layout map until
    #4869.)"""
    paths = compile_sources([(source, False) for source in unit_sources()])
    failed = [source for (source, _), path in paths.items() if not path]
    if failed:
        sys.exit(f"didn't compile: {', '.join(failed)}")
    return compile_folder("src")


def link(output, rewritten=None, compact=None):
    """A matching build: LINK's link from link/gta_sa.rsp (link_with_link7), given what no linker gives by
    tools/postlink.py's passes (the dump's IAT, the SecuROM pass over rewritten's functions, the game's headers, the
    file's end). Returns why the SecuROM pass couldn't rewrite a function, for those it couldn't. A link that fails
    leaves LINK_FAILED, so that try-func.py doesn't trust labels from an earlier one."""
    import postlink

    try:
        image, image_map = link_with_link7()
    except SystemExit:
        open(LINK_FAILED, "w").close()
        raise
    if os.path.exists(LINK_FAILED):
        os.remove(LINK_FAILED)
    # folders: where the SecuROM pass finds the objects of the functions it rewrites, to size their code
    return postlink.run(image, image_map, output, rewritten, compact, folders=[SRC_OBJ])


def link_with_link7():
    """The matching link by LINK 7.0 (link7.py), from the checked-in response file (link/gta_sa.rsp,
    link7.link_response, #4816), of the files of src/ compiled first (compile_placed). Returns LINK's exe and its map,
    which the tools read (linkmap.py, #4869)."""
    import link7

    # a failed link leaves no map of an earlier build
    for path in (link7.OUTPUT, link7.OUTPUT[:-4] + ".map"):
        if os.path.exists(path):
            os.remove(path)
    compile_placed()
    link7.link_response()
    return link7.OUTPUT, link7.OUTPUT[:-4] + ".map"


def link_nonmatching_with_link7():
    """--nonmatching: the non-matching build linked by LINK 7.0 (link7.py --nonmatching), from the checked-in response
    file as the matching link is, with the non-matching build's objects (#4869). It links the objects of asm/ the
    matching build assembled, so a matching build has to have been made first. Returns LINK's exe."""
    import link7

    if not os.path.isdir(OBJ):
        sys.exit(f"{os.path.relpath(OBJ, ROOT)} is missing: the non-matching link by LINK takes the objects of asm/ the "
                 "matching build assembles, so run tools/build.py once first")
    return link7.link_nonmatching()


def compare(output, target, expected):
    """Whether a build is what a target's sha256 says, and if not, where it differs from what expected() gives, which is
    None where the compact exe isn't: it isn't needed to build, it only tells where the difference is."""
    with open(output, "rb") as f:
        got = f.read()
    if hashlib.sha256(got).hexdigest() == wanted(target):
        return True
    print(f"{os.path.relpath(output, ROOT)} doesn't match {os.path.relpath(target, ROOT)}, sha256 {hashlib.sha256(got).hexdigest()}")
    original = expected()
    if original is not None:
        print(f"size {len(got)}, expected {len(original)}")
        different = [i for i in range(min(len(original), len(got))) if original[i] != got[i]]
        print(f"{len(different)} bytes differ, the first at file offsets {[hex(i) for i in different[:8]]}")
        # a file offset isn't an address: .text's is 0x400c00 less than its address, so reading one as an address lands
        # in an earlier function (dat14, 2026-11-21); this says where they are
        for where in describe_offsets(got, different):
            print(f"  {where}")
    return False


def describe_offsets(image, offsets, limit=8):
    """Each differing function (or section) of a PE image, from its file offsets: its address, its name in
    tools/report/functions.csv and how many of the bytes are in it, the first `limit` of them."""
    pe = struct.unpack_from("<I", image, 0x3c)[0]
    count, optional = struct.unpack_from("<H", image, pe + 6)[0], struct.unpack_from("<H", image, pe + 20)[0]
    base = struct.unpack_from("<I", image, pe + 24 + 28)[0]
    sections = []
    for i in range(count):
        at = pe + 24 + optional + 40 * i
        name = image[at:at + 8].rstrip(b"\0").decode("latin-1")
        address, size, raw = struct.unpack_from("<I", image, at + 12)[0], *struct.unpack_from("<II", image, at + 16)
        sections.append((raw, raw + size, base + address, name))
    functions = []
    with open(os.path.join(ROOT, "tools", "report", "functions.csv"), newline="") as f:
        for row in csv.DictReader(f):
            functions.append((int(row["address"], 16), int(row["size"]), row["name"]))
    functions.sort()
    starts = [function[0] for function in functions]
    places = collections.OrderedDict()
    for offset in offsets:
        place = "the headers"
        for raw, end, address, name in sections:
            if raw <= offset < end:
                va = address + offset - raw
                i = bisect.bisect_right(starts, va) - 1
                if i >= 0 and va < functions[i][0] + functions[i][1]:
                    place = f"{functions[i][0]:x} {functions[i][2]}"
                else:
                    place = f"{name} {va:x}"
                break
        places[place] = places.get(place, 0) + 1
        if len(places) > limit:
            del places[place]
            break
    return [f"{place}: {n} bytes" for place, n in places.items()]


def main():
    global SHARED
    # the link reads build/src and its siblings, which only this compiles into
    SHARED = True
    if "--ld" in sys.argv:
        sys.exit("--ld is gone: GNU ld's link was retired (#4478), and build.py links with LINK 7.0")
    if "--no-pch" in sys.argv:
        os.environ[PCH_VARIABLE] = "0"
    problems = missing_prerequisites()
    if problems:
        sys.exit("\n".join(problems + ["the toolchain isn't all there: README.md's \"Getting started\" says where "
                                        "each piece comes from"]))
    nonmatching = "--nonmatching" in sys.argv
    fixes_requested(sys.argv)
    if "--pdb" in sys.argv:
        if nonmatching or "--no-pch" in sys.argv:
            sys.exit("--pdb is the matching build with debug information: no --nonmatching, no --no-pch")
        pdb_build()
        return
    if nonmatching:
        # LINK links the matching build's objects of asm/ (its layout's), which that build assembled, and link7.py
        # compiles src/ for it
        exe = link_nonmatching_with_link7()
        # its symbols file, from LINK's map (#4750)
        import linksymbols

        if not linksymbols.run(exe):
            sys.exit(1)
        print(f"built {os.path.relpath(exe, ROOT)}")
        return
    compact_only = "--compact" in sys.argv
    import securom

    table = securom.read_table()
    # SecuROM's sequences and the bytes after a moved function's code come from asm/securom/, not from a game exe
    rewritten = securom.linked(table)
    common = asm_files()
    if "--link-only" not in sys.argv:
        assemble(common)
    compact = read_original()
    failed = link(REFERENCE, rewritten=rewritten, compact=compact)
    for address, why in sorted(failed.items()):
        print(f"the SecuROM pass can't rewrite {address:x}: {why}")
    matches = compare(REFERENCE, TARGET, read_original) and not failed
    if not matches and rewritten:
        print("if a dual or equivalent function's code changed, tools/securom.py says again which the pass can link")
    shutil.copyfile(REFERENCE, OUTPUT)
    if not compact_only and not normal(rewritten):
        matches = False
    # try-func.py takes the original's bytes from build/gta_sa_original.exe, which says nothing unless both pass
    if not matches:
        open(DOESNT_MATCH, "w").close()
        sys.exit(1)
    if os.path.exists(DOESNT_MATCH):
        os.remove(DOESNT_MATCH)
    # each exe's symbols file, from the link's map and what it placed (#4750)
    import linksymbols

    exes = [OUTPUT] + ([] if compact_only else [NORMAL_OUTPUT])
    if not all([linksymbols.run(exe, linksymbols.MATCHING_MAP) for exe in exes]):
        sys.exit("the exes match, but their symbols files weren't written")
    print(f"{os.path.relpath(OUTPUT, ROOT)} matches {os.path.relpath(TARGET, ROOT)} with {len(rewritten)} of "
          f"{len(table)} dual and equivalent functions from src/ through the SecuROM pass "
          f"({sum(bool(row['sequences']) for row in rewritten.values())} with SecuROM's sequences from asm/securom/)"
          + ("" if compact_only else f", and made {os.path.relpath(NORMAL_OUTPUT, ROOT)}"))
    print("matches")
    if OBJECT_CACHE:
        store_objects(common)


def pdb_requested():
    """--pdb: compiles with DEBUG_INFO into PDB_FOLDER, with its own compile cache, precompiled headers and library
    objects, and LINK's link in PDB_FOLDER/link7, in this module and in the one tools import as build (they're two when
    build.py is the script), so that the matching build's objects, caches and link stay as they are."""
    import build as imported
    import libsource
    import link7

    for module in {sys.modules[__name__], imported}:
        module.PDB_BUILD = True
        module.COMPILE_CACHE = os.path.join(PDB_FOLDER, "compiled")
        module.PCH_FOLDER = os.path.join(PDB_FOLDER, "pch")
        # the units' settings, read once already for PCH_CREATOR, are read again with DEBUG_INFO
        module._units.clear()
        module._pch.clear()
    libsource.OBJ = os.path.join(PDB_FOLDER, "libraries")
    link7.OUT = os.path.join(PDB_FOLDER, "link7")
    link7.OUTPUT = os.path.join(link7.OUT, "gta_sa.exe")


# --pdb's outputs: the compact exe of the link with debug information (which is the compact exe itself when the layout
# is the original's), and its PDB
PDB_EXE = os.path.join(PDB_FOLDER, "gta_sa.exe")
PDB_FILE = os.path.join(PDB_FOLDER, "gta_sa.pdb")


def section_bytes(path):
    """{name: raw bytes} of a PE image's sections."""
    with open(path, "rb") as f:
        image = f.read()
    pe = struct.unpack_from("<I", image, 0x3c)[0]
    count, optional = struct.unpack_from("<H", image, pe + 6)[0], struct.unpack_from("<H", image, pe + 20)[0]
    found = {}
    for i in range(count):
        at = pe + 24 + optional + 40 * i
        name = image[at:at + 8].rstrip(b"\0").decode("latin-1")
        size, raw = struct.unpack_from("<II", image, at + 16)
        found[name] = image[raw:raw + size]
    return found


def loaded_sections(obj):
    """An object's sections but its debug information (.debug$S, .debug$T...), as (name, COMDAT symbol, flags, data,
    relocations' count) by index: what LINK lays out of it, in its order."""
    found = {}
    for i, section in enumerate(obj.sections):
        if section["name"].startswith(".debug$"):
            continue
        symbol = next((s["name"] for s in obj.symbols.values() if s["section"] == i + 1 and s["storage"] == coff.EXTERNAL),
                      "")
        found[i] = (section["name"], symbol, section["flags"], section["data"], len(section["relocations"]))
    return found


def reorder_sections(path, reference):
    """--pdb: puts the sections of an object compiled with debug information in the order of the same unit's object
    compiled without it (reference, the matching build's), when they're the same sections: cl 13 at /Z7 or /Zi (not
    /Zd) emits some files' functions and inline copies in another order, the same bytes, and LINK lays out an object's
    sections in its order. Only the section table and the symbols' section numbers change (each debug section goes after
    the section it's associated with, or the one it came after); the sections' contents stay where they are. Gives
    "same" (nothing to do), "reordered", or None where the sections themselves differ."""
    ours, theirs = coff.Object(path), coff.Object(reference)
    mine, wanted = loaded_sections(ours), loaded_sections(theirs)
    if list(mine.values()) == list(wanted.values()):
        return "same"
    if sorted(mine.values()) != sorted(wanted.values()):
        return None
    by_content = collections.defaultdict(list)
    for i, key in mine.items():
        by_content[key].append(i)
    order = [by_content[key].pop(0) for key in wanted.values()]
    # each debug section after its parent (an associative COMDAT's) or after the section it followed
    parents = {i: s["parent"] for i, s in enumerate(ours.sections) if i not in mine}
    after = collections.defaultdict(list)
    previous = -1
    for i in range(len(ours.sections)):
        if i in mine:
            previous = i
        else:
            after[parents[i] if parents[i] is not None else previous].append(i)
    new = list(after[-1])
    for i in order:
        new += [i] + after[i]
    assert sorted(new) == list(range(len(ours.sections)))
    number = {old + 1: index + 1 for index, old in enumerate(new)}
    data = bytearray(ours.data)
    table = coff.HEADER_SIZE + struct.unpack_from("<H", data, 16)[0]
    headers = [bytes(data[table + i * coff.SECTION_SIZE:table + (i + 1) * coff.SECTION_SIZE]) for i in range(len(new))]
    for index, old in enumerate(new):
        data[table + index * coff.SECTION_SIZE:table + (index + 1) * coff.SECTION_SIZE] = headers[old]
    i = 0
    while i < ours.symbol_count:
        at = ours.table + i * coff.SYMBOL_SIZE
        section, storage, aux = struct.unpack_from("<h", data, at + 12)[0], data[at + 16], data[at + 17]
        if section > 0:
            struct.pack_into("<h", data, at + 12, number[section])
            if storage == coff.STATIC and aux and ours.symbols[i]["name"] == ours.sections[section - 1]["name"]:
                associated, selection = struct.unpack_from("<HB", data, at + coff.SYMBOL_SIZE + 12)
                if selection == coff.ASSOCIATIVE:
                    struct.pack_into("<H", data, at + coff.SYMBOL_SIZE + 12, number[associated])
        i += 1 + aux
    with open(path, "wb") as f:
        f.write(data)
    return "reordered"


def pdb_objects(folder):
    """--pdb: each object of folder held to the matching build's of the same unit (build/src), and put in its order
    (reorder_sections) where only the order differs. One whose code debug information changed (VC6 keeps a variable an
    __asm block uses on the stack under /Z7 and /Zi: ssematbl.c) is compiled again with line numbers only (/Zd), and if
    that differs too, the matching build's object is taken, with no debug information. Prints what it did to which."""
    done = collections.defaultdict(list)
    for name in sorted(os.listdir(folder)):
        path, reference = os.path.join(folder, name), os.path.join(SRC_OBJ, name)
        if not name.endswith(".obj") or not os.path.exists(reference):
            continue
        result = reorder_sections(path, reference)
        if result is None:
            source = next(s for s in unit_sources() if compile_key(os.path.join(ROOT, s))[2] + ".obj" == name)
            lines = compile_source(os.path.join(ROOT, source), extra=["/Zd"], output=os.path.join(PDB_FOLDER, "lines"))
            if lines and reorder_sections(lines, reference) is not None:
                shutil.copyfile(lines, path)
                result = "lines only (/Zd)"
            else:
                shutil.copyfile(reference, path)
                result = "no debug information"
        done[result].append(name)
    for result in ("reordered", "lines only (/Zd)", "no debug information"):
        if done[result]:
            print(f"{len(done[result])} objects {result}: {', '.join(n[:-4] for n in done[result])}")


def pdb_build():
    """build.py --pdb (the user's request of 2026-12-04): the matching build compiled again with DEBUG_INFO (every unit
    of src/, cl 13's and VC6's, and the libraries compiled from thirdparty/), with the precompiled headers made with it
    too, linked by LINK from the same response file (/DEBUG) into PDB_FOLDER/link7, and postlink.py's passes run on
    it as on the matching link. Debug information doesn't change the code: the exe is held to link/gta_sa.sha256 as
    the matching build's is, so the PDB (PDB_FILE: types, line numbers, locals) describes the compact exe as it is.
    Where it doesn't match, each section is compared with the matching build's, which has to have been made first
    anyway (LINK takes its objects of asm/). It's never the default, nor part of the gates."""
    import link7
    import postlink
    import securom

    pdb_requested()
    if not os.path.isdir(OBJ):
        sys.exit("run tools/build.py first: --pdb links the objects of asm/ it assembles")
    folder = compile_placed()
    pdb_objects(folder)
    pdb = os.path.join(link7.OUT, link7.pdb_flags("gta_sa")[1][len("/PDB:"):])
    # a PDB from an earlier link would be added to (its age counted up), not written anew
    for path in (link7.OUTPUT, link7.OUTPUT[:-4] + ".map", pdb):
        if os.path.exists(path):
            os.remove(path)
    # the objects that hold the types of the precompiled headers of ide/pch/ (PCH_OBJECTS), after every object of the
    # response file's: they have no code or data of their own, so nothing moves
    pch_objects = [f'"{vc7.winpath(path)}"' for path in sorted(PCH_OBJECTS)]
    for path in sorted(PCH_OBJECTS):
        laid_out = [s[0] for s in loaded_sections(coff.Object(path)).values() if s[0] != ".drectve"]
        if laid_out:
            sys.exit(f"{os.path.relpath(path, ROOT)} has sections LINK would lay out ({', '.join(laid_out)})")

    def with_pch_objects(lines):
        at = next((i for i, line in enumerate(lines) if link7.is_library(line)), len(lines))
        return lines[:at] + pch_objects + lines[at:]

    link7.link_response(compiled_folder=folder, edit=with_pch_objects)
    rewritten = securom.linked(securom.read_table())
    failed = postlink.run(link7.OUTPUT, link7.OUTPUT[:-4] + ".map", PDB_EXE, rewritten, read_original(),
                          folders=[folder])
    for address, why in sorted(failed.items()):
        print(f"the SecuROM pass can't rewrite {address:x}: {why}")
    if not os.path.exists(pdb):
        sys.exit(f"LINK wrote no PDB ({os.path.relpath(pdb, ROOT)})")
    shutil.copyfile(pdb, PDB_FILE)
    if compare(PDB_EXE, TARGET, read_original) and not failed:
        print(f"{os.path.relpath(PDB_EXE, ROOT)} matches {os.path.relpath(TARGET, ROOT)}: "
              f"{os.path.relpath(PDB_FILE, ROOT)} describes the compact exe")
        return
    if os.path.exists(OUTPUT) and not os.path.exists(DOESNT_MATCH):
        ours, matching = section_bytes(PDB_EXE), section_bytes(OUTPUT)
        for name in sorted(set(ours) | set(matching)):
            a, b = ours.get(name, b""), matching.get(name, b"")
            if a != b:
                differing = sum(x != y for x, y in zip(a, b)) + abs(len(a) - len(b))
                print(f"{name}: {differing} bytes differ from {os.path.relpath(OUTPUT, ROOT)}'s")
    sys.exit(f"{os.path.relpath(PDB_EXE, ROOT)} isn't the compact exe: debug information moved code, so "
             f"{os.path.relpath(PDB_FILE, ROOT)} doesn't describe it")


def normal(rewritten):
    """The normal exe, from the link the compact exe was made of: LINK's, as it is, with none of postlink.py's passes
    and no check (the user's ruling of 2026-12-02, #4822). Whether it's made."""
    import link7

    shutil.copyfile(link7.OUTPUT, NORMAL_OUTPUT)
    print(f"{os.path.relpath(NORMAL_OUTPUT, ROOT)} is LINK's own link, with none of postlink.py's passes")
    return True


if __name__ == "__main__":
    main()
