#!/usr/bin/env python3
"""Writes the other IDE projects in ide/ from the canonical ones, ide/vs2025/ (ide/README.md, #3740, #4839, #4817).

usage: gen-ide.py [--check]

Every solution has two configurations (the user's, 2026-12-02):

- **Matching** (Win32): the original's tools from deps/ (cl 13, VC6, ML 7, LINK 7.0). In VS2010 and VS2025 MSBuild
  runs them itself: ide/matching.targets (TARGETS, #4821), written here from link/'s response files and the canonical
  projects' Matching settings (tools/project.py, through build.py and libsource.py), an item and command per unit, compiled in parallel, then LIB, LINK, the patcher
  (tools/postlink/postlink.c, built there too) and the SecuROM pass (tools/securom/securom.c with capstone's C library,
  built there too: no Python). VS2005's
  VCBuild has no MSBuild targets: there the same steps are custom build steps, every compile a file's (VS2005 has no
  cl 13 of its own), and LIB and LINK steps on link/'s response files (vs2005_matching). VS.NET 2002
  builds it itself (#3739, #4821): custom build steps for deps' cl 13 (the game, libjpeg: #4839), VC6, ML and RC, LIB
  and LINK on link/'s response files, then the patcher and the SecuROM pass, all from matching_steps as the targets.
- **Normal** (Win32 and x64; vs2005 Win32 only, VS2005_PLATFORMS): a native project of the IDE's own compiler (VS2005's VC8, VS2010's VC10, the installed
  Visual Studio's in vs2025): the game's files, RenderWare's, libpng's, zlib's, libjpeg's and Ogg Vorbis's (libogg and
  libvorbis from thirdparty/, #4835), compiled and linked by Visual Studio itself with nothing else run, no build
  events and no custom build steps (NORMAL_*). It defines NONMATCHING (every file's drafts) and GTA_PORT (the ports'
  forms: no .asm files, the processor queries as intrinsics, the 64-bit fixes), and has the D3D9 renderer only.
  libjpeg is compiled from thirdparty/prepared/jpeg-6b/ (and Matching's libpng from thirdparty/prepared/libpng-1.0.12/,
  PNG_FOLDER), tools/libsource.py's checked-in copies of thirdparty/jpeg-6b with the game's changes applied (#4817),
  which tools/build.py compiles too, as the game passes libjpeg four bytes a pixel and the folder has only the members
  the game links. This writes them (libsource.write_copies) along with ide/, and --check checks them.

The projects:
- ide/vs2005/: gtasa.sln and the .vcproj projects, Visual Studio 2005's formats (solution 9.00, project 8.00);
- ide/vs2010/: gtasa.sln, the .vcxproj projects and their .filters, Visual Studio 2010's (solution 11.00, ToolsVersion
  4.0, its own toolset, v100);
- ide/vs2025/: not written here. It's the canonical projects (#4817), kept by hand, for Visual Studio 2012 and later
  (solution 12.00, no ToolsVersion, the installed Visual Studio's own toolset; its Normal has the Linux port's OpenAL
  Soft and FFmpeg audio), which tools/project.py reads and the rest is derived from; --check holds them to src/;
- ide/vs2002/: VS.NET 2002's native solution (#3739), formats 7.00 as its installer's samples and wizards have them:
  Matching only (gtasa.sln, game.vcproj, libjpeg.vcproj, renderware.vcproj, postlink.vcproj, capstone.vcproj,
  securom.vcproj, gtasa.vcproj: see VS2002 below).
gtasa is the game; renderware, zlib, libpng, libogg, libvorbis and libjpeg are Normal's static libraries. The
solution's Matching builds gtasa alone in vs2010 and vs2025 (matching.targets); in vs2005 renderware, zlib, libpng and
libjpeg compile their files too.

Run it again whenever a file of src/ is added, removed or renamed, and commit what changes. --check writes nothing and
exits 1 if any of them (or of thirdparty/prepared/) isn't what it would write. The output only depends on the file list
and thirdparty/, as the GUIDs are made from fixed names, so it's the same on any machine.
"""
import collections
import os
import subprocess
import sys
import uuid
from xml.sax.saxutils import escape

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import archives  # noqa: E402
import build  # noqa: E402
import project as canonical  # noqa: E402
import libraries  # noqa: E402
import libsource  # noqa: E402
import postlink  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IDE = os.path.join(ROOT, "ide")
NAME = "gtasa"
MATCHING, NORMAL = "Matching", "Normal"
# each configuration's platforms: there's no 64-bit original
PLATFORMS = {MATCHING: ["Win32"], NORMAL: ["Win32", "x64"]}
CONFIGURATIONS = [(c, p) for c in (MATCHING, NORMAL) for p in PLATFORMS[c]]
# what Matching's build gives, to debug, relative to the repository: the compact exe (build.py writes
# build\gta_sa_normal.exe too)
MATCHING_OUTPUT = r"build\gta_sa.exe"
# for IntelliSense only: where build.py's cl finds headers (build.INCLUDES and vc7.env), and its forced include
INCLUDES = [r"src", r"deps\rw36\RW36\Graphics\rwsdk\include\d3d9", r"deps\oggvorbis-win32sdk-1.0.1\include",
            r"deps\vc7\INCLUDE", r"deps\vc7\PLATFORMSDK\Include", r"deps\dx90bsdk\sdk\Include"]
FORCED_INCLUDE = r"src\Game\precompiled.h"
MATCHING_DEFINES = ["WIN32", "_WINDOWS", "_MT"]
# where the debugger starts the game: the game's files, as tools/playtest.py has them
GAME = r"deps\game"
# a path of the repository from a project's file, two folders below the root (kept out of f-strings' braces, which
# can't have a backslash before Python 3.12)
BACKSLASH = "\\"
UP = "..\\..\\"
VC_PROJECT = "{8BC9CEB8-8B4A-11D0-8D11-00A0C91BC942}"
SOURCE = (".c", ".cpp")
HEADER = (".h", ".inl")
# Normal (#4839): the projects Visual Studio compiles and links itself
# libjpeg's files as the game's build compiles them (libsource.prepared: upstream's, the game's jconfig.h and its
# diffs, among them jmorecfg.h's RGB_PIXELSIZE 4 and the options that leave out the members thirdparty/ hasn't got),
# checked in by libsource.py so that no tool runs at build time; build.py compiles the same files (#4817)
JPEG_FOLDER = r"thirdparty\prepared\jpeg-6b"
# every Normal file's defines: the drafts (NONMATCHING), the ports' forms (GTA_PORT: RenderWare's C maths for its
# three .asm files, cpuid/rdtsc/MXCSR as intrinsics, the 64-bit fixes), the fixes of PC's own bugs (GTA_FIXES, as the
# Linux and macOS ports have them by default: docs/decompiling.md, "Fixes (GTA_FIXES)"; user, 2026-12-02), no
# deprecation warnings for the C runtime's and Winsock's old names
NORMAL_DEFINES = ["NONMATCHING", "GTA_PORT", "GTA_FIXES", "_CRT_SECURE_NO_WARNINGS", "_CRT_NONSTDC_NO_WARNINGS",
                  "_WINSOCK_DEPRECATED_NO_WARNINGS"]
# x64's: no x87 inline assembly (RenderWare's headers' NOASM, rwplcore.h's int32fromreal by a C cast), and no 32-bit
# only SDK (#4835): Creative's EAX.DLL and QuickTime for Windows have no 64-bit build, so DirectSound is created
# without EAX, as on a card that hasn't got it (AEAudioHardwarePC.cpp), and QuickTime's user tracks are unavailable,
# as on a PC without QuickTime (AudioFileQT.cpp): Windows Media still plays .wma and .mp3, AEVorbisDecoder .ogg
X64_DEFINES = ["NOASM", "RWINT32FROMFLOAT", "GTASA_PORT_NO_EAX", "GTASA_PORT_NO_QUICKTIME"]
PLATFORM_DEFINES = {"Win32": ["WIN32", "_WINDOWS"], "x64": ["_WINDOWS"] + X64_DEFINES}
# libogg's and libvorbis's, thirdparty/'s (#4835): Normal's static libraries of Ogg Vorbis, for Win32 and x64
OGG = r"thirdparty\libogg-1.3.6"
VORBIS = r"thirdparty\libvorbis-1.3.7"
OGG_VORBIS_INCLUDES = [OGG + r"\include", VORBIS + r"\include"]
# the SDKs' headers: RenderWare's from deps/ and Ogg Vorbis's from thirdparty/, ahead of the system's (a project's own
# folders)
NORMAL_INCLUDES = [r"deps\rw36\RW36\Graphics\rwsdk\include\d3d9"] + OGG_VORBIS_INCLUDES
# and these after them (the IDE's IncludePath, or VS2005's own folders named first): DirectX 9.0b's (d3dx9, and what an
# IDE's Windows SDK doesn't have) and VS.NET 2002's Platform SDK's (its prerelease/ DirectX 8 headers, which the game
# includes as <prerelease/dsound.h>). Ahead of the IDE's, DirectX 9.0b's basetsd.h hides the newer one winnt.h needs
NORMAL_AFTER = [r"deps\dx90bsdk\sdk\Include", r"deps\vc7\PLATFORMSDK\Include"]
# x64's D3DX (#4835): DirectX 9.0b's d3dx9.lib is 32-bit only, so x64 links the import library of d3dx9_43.dll from
# Microsoft's Microsoft.DXSDK.D3DX package (deps/dxsdk-d3dx, the June 2010 SDK's D3DX9). The game's files include
# DirectX 9.0b's d3dx9 headers by their path, and what they call (D3DXAssembleShader and the maths) is declared the same
# in both. d3dx9_43.dll has to be next to the exe or in the game's folder (ide/README.md)
D3DX43 = r"deps\dxsdk-d3dx\build\native"
# the game's: char unsigned (build.py's /J), precompiled.h's text as a forced include (C++ files only: no precompiled
# header, each file compiles alone), libjpeg's own jpeglib.h (jpeg/jpeglib.h's i386 layout is the original's, x64's
# differs), with INT32 from the Windows SDK's basetsd.h, which jmorecfg.h leaves alone with XMD_H
GAME_DEFINES = ["GTASA_PORT_IJG_JPEGLIB", "XMD_H"]
# the libraries the game links, besides the solution's (Ogg Vorbis among them). Win32's: DirectX 9.0b's d3dx9.lib (a
# static library: no newer SDK has one), EAX's and QuickTime's from deps/, the rest the Windows SDK's (or DirectX
# 9.0b's, found first); MSVC 2015 and later's C runtime keeps the old printf family in legacy_stdio_definitions.lib,
# which d3dx9.lib and qtmlClient.lib call. x64's: the D3DX package's d3dx9.lib
NORMAL_LIBRARIES = ["d3d9.lib", "dinput8.lib", "dsound.lib", "ddraw.lib", "dxguid.lib", "strmiids.lib", "winmm.lib",
                    "ws2_32.lib"]
WIN32_LIBRARIES = ["d3dx9.lib", "eax.lib", "qtmlClient.lib"]
WIN32_LIBRARY_FOLDERS = [r"deps\dx90bsdk\sdk\Lib", r"deps\eax-unified\lib",
                         r"deps\qt6sdk\QT6 SDK (Win)\Interfaces & Libraries\QTDevWin\Libraries"]
PLATFORM_LIBRARIES = {"Win32": WIN32_LIBRARIES, "x64": ["d3dx9.lib"]}
PLATFORM_LIBRARY_FOLDERS = {"Win32": WIN32_LIBRARY_FOLDERS, "x64": [D3DX43 + r"\release\lib\x64"]}
# vs2010's x64 (#4900): Windows SDK 7.0A and 7.1, VS2010's, have no x64 dxguid.lib, which the DirectX SDK (June 2010)
# has in its Lib\x64. DXSDK_DIR is the folder its setup names in the environment variable of that name (with a final
# backslash), here defaulting to where setup puts it; after the IDE's LibraryPath, so that only what the Windows SDK
# hasn't got comes from it. vs2025's Windows 10/11 SDK has both
DXSDK_DIR_DEFAULT = "$(ProgramFiles)\\Microsoft DirectX SDK (June 2010)\\"
VS2010_X64_LIBRARY_PATH = "$(LibraryPath);$(DXSDK_DIR)Lib\\x64"
# x64's files left out
X64_EXCLUDED = []
# loaded when first called, as the original has them (link7.py's /DELAYLOAD)
DELAY_LOADED = ["d3d9.dll", "dinput8.dll", "dsound.dll", "ddraw.dll"]
# x64 links no ddraw.lib (#4900): Windows SDK 7.0A/7.1 and the DirectX SDK have no x64 one, and the ports' osw.cpp gets
# DirectDrawCreateEx from DDRAW.DLL at run time, as GetDirectXVersion does
X64_LEFT_OUT = ["ddraw.lib", "ddraw.dll"]


def libraries_of(platform):
    return [n for n in NORMAL_LIBRARIES + PLATFORM_LIBRARIES[platform] if platform != "x64" or n not in X64_LEFT_OUT]


def delay_loaded(platform):
    return [n for n in DELAY_LOADED if platform != "x64" or n not in X64_LEFT_OUT]


def guid(name):
    return "{" + str(uuid.uuid5(uuid.NAMESPACE_URL, f"https://github.com/Almamu/gtasa-pc-matching/{name}")).upper() + "}"


def tracked(prefix):
    """A folder's files as git has them, else as they are on disk, with backslashes, sorted."""
    try:
        listed = subprocess.run(["git", "ls-files", "-z", prefix], cwd=ROOT, capture_output=True, check=True).stdout
        paths = [path.decode() for path in listed.split(b"\0") if path]
    except (OSError, subprocess.CalledProcessError):
        paths = [os.path.relpath(os.path.join(folder, name), ROOT).replace(os.sep, "/")
                 for folder, _, names in os.walk(os.path.join(ROOT, *prefix.split("/"))) for name in names]
    return sorted((path.replace("/", "\\") for path in paths), key=lambda path: (path.lower(), path))


def files():
    """src/'s files: the canonical projects' items there (canonical_problems holds them to git's), and what they don't
    list (the icon)."""
    listed = {unit.path.replace("/", BACKSLASH) for unit in canonical.items()
              if unit.project in ("gtasa", "renderware") and unit.path.startswith("src/")}
    return sorted(listed | {p for p in tracked("src") if not p.lower().endswith(PROJECT_FILES)},
                  key=lambda path: (path.lower(), path))


# what's an item of the canonical projects (the rest of src/, the icon, is the resource script's)
PROJECT_FILES = (".c", ".cpp", ".h", ".inl", ".rc", ".asm")


def jpeg_files():
    """{name: bytes}: libjpeg's prepared files, JPEG_FOLDER's."""
    return libsource.prepared(libraries.libraries()["libjpeg"])


class Project:
    """A Normal project: kind (Application or StaticLibrary), its compiled files and headers (paths of the
    repository), its include folders and defines, per-file settings ({path: {setting: value}}), compiler settings of
    its own and the projects it links. vs2005's projects also get matching, their part of Matching (vs2005_matching)."""

    def __init__(self, name, kind, sources, headers, includes, defines, per_file=None, settings=None, references=()):
        self.name, self.kind, self.sources, self.headers = name, kind, sources, headers
        self.includes, self.defines, self.per_file = includes, defines, per_file or {}
        self.settings, self.references = settings or {}, references
        self.matching = None


def object_names(sources):
    """Object file names for the files whose name another file of the project shares (RenderWare's two stdkey.c):
    their folder's name and theirs, as a project gives every object its file's name in one folder."""
    stems = collections.Counter(path.rsplit(BACKSLASH, 1)[1].rsplit(".", 1)[0].lower() for path in sources)
    names = {}
    for path in sources:
        stem = path.rsplit(BACKSLASH, 1)[1].rsplit(".", 1)[0]
        if stems[stem.lower()] > 1:
            names[path] = path.split(BACKSLASH)[-2] + "_" + stem + ".obj"
    return names


def normal_files(name):
    """(sources, headers) of a canonical project's Normal|Win32 (ide/vs2025/<name>.vcxproj, #4817), paths from the root
    with backslashes, in its order: the files the other IDEs' Normal projects have."""
    sources, headers = [], []
    for unit in canonical.items("Normal", "Win32"):
        if unit.project != name or unit.kind not in ("ClCompile", "ClInclude") or canonical.excluded(unit.settings):
            continue
        (sources if unit.kind == "ClCompile" else headers).append(unit.path.replace("/", BACKSLASH))
    return sources, headers


def normal_projects(paths):
    """Normal's projects, gtasa last: the canonical projects' files (vs2025's port audio files aren't theirs)."""
    rw_sources = [p for p in paths if p.startswith("src\\RenderWare\\") and p.lower().endswith(".c")]
    rw_headers = [p for p in paths if p.startswith("src\\RenderWare\\") and p.lower().endswith(HEADER)]
    game_sources = [p for p in paths if p.startswith("src\\Game\\") and p.lower().endswith(SOURCE + (".rc",))]
    game_headers = [p for p in paths if p.startswith("src\\Game\\") and p.lower().endswith(HEADER)]
    projects = [Project("renderware", "StaticLibrary", rw_sources, rw_headers, ["src"] + NORMAL_INCLUDES, [],
                        per_file={p: {"ObjectFileName": name} for p, name in object_names(rw_sources).items()})]
    for library, includes in [("zlib", [r"thirdparty\zlib-1.1.3"]),
                              ("libpng", [r"thirdparty\libpng-1.0.12", r"thirdparty\zlib-1.1.3"])]:
        # its canonical project's Matching defines (libpng's options); the rest of its flags are cl 13's or VC6's code
        # generation. libpng's game changes (thirdparty/patches/libpng-1.0.12) are RenderWare's float to int
        # conversions, x87 assembly the same as the release's casts, so Normal has upstream's
        defines = [flag[2:] for flag in libsource.matching(library).flags if flag.startswith("/D")]
        projects.append(Project(library, "StaticLibrary", *normal_files(library), includes, defines))
    # Ogg Vorbis (#4835): upstream's sources as its own Visual Studio projects compile them (libogg's, and libvorbis's
    # decoder with vorbisfile), static libraries in place of the 1.0.1 SDK's 32-bit DLLs
    for library, includes in [("libogg", [OGG + r"\include"]),
                              ("libvorbis", [VORBIS + r"\include", VORBIS + r"\lib", OGG + r"\include"])]:
        projects.append(Project(library, "StaticLibrary", *normal_files(library), includes, []))
    # libjpeg is C++ in the game (its project's /TP, its names decorated) with char unsigned (/J)
    projects.append(Project("libjpeg", "StaticLibrary", *normal_files("libjpeg"), [JPEG_FOLDER], [],
                            settings={"CompileAs": "CompileAsCpp", "DefaultCharIsUnsigned": True}))
    game_per_file = {p: {"ForcedIncludeFiles": ""} for p in game_sources if p.lower().endswith(".c")}
    for p in X64_EXCLUDED:
        game_per_file.setdefault(p, {})["ExcludedFromBuild|x64"] = "true"
    projects.append(Project(NAME, "Application", game_sources, game_headers, ["src"] + NORMAL_INCLUDES + [JPEG_FOLDER],
                            GAME_DEFINES, per_file=game_per_file,
                            settings={"DefaultCharIsUnsigned": True, "ForcedIncludeFiles": FORCED_INCLUDE},
                            references=[p.name for p in projects]))
    return projects


def attr(value):
    """An attribute's value in double quotes, as Visual Studio writes them."""
    return '"' + escape(value, {'"': "&quot;", "\r\n": "&#x0D;&#x0A;"}) + '"'


# the project file's folder, with its backslash: Visual Studio 2005's macro, which the .vcxproj projects have as
# MSBuild's reserved property instead (vcxproj)
PROJECT_DIR = "$(ProjectDir)"
MSBUILD_PROJECT_DIR = "$(MSBuildProjectDirectory)\\"


def from_project(path):
    """A path of the repository as the projects give it: from their folder, two below the root."""
    return PROJECT_DIR + UP + path


def normal_output(folder_name):
    """Where a Normal build goes, by platform: build\\ide\\<the IDE's folder>\\<platform>\\, so that the IDEs' builds
    don't mix."""
    return f"build\\ide\\{folder_name}\\$(Platform)\\"


def item_kind(path):
    lower = path.lower()
    if lower.endswith(SOURCE):
        return "ClCompile"
    if lower.endswith(HEADER):
        return "ClInclude"
    if lower.endswith(".rc"):
        return "ResourceCompile"
    return "None"


def condition(configuration, platform):
    return f"Condition=\"'$(Configuration)|$(Platform)'=='{configuration}|{platform}'\""


def vcxproj(project, folder_name):
    """Visual Studio 2010's project. gtasa has Matching too, a Makefile configuration with its NMake properties."""
    project_guid = guid(f"ide/{folder_name}/{project.name}.vcxproj")
    version = ' ToolsVersion="4.0"'
    configurations = CONFIGURATIONS if project.name == NAME else [(NORMAL, p) for p in PLATFORMS[NORMAL]]
    out = ['<?xml version="1.0" encoding="utf-8"?>',
           f'<Project DefaultTargets="Build"{version} xmlns="http://schemas.microsoft.com/developer/msbuild/2003">',
           '  <ItemGroup Label="ProjectConfigurations">']
    for c, p in configurations:
        out += [f'    <ProjectConfiguration Include="{c}|{p}">', f"      <Configuration>{c}</Configuration>",
                f"      <Platform>{p}</Platform>", "    </ProjectConfiguration>"]
    out += ["  </ItemGroup>", '  <PropertyGroup Label="Globals">', f"    <ProjectGuid>{project_guid}</ProjectGuid>",
            f"    <RootNamespace>{project.name}</RootNamespace>"]
    out += ["  </PropertyGroup>", '  <Import Project="$(VCTargetsPath)\\Microsoft.Cpp.Default.props" />']
    for c, p in configurations:
        kind = "Makefile" if c == MATCHING else project.kind
        out += [f"  <PropertyGroup {condition(c, p)} Label=\"Configuration\">",
                f"    <ConfigurationType>{kind}</ConfigurationType>", "    <UseDebugLibraries>false</UseDebugLibraries>"]
        if c == NORMAL:
            out.append("    <CharacterSet>NotSet</CharacterSet>")
        out.append("  </PropertyGroup>")
    out += ['  <Import Project="$(VCTargetsPath)\\Microsoft.Cpp.props" />', '  <ImportGroup Label="ExtensionSettings">',
            "  </ImportGroup>", '  <PropertyGroup Label="UserMacros" />']
    if project.kind == "Application":
        out += ["  <PropertyGroup>", f"    <DXSDK_DIR Condition=\"'$(DXSDK_DIR)'==''\">{escape(DXSDK_DIR_DEFAULT)}</DXSDK_DIR>",
                "  </PropertyGroup>"]
    for c, p in configurations:
        out.append(f"  <PropertyGroup {condition(c, p)}>")
        if c == MATCHING:
            includes = ";".join(from_project(path) for path in INCLUDES)
            properties = [
                ("OutDir", from_project("build\\")),
                ("IntDir", from_project(f"build\\ide\\{folder_name}\\$(Configuration)\\")),
                # matching.targets' Build runs every time: it checks each step's inputs itself
                ("DisableFastUpToDateCheck", "true"),
            ] + [
                ("NMakeOutput", from_project(MATCHING_OUTPUT)),
                ("NMakePreprocessorDefinitions", ";".join(MATCHING_DEFINES)),
                ("NMakeIncludeSearchPath", includes),
                ("NMakeForcedIncludes", from_project(FORCED_INCLUDE)),
                # IntelliSense's system headers: VS.NET 2002's and the SDKs' from deps/, not the installed Visual
                # Studio's
                ("IncludePath", includes),
                ("LocalDebuggerCommand", from_project(MATCHING_OUTPUT)),
            ]
        else:
            output = normal_output(folder_name)
            properties = [
                ("OutDir", from_project(output)),
                ("IntDir", from_project(output + project.name + "\\")),
                # after the IDE's own: NORMAL_AFTER
                ("IncludePath", "$(IncludePath);" + ";".join(from_project(path) for path in NORMAL_AFTER)),
            ]
            if project.kind == "Application":
                properties += [("TargetName", "gta_sa"), ("LinkIncremental", "false")]
                if p == "x64":
                    properties.append(("LibraryPath", VS2010_X64_LIBRARY_PATH))
        if project.kind == "Application":
            properties += [("LocalDebuggerWorkingDirectory", from_project(GAME)),
                           ("DebuggerFlavor", "WindowsLocalDebugger")]
        out += [f"    <{key}>{escape(value)}</{key}>" for key, value in properties]
        out.append("  </PropertyGroup>")
    for p in PLATFORMS[NORMAL]:
        out += [f"  <ItemDefinitionGroup {condition(NORMAL, p)}>", "    <ClCompile>"]
        options = ["/J"] if project.settings.get("DefaultCharIsUnsigned") else []
        settings = [
            ("AdditionalIncludeDirectories",
             ";".join(from_project(path) for path in project.includes) + ";%(AdditionalIncludeDirectories)"),
            ("PreprocessorDefinitions",
             ";".join(PLATFORM_DEFINES[p] + NORMAL_DEFINES + project.defines) + ";%(PreprocessorDefinitions)"),
            ("Optimization", "MaxSpeed"),
            ("WarningLevel", "Level1"),
            ("RuntimeLibrary", "MultiThreaded"),
            ("DebugInformationFormat", "ProgramDatabase"),
            ("MultiProcessorCompilation", "true"),
            ("PrecompiledHeader", "NotUsing"),
        ]
        if project.settings.get("CompileAs"):
            settings.append(("CompileAs", project.settings["CompileAs"]))
        if project.settings.get("ForcedIncludeFiles"):
            settings.append(("ForcedIncludeFiles", from_project(project.settings["ForcedIncludeFiles"])))
        if options:
            settings.append(("AdditionalOptions", " ".join(options) + " %(AdditionalOptions)"))
        out += [f"      <{key}>{escape(value)}</{key}>" for key, value in settings]
        out.append("    </ClCompile>")
        if project.kind == "Application":
            libs = libraries_of(p)
            folders = PLATFORM_LIBRARY_FOLDERS[p]
            link = [("SubSystem", "Windows"), ("GenerateDebugInformation", "true"),
                    ("AdditionalDependencies", ";".join(libs) + ";%(AdditionalDependencies)"),
                    ("AdditionalLibraryDirectories",
                     ";".join(from_project(path) for path in folders) + ";%(AdditionalLibraryDirectories)"),
                    ("DelayLoadDLLs", ";".join(delay_loaded(p)) + ";%(DelayLoadDLLs)")]
            if p == "Win32":
                # DirectX 9.0b's, EAX's and QuickTime's libraries have no safe exception handler tables
                link.append(("ImageHasSafeExceptionHandlers", "false"))
            out += ["    <Link>"] + [f"      <{key}>{escape(value)}</{key}>" for key, value in link] + ["    </Link>",
                    "    <ResourceCompile>",
                    # the device selection dialog of the non-matching builds (#4686)
                    "      <PreprocessorDefinitions>NONMATCHING;%(PreprocessorDefinitions)</PreprocessorDefinitions>",
                    "    </ResourceCompile>"]
        out.append("  </ItemDefinitionGroup>")
    by_kind = collections.OrderedDict()
    for path in project.sources + project.headers:
        by_kind.setdefault(item_kind(path), []).append(path)
    for kind in ("ClCompile", "ResourceCompile", "ClInclude", "None"):
        if kind not in by_kind:
            continue
        out.append("  <ItemGroup>")
        for path in by_kind[kind]:
            settings = project.per_file.get(path)
            if not settings:
                out.append(f"    <{kind} Include={attr(UP + path)} />")
                continue
            out.append(f"    <{kind} Include={attr(UP + path)}>")
            for key, value in settings.items():
                if key == "ObjectFileName":
                    out.append(f"      <{key}>$(IntDir){escape(value)}</{key}>")
                elif "|" in key:
                    key, platform = key.split("|")
                    out.append(f"      <{key} Condition=\"'$(Platform)'=='{platform}'\">{escape(value)}</{key}>")
                else:
                    out.append(f"      <{key}>{escape(value)}</{key}>")
            out.append(f"    </{kind}>")
        out.append("  </ItemGroup>")
    if project.references:
        # Normal only: Matching's Makefile builds nothing of theirs
        out.append(f"  <ItemGroup Condition=\"'$(Configuration)'=='{NORMAL}'\">")
        for name in project.references:
            out += [f"    <ProjectReference Include=\"{name}.vcxproj\">",
                    f"      <Project>{guid(f'ide/{folder_name}/{name}.vcxproj')}</Project>",
                    "    </ProjectReference>"]
        out.append("  </ItemGroup>")
    out.append('  <Import Project="$(VCTargetsPath)\\Microsoft.Cpp.targets" />')
    if project.name == NAME:
        # Matching's Build, Rebuild and Clean: the original's tools run by MSBuild itself (TARGETS, #4821), after the C++
        # targets so that they replace the Makefile project's; one file for vs2010's and vs2025's, as MSBuild 4.0 runs it
        out.append(f'  <Import Project="..\\{TARGETS}" Condition="\'$(Configuration)\'==\'{MATCHING}\'" />')
    out += ['  <ImportGroup Label="ExtensionTargets">', "  </ImportGroup>", "</Project>", ""]
    # MSBuild always has its reserved property, where $(ProjectDir) is one of the C++ targets'
    return "\r\n".join(out).replace(PROJECT_DIR, MSBUILD_PROJECT_DIR), project_guid


def filters(project, folder_name):
    """The .vcxproj.filters: a filter per folder, each file in its folder's."""
    paths = project.sources + project.headers
    folders = set()
    for path in paths:
        parts = path.split("\\")[:-1]
        for i in range(1, len(parts) + 1):
            folders.add("\\".join(parts[:i]))
    out = ['<?xml version="1.0" encoding="utf-8"?>',
           '<Project ToolsVersion="4.0" xmlns="http://schemas.microsoft.com/developer/msbuild/2003">', "  <ItemGroup>"]
    for name in sorted(folders, key=lambda name: (name.lower(), name)):
        out += [f"    <Filter Include={attr(name)}>",
                f"      <UniqueIdentifier>{guid(f'ide/{folder_name}/filter/{name}')}</UniqueIdentifier>", "    </Filter>"]
    out.append("  </ItemGroup>")
    by_kind = collections.OrderedDict()
    for path in paths:
        by_kind.setdefault(item_kind(path), []).append(path)
    for kind in ("ClCompile", "ResourceCompile", "ClInclude", "None"):
        if kind in by_kind:
            out.append("  <ItemGroup>")
            for path in by_kind[kind]:
                out += [f"    <{kind} Include={attr(UP + path)}>",
                        f"      <Filter>{escape(path.rsplit(BACKSLASH, 1)[0])}</Filter>", f"    </{kind}>"]
            out.append("  </ItemGroup>")
    out += ["</Project>", ""]
    return "\r\n".join(out)


def solution(version, projects, extension, matching=(NAME,), configurations=CONFIGURATIONS):
    """A solution of the projects (gtasa first). version: (format, the comment line, and the lines after it).
    Matching builds the projects named in matching (gtasa alone but in vs2005); the others are in it in their
    Normal|Win32, not built. configurations: the solution's, vs2005's being Win32's alone."""
    form, comment, extra = version
    lines = ["", f"Microsoft Visual Studio Solution File, Format Version {form}", comment, *extra]
    guids = {name: project_guid for name, project_guid, _ in projects}
    for name, project_guid, dependencies in projects:
        lines.append(f'Project("{VC_PROJECT}") = "{name}", "{name}.{extension}", "{project_guid}"')
        if dependencies:
            lines.append("\tProjectSection(ProjectDependencies) = postProject")
            lines += [f"\t\t{guids[dependency]} = {guids[dependency]}" for dependency in dependencies]
            lines.append("\tEndProjectSection")
        lines.append("EndProject")
    lines += ["Global", "\tGlobalSection(SolutionConfigurationPlatforms) = preSolution"]
    lines += [f"\t\t{c}|{p} = {c}|{p}" for c, p in configurations]
    lines += ["\tEndGlobalSection", "\tGlobalSection(ProjectConfigurationPlatforms) = postSolution"]
    for name, project_guid, _ in projects:
        for c, p in configurations:
            if name in matching or c == NORMAL:
                lines += [f"\t\t{project_guid}.{c}|{p}.ActiveCfg = {c}|{p}", f"\t\t{project_guid}.{c}|{p}.Build.0 = {c}|{p}"]
            else:
                lines.append(f"\t\t{project_guid}.{c}|{p}.ActiveCfg = {NORMAL}|{p}")
    lines += ["\tEndGlobalSection", "\tGlobalSection(SolutionProperties) = preSolution", "\t\tHideSolutionNode = FALSE",
              "\tEndGlobalSection", "EndGlobal", ""]
    return "﻿" + "\r\n".join(lines)


def ordered(projects):
    """gtasa first in a solution, the libraries after it: Visual Studio starts the first project."""
    return [projects[-1]] + projects[:-1]


# Visual Studio 2005's tool settings' values: VCConfigurationType, the machine, cl's /Zi
VS2005_KINDS = {"Application": "1", "StaticLibrary": "4", "Utility": "10"}
VS2005_MACHINE = "1"
# vs2005's platforms: Win32 alone (the user, 2026-12-03, #4900). VC++ 2005 Express, the edition that can still be had,
# has no x64 compiler, and the editions that have one (Standard and up) aren't available
VS2005_PLATFORMS = ["Win32"]
VS2005_CONFIGURATIONS = [(c, p) for c, p in CONFIGURATIONS if p in VS2005_PLATFORMS]
# VS2005's own headers: with /X (IgnoreStandardIncludePath) the folders are all named, so that NORMAL_AFTER's come after
# them as an IncludePath puts them in the .vcxproj projects
VS2005_SYSTEM_INCLUDES = [r"$(VCInstallDir)include", r"$(VCInstallDir)PlatformSDK\include"]
# what VC8 hasn't got of the C99 headers the sources include (<stdint.h>), after VC8's own (#4839)
VS2005_PORT_INCLUDES = [r"port\windows\vc8"]
# and of the language (C++11's static_assert), forced in ahead of the game's own forced include
VS2005_PORT_FORCED = [r"port\windows\vc8\vc8.h"]
# VC8's own spellings of NORMAL_DEFINES' _CRT_SECURE_NO_WARNINGS and _CRT_NONSTDC_NO_WARNINGS, which only VS2005 SP1's
# headers and later read: without them VC8 warns C4996 at every strcpy, sprintf and stricmp
VS2005_DEFINES = ["_CRT_SECURE_NO_DEPRECATE", "_CRT_NONSTDC_NO_DEPRECATE"]


def vcproj(project, folder_name="vs2005"):
    """Visual Studio 2005's project (format 8.00): Normal's are native, an application or a static library, Win32 only
    (VS2005_PLATFORMS); a project with a part of Matching (project.matching, vs2005_matching) has it as a Utility configuration
    (ConfigurationType 10): its files' custom build steps, the project's and its build events."""
    project_guid = guid(f"ide/{folder_name}/{project.name}.vcproj")
    configurations = VS2005_CONFIGURATIONS if project.matching else [(NORMAL, p) for p in VS2005_PLATFORMS]
    keyword = "Win32Proj"
    out = ['<?xml version="1.0" encoding="Windows-1252"?>', "<VisualStudioProject", '\tProjectType="Visual C++"',
           '\tVersion="8.00"', f'\tName="{project.name}"', f'\tProjectGUID="{project_guid}"',
           f'\tRootNamespace="{project.name}"', f'\tKeyword="{keyword}"', "\t>", "\t<Platforms>"]
    for p in VS2005_PLATFORMS:
        out += ["\t\t<Platform", f'\t\t\tName="{p}"', "\t\t/>"]
    out += ["\t</Platforms>", "\t<ToolFiles>", "\t</ToolFiles>", "\t<Configurations>"]

    def tool(name, settings, depth=3):
        tabs = "\t" * depth
        lines = [f"{tabs}<Tool", f'{tabs}\tName="{name}"']
        lines += [f"{tabs}\t{key}={attr(value)}" for key, value in settings]
        return lines + [f"{tabs}/>"]

    for c, p in configurations:
        if c == MATCHING:
            matching = project.matching
            folder = [("OutputDirectory", from_project("build")),
                      ("IntermediateDirectory",
                       from_project(f"build\\ide\\{folder_name}\\$(ConfigurationName)\\{project.name}")),
                      ("ConfigurationType", VS2005_KINDS["Utility"])]
            description, folders = matching["pre"]
            tools = tool("VCPreBuildEventTool", [("Description", description),
                                                 ("CommandLine", vs2002_folders(folders))])
            tools += tool("VCCustomBuildTool", []) + tool("VCMIDLTool", [])
            post = []
            if matching.get("post"):
                description, lines = matching["post"]
                post = [("Description", description), ("CommandLine", vs2002_steps(lines))]
            tools += tool("VCPostBuildEventTool", post)
        else:
            output = from_project(normal_output(folder_name).replace("$(Platform)", "$(PlatformName)"))
            folder = [("OutputDirectory", output.rstrip(BACKSLASH)),
                      ("IntermediateDirectory", output + project.name),
                      ("ConfigurationType", VS2005_KINDS[project.kind]), ("CharacterSet", "0")]
            includes = ([from_project(path) for path in project.includes] + VS2005_SYSTEM_INCLUDES
                        + [from_project(path) for path in VS2005_PORT_INCLUDES + NORMAL_AFTER])
            compiler = [
                ("Optimization", "2"),
                ("AdditionalIncludeDirectories", ";".join(includes)),
                ("IgnoreStandardIncludePath", "true"),
                ("PreprocessorDefinitions",
                 ";".join(PLATFORM_DEFINES[p] + NORMAL_DEFINES + VS2005_DEFINES + project.defines)),
                ("RuntimeLibrary", "0"),
                ("UsePrecompiledHeader", "0"),
                ("WarningLevel", "1"),
                ("DebugInformationFormat", "3"),
            ]
            if project.settings.get("DefaultCharIsUnsigned"):
                compiler.append(("DefaultCharIsUnsigned", "true"))
            if project.settings.get("CompileAs"):
                compiler.append(("CompileAs", "2"))
            if project.settings.get("ForcedIncludeFiles"):
                forced = VS2005_PORT_FORCED + [project.settings["ForcedIncludeFiles"]]
                compiler.append(("ForcedIncludeFiles", ";".join(from_project(path) for path in forced)))
            tools = tool("VCCLCompilerTool", compiler)
            if project.kind == "Application":
                # the solution's libraries by name from $(OutDir), where they're built: VCBuild 8 doesn't link a
                # solution dependency's library as the IDE does (#4839), and LINK takes a library once
                libs = [f"{name}.lib" for name in project.references] + libraries_of(p)
                folders = PLATFORM_LIBRARY_FOLDERS[p]
                tools += tool("VCResourceCompilerTool", [("PreprocessorDefinitions", "NONMATCHING")])
                tools += tool("VCLinkerTool", [
                    ("AdditionalDependencies", " ".join(libs)),
                    ("OutputFile", "$(OutDir)\\gta_sa.exe"),
                    ("LinkIncremental", "1"),
                    ("AdditionalLibraryDirectories", ";".join(["$(OutDir)"] + [from_project(path) for path in folders])),
                    ("DelayLoadDLLs", ";".join(delay_loaded(p))),
                    # no manifest: the C runtime is static (/MT), so the exe has no side-by-side assembly to name, and
                    # the extracted Express's mt.exe crashes (#4839)
                    ("GenerateManifest", "false"),
                    ("GenerateDebugInformation", "true"),
                    ("SubSystem", "2"),
                    ("TargetMachine", VS2005_MACHINE),
                ])
                tools += tool("VCDebuggerTool", [])
            else:
                tools += tool("VCLibrarianTool", [])
        out += ["\t\t<Configuration", f'\t\t\tName="{c}|{p}"'] + [f"\t\t\t{key}={attr(value)}" for key, value in folder]
        out += ["\t\t\t>"] + tools + ["\t\t</Configuration>"]
    out += ["\t</Configurations>", "\t<References>", "\t</References>", "\t<Files>"]

    def file_settings(path, tabs):
        lines = []
        if project.matching and path in project.matching["steps"]:
            description, commands, outputs, dependencies = project.matching["steps"][path]
            step = [("Description", description), ("CommandLine", vs2002_steps(commands))]
            if dependencies:
                step.append(("AdditionalDependencies", ";".join(dependencies)))
            lines += [f"{tabs}<FileConfiguration", f'{tabs}\tName="{MATCHING}|Win32"', f"{tabs}\t>"]
            lines += tool("VCCustomBuildTool", step + [("Outputs", ";".join(outputs))], len(tabs) + 1)
            lines.append(f"{tabs}</FileConfiguration>")
        settings = project.per_file.get(path)
        if not settings:
            return lines
        for p in VS2005_PLATFORMS:
            here, excluded = [], False
            for key, value in settings.items():
                if key == "ObjectFileName":
                    here.append(("ObjectFile", "$(IntDir)\\" + value))
                elif key == "ForcedIncludeFiles":
                    # a file's list setting adds to the project's unless it's $(NoInherit)
                    here.append(("ForcedIncludeFiles", "$(NoInherit)"))
                elif key == "ExcludedFromBuild|" + p:
                    excluded = True
            if here or excluded:
                lines += [f"{tabs}<FileConfiguration", f'{tabs}\tName="{NORMAL}|{p}"']
                if excluded:
                    lines.append(f'{tabs}\tExcludedFromBuild="true"')
                lines.append(f"{tabs}\t>")
                lines += tool("VCCLCompilerTool", here, len(tabs) + 1)
                lines.append(f"{tabs}</FileConfiguration>")
        return lines

    def folder_of(prefix, depth, items):
        # items: paths below prefix, as lists of their parts
        here = [parts for parts in items if len(parts) == 1]
        below = {}
        for parts in items:
            if len(parts) > 1:
                below.setdefault(parts[0], []).append(parts[1:])
        tabs = "\t" * depth
        for name in sorted(below, key=lambda name: (name.lower(), name)):
            out.extend([f"{tabs}<Filter", f"{tabs}\tName={attr(name)}", f"{tabs}\t>"])
            folder_of(prefix + name + "\\", depth + 1, below[name])
            out.append(f"{tabs}</Filter>")
        for parts in here:
            path = prefix + parts[0]
            out.extend([f"{tabs}<File", f"{tabs}\tRelativePath={attr(UP + path)}", f"{tabs}\t>"])
            out.extend(file_settings(path, tabs + "\t"))
            out.append(f"{tabs}</File>")

    extra = project.matching["extra"] if project.matching else []
    folder_of("", 2, [path.split("\\") for path in sorted(project.sources + project.headers + extra,
                                                          key=lambda path: (path.lower(), path))])
    out += ["\t</Files>", "\t<Globals>", "\t</Globals>", "</VisualStudioProject>", ""]
    return "\r\n".join(out), project_guid

# VS.NET 2002's native solution (ide/vs2002/, #3739, #4821): formats 7.00, as its own samples and wizards in
# deps/vsnet2002's installer write them (no byte-order mark, `encoding = "Windows-1252"`, an element's `>` or `/>` on
# its last attribute's line, ConfigName.N and ProjectDependencies in the solution)
VS2002 = "vs2002"
# where VS.NET 2002's own intermediates go, below build/: the patcher, capstone.lib and the SecuROM pass. The objects
# LINK and LIB take go where link/'s response files name them (build\src, build\obj, build\rsrc, build\link7\...),
# and the precompiled headers to build\pch, each a custom build step's output, as matching.targets writes them
VS2002_OUTPUTS = {MATCHING: r"build\ide\vs2002\Matching"}
# the solution's one configuration (#3739, #4839, #4821): the original's IDE building the matching exe. Custom build
# steps run deps\vc7's cl 13 on the game and libjpeg (build.py's command lines, not the compiler tool's: #4839) and
# what VS.NET 2002 can't take as its compiler (VC6 for RenderWare, libpng and zlib; ML; RC), LIB makes RenderWare's
# archives from link/lib/'s response files and LINK 7.0 links link/gta_sa.rsp, each a custom build step on its response
# file (response_steps), run in build\link7, where the response files' paths are from; then the patcher (the postlink
# project) and the SecuROM pass (the securom project, linking the capstone project's library) as gtasa's post-build
# event. No Python: no link7.py, ide.py, build.py or securom.py. The link isn't
# a VCLinkerTool: VS.NET 2002 gives LINK its options in a response file of its own, LINK 7.0 reads no response file
# named in another (LNK1181), and the paths of link/gta_sa.rsp are from build\link7, not the project's folder. VS.NET
# 2002 has no Normal: its cl 13 can't compile the ports' forms (no <intrin.h>), and without them RenderWare's three .asm
# files want ML as a custom build step
VS2002_CONFIGURATIONS = [MATCHING]
# its projects, in the solution's order: gtasa (the link) depends on the others, securom on capstone
VS2002_PROJECTS = ("gtasa", "game", "libjpeg", "renderware", "postlink", "capstone", "securom")
# the compact exe's patcher (tools/postlink/postlink.c, #4822), an exe VS.NET 2002 builds with its own cl 13 into
# VS2002_OUTPUTS, where gtasa's post-build event runs it
PATCHER_SOURCE = r"tools\postlink\postlink.c"
# the SecuROM pass (tools/securom/securom.c) and capstone's C library it links (postlink.py's SECUROM_* and CAPSTONE_*),
# built the same way
SECUROM_SOURCE = postlink.SECUROM_SOURCE
# postlink.securom_commands' tools as matching_steps names them
SECUROM_TOOLS = {"CL.EXE": "$(GtasaCl7)", "LIB.EXE": "$(GtasaLib)", "LINK.EXE": "$(GtasaLink)"}
# deps/'s VS.NET 2002 tools the custom build steps run, VS.NET 2002's own versions (ML 7, RC 5, LIB and LINK 7.0),
# by their path so that the installed Visual Studio's directories don't decide which
VC7_ML, VC7_RC, VC7_LIB, VC7_LINK = (rf"deps\vc7\BIN\{tool}.EXE" for tool in ("ML", "RC", "LIB", "LINK"))
# the import libraries' folders LINK and LIB look in (vc7.env()'s LIB)
VC7_LIB_PATH = [r"deps\vc7\LIB", r"deps\vc7\PLATFORMSDK\lib"]
# what the game's resources are, which gtasa compiles with RC (the exe's, not the game library's)
RESOURCES = (".rc", ".ico")
# the projects' folder from the root and back, for the settings VS.NET 2002 gives cl, which it runs in the project's
# folder
FROM_VS2002 = UP
# the headers build.py's cl reads, in its order: build.INCLUDES by /I, then vc7.env()'s INCLUDE (the steps' INCLUDE, or
# /X and /I for renderware's VC6), so the DirectX 9 SDK's stay last
VS2002_INCLUDES = [r"src", r"deps\rw36\RW36\Graphics\rwsdk\include\d3d9", r"deps\oggvorbis-win32sdk-1.0.1\include",
                   r"deps\vc7\INCLUDE", r"deps\vc7\PLATFORMSDK\Include", r"deps\dx90bsdk\sdk\Include"]
# the precompiled header as build.py makes it (pch_flags): /Yc with no name of a unit that stops at #pragma hdrstop
# right after the forced include, and /FI and /Yu of it in every other game file. C++'s unit is event.cpp, the game's
# "Create Precompiled Header" file (build.PCH_CREATOR); C's is one this writes (build.PCH_UNIT's), as a C file can't
# use C++'s
PCH_THROUGH = "Game/precompiled.h"
PCH_CREATOR = ("src\\Game\\win\\event.cpp", "gtasa.pch")
PCH_UNITS = {".c": ("precompiled_c.c", "gtasa_c.pch")}
# the other precompiled headers (#3751, #4475...), each made by a unit of ide/pch/ the canonical project has
# (PrecompiledHeader Create, forcing its header in), and used by the units whose PrecompiledHeaderFile names it:
# {header's name: (its through name, (its unit's name, its .pch))}, from tools/project.py
SECOND_PCHS = {}
for _creator in build._creators().values():
    if _creator.path.startswith("ide/pch/") and _creator.path.endswith(".cpp"):
        SECOND_PCHS[os.path.basename(_creator.forced)] = (
            _creator.forced, (os.path.basename(_creator.path),
                              "gtasa" + os.path.basename(_creator.forced)[len("precompiled"):-2] + ".pch"))
# where the creators are: checked in, kept by hand with the canonical projects (#4817)
PCH_FOLDER = "ide\\pch"
VC6_CL = r"deps\vc6\BIN\CL.EXE"


def element(out, depth, tag, attributes, children=None, close=False):
    """A 7.00 element: its attributes a line each, `>` or `/>` on the last one's line. children: a function writing
    them at depth + 1, or None for an empty element (`/>`, or `>` and its end tag if close)."""
    tabs = "\t" * depth
    out.append(f"{tabs}<{tag}")
    lines = [f"{tabs}\t{key}={attr(value)}" for key, value in attributes]
    end = "/>" if children is None and not close else ">"
    if lines:
        lines[-1] += end
        out.extend(lines)
    else:
        out[-1] += end
    if children is not None:
        children(depth + 1)
    if children is not None or close:
        out.append(f"{tabs}</{tag}>")


def vs2002_project(name, project_guid, keyword, configurations, files, depth_of_files=2):
    """A 7.00 .vcproj. configurations: (name, its attributes, its tools as (name, attributes)); files: the Files
    element's writer."""
    out = ['<?xml version="1.0" encoding = "Windows-1252"?>']

    def top(depth):
        def platforms(d):
            element(out, d, "Platform", [("Name", "Win32")])

        element(out, depth, "Platforms", [], platforms)

        def configs(d):
            for configuration, attributes, tools in configurations:
                def these(dd, tools=tools):
                    for tool, settings in tools:
                        element(out, dd, "Tool", [("Name", tool)] + settings)

                element(out, d, "Configuration", [("Name", f"{configuration}|Win32")] + attributes, these)

        element(out, depth, "Configurations", [], configs)
        element(out, depth, "Files", [], lambda d: files(out, d))
        element(out, depth, "Globals", [], close=True)

    element(out, 0, "VisualStudioProject", [("ProjectType", "Visual C++"), ("Version", "7.00"), ("Name", name),
                                             ("ProjectGUID", project_guid), ("Keyword", keyword)], top)
    out.append("")
    return "\r\n".join(out)


def filtered(paths, prefix, per_file, configurations):
    """A writer (out, depth) of the Files element's filters, a folder each below prefix, and each file with what
    per_file(path, configuration) gives it in each of the configurations: a list of FileConfiguration elements as
    (attributes, tools)."""
    def folder(out, depth, here_prefix, items):
        here = [parts for parts in items if len(parts) == 1]
        below = {}
        for parts in items:
            if len(parts) > 1:
                below.setdefault(parts[0], []).append(parts[1:])
        for name in sorted(below, key=lambda name: (name.lower(), name)):
            element(out, depth, "Filter", [("Name", name)],
                    lambda d, name=name: folder(out, d, here_prefix + name + "\\", below[name]))
        for parts in here:
            file_element(out, depth, here_prefix + parts[0], per_file, configurations)

    return lambda out, depth: folder(out, depth, prefix, [path[len(prefix):].split("\\") for path in paths])


def file_element(out, depth, path, per_file, configurations):
    """A File element of a 7.00 .vcproj, with what per_file(path, configuration) gives it in each configuration."""
    def file_configurations(d):
        for configuration in configurations:
            for attributes, tools in per_file(path, configuration):
                def these(dd, tools=tools):
                    for tool, settings in tools:
                        element(out, dd, "Tool", [("Name", tool)] + settings)

                element(out, d, "FileConfiguration", [("Name", f"{configuration}|Win32")] + attributes, these)

    element(out, depth, "File", [("RelativePath", relative_vs2002(path))], file_configurations, close=True)


def relative_vs2002(path):
    """A path of the repository from ide/vs2002/ (ide/pch/'s units by ..\\pch\\)."""
    if path.startswith("ide\\"):
        return os.path.relpath(path.replace(BACKSLASH, "/"), "ide/vs2002").replace("/", BACKSLASH)
    return FROM_VS2002 + path


def stem(path):
    """build.py's name for a file's object: its path from the root with underscores (compile_key)."""
    return path.replace("\\", "_").rsplit(".", 1)[0]


def library_flags(name):
    """A library's cl switches as its canonical project has them (libsource.matching), include folders from the root."""
    settings = libsource.matching(name)
    return ([flag for flag in settings.flags if not flag.startswith("/I")]
            + ["/I" + os.path.relpath(folder, ROOT).replace(os.sep, BACKSLASH) for folder in settings.includes])


def vs2002_steps(lines):
    """A custom build step's or build event's command lines, as VS.NET 2002 runs them: a batch file of its own, each
    line a command, stopping at the first that fails."""
    out = []
    for line in lines:
        out.append(line)
        if not line.startswith(("cd ", "set ", "if ", "where ")):
            out.append("if errorlevel 1 exit 1")
    return "\r\n".join(out)


def vs2002_folders(folders):
    """A pre-build event making the folders (from the root) that a project's outputs go to: cl, ML, RC and LIB don't."""
    return vs2002_steps(f'if not exist "{from_project(f)}" mkdir "{from_project(f)}"' for f in folders)


def lib_path_line():
    """The line of a step setting LIB to deps/'s import libraries' folders (vc7.env()'s LIB), for LIB and LINK."""
    return f'set "LIB={from_project(VC7_LIB_PATH[0])};{from_project(VC7_LIB_PATH[1])}"'


def archive_commands(response, out):
    """LIB's lines for one archive (out) of its response file, in build\\link7: the archive deleted first (LIB would
    add to it)."""
    here = out[len(LINK_FOLDER) + 1:]
    return [f'if exist "{here}" del "{here}"', f'"{from_project(VC7_LIB)}" @"{from_project(response)}"']


def response_steps(steps):
    """LIB and LINK as custom build steps on link/'s response files, vs2002's and vs2005's (#4821): a step on each
    link/lib/*.rsp making its archive and one on link/gta_sa.rsp linking build\\link7\\gta_sa.exe, each run in
    build\\link7 (the response files' paths are from there) with deps/'s LIB folders: [(response, tool, lines, outputs,
    inputs)], paths from the root. A file's step and not the project's: VCBuild 8 never runs a Utility configuration's
    project-level custom build step (lk13, #4880), and VS.NET 2002's build engine, its ancestor, most likely doesn't
    either."""
    here = [f'cd /d "{from_project(LINK_FOLDER)}"', lib_path_line()]
    out = [(response, "LIB", here + archive_commands(response, archive), [archive], inputs)
           for response, archive, inputs in steps["archives"]]
    response = r"link\gta_sa.rsp"
    # LINK's outputs: the exe, its map and the PDB the response file names (/OUT, /MAP and /PDB, from build\link7)
    named = {}
    with open(os.path.join(ROOT, *response.split(BACKSLASH)), encoding="ascii") as f:
        for line in f:
            for switch in ("/OUT:", "/MAP:", "/PDB:"):
                if line.upper().startswith(switch):
                    named[switch] = line.strip()[len(switch):].strip('"')
    if len(named) != 3:
        sys.exit(f"{response} doesn't name LINK's /OUT, /MAP and /PDB, which its custom build step has as outputs")
    out.append((response, "LINK 7.0", here + [f'"{from_project(VC7_LINK)}" @"{from_project(response)}"'],
                [f"{LINK_FOLDER}\\{named[s]}" for s in ("/OUT:", "/MAP:", "/PDB:")], steps["link"]))
    return out


def securom_pass(securom):
    """The SecuROM pass's command, in the root (securom: its exe, from the root): over the patcher's output, in place,
    held to link\\gta_sa.sha256."""
    return f"{securom} {LINK_FOLDER}\\gta_sa_compact.exe {LINK_FOLDER}\\gta_sa.map . --objects build\\src"


def securom_build():
    """postlink.securom_commands as matching_steps' commands ($(GtasaCl7), $(GtasaLib), $(GtasaLink)), in the root."""
    return [f"{SECUROM_TOOLS[tool]} {' '.join(args)}" for tool, args in postlink.securom_commands()]


def compact_passes(patcher, securom):
    """The post-build event's lines, in the root: LINK's exe copied as the normal exe, the patcher's passes and the
    SecuROM pass (patcher and securom: their exes, from the root), the compact exe copied as build\\gta_sa.exe."""
    return [f'cd /d "{PROJECT_DIR}{UP[:-1]}"',
            f"copy /y {LINK_FOLDER}\\gta_sa.exe build\\gta_sa_normal.exe",
            f"{patcher} {LINK_FOLDER}\\gta_sa.exe {LINK_FOLDER}\\gta_sa_compact.exe tools\\postlink",
            securom_pass(securom),
            f"copy /y {LINK_FOLDER}\\gta_sa_compact.exe build\\gta_sa.exe"]


def vs2002(paths):
    """ide/vs2002/: the solution and its seven projects, the matching build as VS.NET 2002 builds it (VS2002_CONFIGURATIONS):
    game and libjpeg compiled by deps\vc7's cl 13, RenderWare's, libpng's and zlib's files by VC6 and the .asm
    files by ML as custom build steps, LIB's archives, LINK's link, the patcher and the SecuROM pass (capstone's library
    and the securom exe, VS.NET 2002's own cl 13 and LINK). What each step
    runs and where its output goes is matching_steps', so it's matching.targets' build too."""
    written = {}
    steps = matching_steps(paths)
    # each source's object, as link/'s response files name it, from the root
    objects = {source: obj for source, obj, _ in steps["pchs"].values() if obj.startswith("build\\src\\")}
    objects.update((source, obj) for source, obj, _, _ in steps["units"])
    objects.update((source, obj) for source, obj, _ in steps["asm"])
    vc6_units = {source for source, _, command, _ in steps["units"] if command.startswith("$(GtasaCl6)")}
    game_paths = [p for p in paths if p.startswith("src\\") and not p.startswith("src\\RenderWare\\")
                  and not p.lower().endswith(RESOURCES)]
    stray = sorted(p for p in game_paths if p in vc6_units or p.lower().endswith(".asm"))
    if stray:
        sys.exit(f"ide/vs2002's game project compiles with deps\\vc7's cl 13 only: {', '.join(stray)}")
    rw_paths = [p for p in paths if p.startswith("src\\RenderWare\\")]
    guids = {name: guid(f"ide/vs2002/{name}.vcproj") for name in VS2002_PROJECTS}
    compiles = list(VS2002_OUTPUTS)
    include_path = 'set "INCLUDE=' + ";".join(from_project(p) for p in VS2002_INCLUDES[3:]) + '"'

    def output(configuration):
        return FROM_VS2002 + VS2002_OUTPUTS[configuration]

    def no_tools():
        return [("VCPostBuildEventTool", []), ("VCPreBuildEventTool", []), ("VCPreLinkEventTool", []),
                ("VCResourceCompilerTool", [])]

    def custom(description, lines, outputs, dependencies=()):
        settings = [("Description", description), ("CommandLine", vs2002_steps(lines))]
        if dependencies:
            settings.append(("AdditionalDependencies", ";".join(dependencies)))
        return [([], [("VCCustomBuildTool", settings + [("Outputs", ";".join(outputs))])])]

    def assembled(path, configuration):
        obj = FROM_VS2002 + objects[path]
        return custom(f"ML {path.rsplit(BACKSLASH, 1)[1]}",
                      [f'"{FROM_VS2002}{VC7_ML}" /nologo /c /coff /Cp /Fo"{obj}" "$(InputPath)"'], [obj])

    # LIB and LINK, a custom build step on each of link/'s response files (response_steps): VS.NET 2002's build engine,
    # as VCBuild 8 after it, most likely never runs a Utility configuration's project-level custom build step (#4880)
    responses = {response: rest for response, *rest in response_steps(steps)}

    def response_file(path, configuration):
        tool, lines, outs, inputs = responses[path]
        return custom(f"{tool} {path.rsplit(BACKSLASH, 1)[1]}", lines, [from_project(o) for o in outs],
                      [from_project(i) for i in inputs])

    # the game and libjpeg: deps\vc7's cl 13 (VS.NET 2002's own 13.00.9466, by its path) as a custom build step per
    # file in a Utility project, as renderware runs VC6, each line matching_steps' (build.py's command: the canonical
    # projects' flags, defines and include folders, the unit's precompiled header made or used, /Fo where link\'s
    # response files name the object), run from the root with deps/'s system headers as INCLUDE, so that no setting
    # of the installed VS.NET 2002's compiler tool reaches an object LINK takes (#4839: the user's VS.NET 2002 on
    # Windows XP compiled the game with options of its own, and the link's import table wasn't the dump's). The
    # precompiled headers' units come first in the project's files, each user naming its .pch as a dependency
    # (VCBuild 8 orders file steps by their outputs and dependencies, lk13/lk14; VS.NET 2002's order is unconfirmed)
    root = f'cd /d "{PROJECT_DIR}{UP[:-1]}"'

    def cl_step(source, command, outputs, dependencies=()):
        return custom(f"cl 13 {source.rsplit(BACKSLASH, 1)[1]}", [root, include_path, expanded(command)],
                      [from_project(o) for o in outputs], [from_project(d) for d in dependencies])

    game_steps = {}
    for pch, (source, obj, command) in sorted(steps["pchs"].items()):
        game_steps[source] = cl_step(source, command, [pch, obj])
    for source, obj, command, pch in steps["units"]:
        if not source.startswith("src\\RenderWare\\"):
            game_steps[source] = cl_step(source, command, [obj], [pch] if pch else [])
    creators = [source for source, _, _ in steps["pchs"].values()]
    pch_units = [f"{PCH_FOLDER}\\{unit}" for unit, _ in PCH_UNITS.values()]
    pch_units += sorted(f"{PCH_FOLDER}\\{unit[0]}" for _, unit in SECOND_PCHS.values())
    # the creators first: event.cpp (the C++ header's, src\Game\win's) with ide\pch's units, in the first filter
    first = [PCH_CREATOR[0]] + pch_units
    if sorted(creators) != sorted(c for c in first if c in creators):
        sys.exit(f"ide/vs2002's game project: a precompiled header's unit isn't one it knows: {sorted(creators)}")

    def game_file(path, configuration):
        return game_steps.get(path, [])

    game_files = filtered([p for p in game_paths if p != PCH_CREATOR[0]], "src\\Game\\", game_file, compiles)

    def both(out, depth):
        def creators_first(d):
            for path in first:
                file_element(out, d, path, game_file, compiles)

        element(out, depth, "Filter", [("Name", "Precompiled header")], creators_first)
        game_files(out, depth)

    def utility_tools(description, folders):
        return [("VCCustomBuildTool", []), ("VCPostBuildEventTool", []),
                ("VCPreBuildEventTool", [("Description", description), ("CommandLine", vs2002_folders(folders))])]

    game_folders = {pch.rsplit(BACKSLASH, 1)[0] for pch in steps["pchs"]}
    game_folders |= {obj.rsplit(BACKSLASH, 1)[0] for source, obj, _, _ in steps["units"] if source in game_steps}
    game_tools = utility_tools(r"the folders of the game's objects and precompiled headers", sorted(game_folders))
    game_configurations = [(c, [("OutputDirectory", output(c)), ("IntermediateDirectory", output(c) + "\\game"),
                                ("ConfigurationType", "10")], game_tools) for c in compiles]
    written["vs2002/game.vcproj"] = vs2002_project("game", guids["game"], "Win32Proj", game_configurations, both)

    # libjpeg: the game's (link/gta_sa.rsp has its objects among the game's), its members of thirdparty\prepared\jpeg-6b
    # compiled the same way, by deps\vc7's cl 13 with its ide/vs2025 project's flags (matching_steps' libraries) into
    # build\link7\libjpeg
    name, folder, jpeg_out, jpeg_command, members = next(row for row in steps["libraries"] if row[0] == "libjpeg")
    jpeg_steps = {f"{folder}\\{member[:-4]}.c": f"{jpeg_out}\\{member}" for member in members}

    def jpeg_file(path, configuration):
        if path not in jpeg_steps:
            return []
        return cl_step(path, f"{jpeg_command} {path}", [jpeg_steps[path]])

    jpeg_paths = list(jpeg_steps) + sorted(f"{folder}\\{n}" for n in jpeg_files() if n.endswith(HEADER))
    jpeg_tools = utility_tools(jpeg_out + ", where link\\gta_sa.rsp has libjpeg's objects", [jpeg_out])
    jpeg_configurations = [(c, [("OutputDirectory", output(c)), ("IntermediateDirectory", output(c) + "\\libjpeg"),
                                ("ConfigurationType", "10")], jpeg_tools) for c in compiles]
    written["vs2002/libjpeg.vcproj"] = vs2002_project(
        "libjpeg", guids["libjpeg"], "Win32Proj", jpeg_configurations,
        filtered(jpeg_paths, folder + "\\", jpeg_file, compiles))

    # RenderWare: VC6 SP5's cl from deps/, which VS.NET 2002 can't use as its own compiler, a custom build step a file
    # in a Utility project (ConfigurationType 10, as the installer's LocalizedHelloWorld/Resources sample has its
    # resgen steps), with build.py's flags; ML for its .asm files; libpng's and zlib's members (rtpng.lib's), VC6 with
    # their projects' flags; then LIB's archives, a custom build step on each of link/lib/'s response files
    # (response_steps), last in the project's files, with the objects it takes as its dependencies
    def vc6(flags):
        return f'"{FROM_VS2002}{VC6_CL}" /nologo /c {flags} /X ' + " ".join(
            f'/I"{FROM_VS2002}{p}"' for p in VS2002_INCLUDES)

    def vc6_system(flags):
        return f'"{FROM_VS2002}{VC6_CL}" /nologo /c {flags} /X ' + " ".join(
            f'/I"{FROM_VS2002}{p}"' for p in VS2002_INCLUDES[3:])

    library_rows = {row[0]: row for row in steps["libraries"]}

    def library_folder(path):
        return next((row for row in library_rows.values() if path.startswith(row[1] + BACKSLASH)), None)

    def rw_file(path, configuration):
        lower = path.lower()
        if lower.endswith(".asm") and path in objects:
            return assembled(path, configuration)
        if lower.endswith(".c") and path in objects:
            obj = FROM_VS2002 + objects[path]
            return custom(f"VC6 {path.rsplit(BACKSLASH, 1)[1]}",
                          [f'{vc6("/O2 /Gy /GX /MT /G5 /Ob2")} /Fo"{obj}" "$(InputPath)"'], [obj])
        row = library_folder(path)
        if row and lower.endswith(".c"):
            flags = " ".join(f'/I"{FROM_VS2002}{f[2:]}"' if f.startswith("/I") else f for f in library_flags(row[0]))
            obj = f"{FROM_VS2002}{row[2]}\\{path.rsplit(BACKSLASH, 1)[1][:-2]}.obj"
            return custom(f"VC6 {path.rsplit(BACKSLASH, 1)[1]} ({row[0]})",
                          [f'{vc6_system(flags)} /Fo"{obj}" "$(InputPath)"'], [obj])
        return []

    archive_folders = sorted({out.rsplit(BACKSLASH, 1)[0] for _, out, _ in steps["archives"]}
                             | {obj.rsplit(BACKSLASH, 1)[0] for source, obj in objects.items()
                                if source.startswith("src\\RenderWare\\")}
                             | {library_rows[n][2] for n in ("libpng", "zlib")})
    rw_tools = [("VCCustomBuildTool", []), ("VCPostBuildEventTool", []),
                ("VCPreBuildEventTool", [("Description", "the folders link\\lib\\*.rsp has RenderWare's objects and archives in"),
                                         ("CommandLine", vs2002_folders(archive_folders))])]
    rw_configurations = [(c, [("OutputDirectory", output(c)), ("IntermediateDirectory", output(c) + "\\renderware"),
                              ("ConfigurationType", "10")], rw_tools) for c in compiles]
    png, zlib = library_rows["libpng"], library_rows["zlib"]
    png_paths = [f"{png[1]}\\{m[:-4]}.c" for m in png[4]] + sorted(
        f"{png[1]}\\{n}" for n in png_files() if n.endswith(HEADER))
    zlib_paths = [f"{zlib[1]}\\{m[:-4]}.c" for m in zlib[4]] + sorted(
        p for p in tracked(zlib[1]) if p.endswith(HEADER) and p.count(BACKSLASH) == zlib[1].count(BACKSLASH) + 1)
    rw_files = filtered(rw_paths, "src\\RenderWare\\", rw_file, compiles)
    png_files_ = filtered(png_paths, png[1] + "\\", rw_file, compiles)
    zlib_files = filtered(zlib_paths, zlib[1] + "\\", rw_file, compiles)

    archive_files = filtered([response for response, _, _ in steps["archives"]], "link\\", response_file, compiles)

    def rw_all(out, depth):
        rw_files(out, depth)
        element(out, depth, "Filter", [("Name", "libpng")], lambda d: png_files_(out, d))
        element(out, depth, "Filter", [("Name", "zlib")], lambda d: zlib_files(out, d))
        element(out, depth, "Filter", [("Name", "link")], lambda d: archive_files(out, d))

    written["vs2002/renderware.vcproj"] = vs2002_project(
        "renderware", guids["renderware"], "Win32Proj", rw_configurations, rw_all)

    # postlink: the compact exe's patcher, a console application of one C file (cl's default C runtime, LIBC), which
    # gtasa's post-build event runs on LINK's link before the SecuROM pass
    def postlink_tools(configuration):
        return [("VCCLCompilerTool", [("Optimization", "2"),  # /O2
                                      ("AdditionalIncludeDirectories", FROM_VS2002 + r"deps\vc7\INCLUDE"),
                                      ("IgnoreStandardIncludePath", "TRUE"),  # /X
                                      ("RuntimeLibrary", "4"),  # /ML, as build_patcher's cl has by default
                                      ("WarningLevel", "4"),  # /W4
                                      ("SuppressStartupBanner", "TRUE"),  # /nologo
                                      ("DebugInformationFormat", "0")]),
                ("VCCustomBuildTool", []),
                ("VCLinkerTool", [("OutputFile", "$(OutDir)/postlink.exe"),
                                  ("AdditionalLibraryDirectories", FROM_VS2002 + r"deps\vc7\LIB"),
                                  ("GenerateDebugInformation", "FALSE"), ("SubSystem", "1"),  # /SUBSYSTEM:CONSOLE
                                  ("SuppressStartupBanner", "TRUE")])] + no_tools()

    postlink_configurations = [(c, [("OutputDirectory", output(c)), ("IntermediateDirectory", output(c) + "\\postlink"),
                                    ("ConfigurationType", "1")], postlink_tools(c)) for c in compiles]
    written["vs2002/postlink.vcproj"] = vs2002_project(
        "postlink", guids["postlink"], "Win32Proj", postlink_configurations,
        filtered([PATCHER_SOURCE], "tools\\", lambda path, configuration: [], compiles))

    # capstone: capstone's C library, x86 only (thirdparty\prepared\capstone-5.0.9, postlink.CAPSTONE_*), a static
    # library VS.NET 2002's cl 13 compiles with capstone's configuration; and securom: the SecuROM pass
    # (tools\securom\securom.c), a console application linking it, which gtasa's post-build event runs after the patcher
    def cl_settings(flags):
        """postlink.py's cl flags as the compiler tool's settings: /O2, /W<n>, the definitions, the include folders
        (then deps\\vc7\\INCLUDE, with /X), /ML as cl's default."""
        known = {"/nologo": ("SuppressStartupBanner", "TRUE"), "/O2": ("Optimization", "2"),
                 "/W1": ("WarningLevel", "1"), "/W4": ("WarningLevel", "4"), "/c": None}
        settings, definitions, folders, options = [], [], [], []
        for flag in flags:
            if flag.startswith("/wd"):
                options.append(flag)
            elif flag.startswith("/D"):
                definitions.append(flag[2:])
            elif flag.startswith("/I"):
                folders.append(FROM_VS2002 + flag[2:])
            elif flag in known:
                if known[flag]:
                    settings.append(known[flag])
            else:
                sys.exit(f"postlink.py's flag {flag} has no VS.NET 2002 setting here (cl_settings)")
        settings += [("AdditionalIncludeDirectories", ";".join(folders + [FROM_VS2002 + r"deps\vc7\INCLUDE"])),
                     ("IgnoreStandardIncludePath", "TRUE"), ("RuntimeLibrary", "4"), ("DebugInformationFormat", "0")]
        if definitions:
            settings.append(("PreprocessorDefinitions", ";".join(definitions)))
        if options:
            settings.append(("AdditionalOptions", " ".join(options)))
        return settings

    capstone_tools = [("VCCLCompilerTool", cl_settings(postlink.CAPSTONE_CL_FLAGS)), ("VCCustomBuildTool", []),
                      ("VCLibrarianTool", [("OutputFile", "$(OutDir)/capstone.lib"), ("SuppressStartupBanner", "TRUE")]),
                      ("VCPostBuildEventTool", []), ("VCPreBuildEventTool", []), ("VCPreLinkEventTool", []),
                      ("VCResourceCompilerTool", [])]
    capstone_configurations = [(c, [("OutputDirectory", output(c)), ("IntermediateDirectory", output(c) + "\\capstone"),
                                    ("ConfigurationType", "4")], capstone_tools) for c in compiles]
    written["vs2002/capstone.vcproj"] = vs2002_project(
        "capstone", guids["capstone"], "Win32Proj", capstone_configurations,
        filtered([f"{postlink.CAPSTONE}\\{s}" for s in postlink.CAPSTONE_SOURCES], postlink.CAPSTONE + "\\",
                 lambda path, configuration: [], compiles))
    securom_tools = [("VCCLCompilerTool", cl_settings(postlink.SECUROM_CL_FLAGS)), ("VCCustomBuildTool", []),
                     ("VCLinkerTool", [("AdditionalDependencies", "capstone.lib"),
                                       ("OutputFile", "$(OutDir)/securom.exe"),
                                       ("AdditionalLibraryDirectories", "$(OutDir);" + FROM_VS2002 + r"deps\vc7\LIB"),
                                       ("GenerateDebugInformation", "FALSE"), ("SubSystem", "1"),  # /SUBSYSTEM:CONSOLE
                                       ("SuppressStartupBanner", "TRUE")])] + no_tools()
    securom_configurations = [(c, [("OutputDirectory", output(c)), ("IntermediateDirectory", output(c) + "\\securom"),
                                   ("ConfigurationType", "1")], securom_tools) for c in compiles]
    written["vs2002/securom.vcproj"] = vs2002_project(
        "securom", guids["securom"], "Win32Proj", securom_configurations,
        filtered([SECUROM_SOURCE], "tools\\", lambda path, configuration: [], compiles))

    # gtasa: the exe, a Utility project: asm/'s objects (ML) and the resources (RC) as its files' custom build steps,
    # LINK 7.0's link of link/gta_sa.rsp in build\link7 as that file's, last, then the post-build event: LINK's exe copied as
    # the normal exe, the patcher's passes and the SecuROM pass for the compact exe, build\gta_sa.exe
    linked_asm = [source for source, obj, _ in steps["asm"] if not source.startswith("src\\")]
    resources = [p for p in paths if p.startswith("src\\") and p.lower().endswith(RESOURCES)]
    res = r"build\rsrc\gta_sa.res"

    def gtasa_file(path, configuration):
        if path in linked_asm:
            return assembled(path, configuration)
        if path.lower().endswith(".rc"):
            icons = [FROM_VS2002 + p for p in resources if p.lower().endswith(".ico")]
            return custom(f"RC {path.rsplit(BACKSLASH, 1)[1]}",
                          [include_path, f'"{FROM_VS2002}{VC7_RC}" /fo "{FROM_VS2002}{res}" "$(InputPath)"'],
                          [FROM_VS2002 + res], icons)
        return []

    link_folders = sorted({objects[p].rsplit(BACKSLASH, 1)[0] for p in linked_asm} | {res.rsplit(BACKSLASH, 1)[0]})
    passes = compact_passes(f"{VS2002_OUTPUTS[MATCHING]}\\postlink.exe", f"{VS2002_OUTPUTS[MATCHING]}\\securom.exe")

    def gtasa(configuration):
        folder = [("OutputDirectory", from_project("build")),
                  ("IntermediateDirectory", from_project(f"build\\ide\\vs2002\\{configuration}\\gtasa"))]
        post = [("Description", r"the patcher's passes and the SecuROM pass: build\gta_sa.exe, the compact exe; "
                                r"build\gta_sa_normal.exe, LINK's own link"),
                ("CommandLine", vs2002_steps(passes))]
        pre = [("Description", "the folders link\\gta_sa.rsp has asm\\'s objects and the resources in"),
               ("CommandLine", vs2002_folders(link_folders))]
        return configuration, folder + [("ConfigurationType", "10")], [
            ("VCCustomBuildTool", []), ("VCPostBuildEventTool", post), ("VCPreBuildEventTool", pre)]

    gtasa_paths = sorted(linked_asm + resources, key=lambda p: (p.lower(), p))
    gtasa_files = filtered(gtasa_paths, "", gtasa_file, compiles)
    link_files = filtered([r"link\gta_sa.rsp"], "link\\", response_file, compiles)

    def gtasa_all(out, depth):
        gtasa_files(out, depth)
        element(out, depth, "Filter", [("Name", "link")], lambda d: link_files(out, d))

    written["vs2002/gtasa.vcproj"] = vs2002_project("gtasa", guids["gtasa"], "Win32Proj",
                                                    [gtasa(c) for c in VS2002_CONFIGURATIONS], gtasa_all)

    # the solution: gtasa's link after the others, securom after capstone
    lines = ["Microsoft Visual Studio Solution File, Format Version 7.00"]
    for name in VS2002_PROJECTS:
        lines += [f'Project("{VC_PROJECT}") = "{name}", "{name}.vcproj", "{guids[name]}"', "EndProject"]
    lines += ["Global", "\tGlobalSection(SolutionConfiguration) = preSolution"]
    lines += [f"\t\tConfigName.{i} = {c}" for i, c in enumerate(VS2002_CONFIGURATIONS)]
    lines += ["\tEndGlobalSection", "\tGlobalSection(ProjectDependencies) = postSolution"]
    lines += [f"\t\t{guids['gtasa']}.{i} = {guids[name]}" for i, name in enumerate(VS2002_PROJECTS[1:])]
    lines.append(f"\t\t{guids['securom']}.0 = {guids['capstone']}")
    lines += ["\tEndGlobalSection", "\tGlobalSection(ProjectConfiguration) = postSolution"]
    for c in VS2002_CONFIGURATIONS:
        for name in VS2002_PROJECTS:
            lines += [f"\t\t{guids[name]}.{c}.ActiveCfg = {c}|Win32", f"\t\t{guids[name]}.{c}.Build.0 = {c}|Win32"]
    lines += ["\tEndGlobalSection", "\tGlobalSection(ExtensibilityGlobals) = postSolution", "\tEndGlobalSection",
              "\tGlobalSection(ExtensibilityAddIns) = postSolution", "\tEndGlobalSection", "EndGlobal", ""]
    written["vs2002/gtasa.sln"] = "\r\n".join(lines)
    return written


# The matching build as MSBuild targets of vs2010's and vs2025's gtasa projects (#4821, the user's choice of 2026-12-03
# over an NMake makefile): ide/matching.targets, imported by gtasa.vcxproj in its Matching configuration only, where its
# Build, Rebuild and Clean replace the Makefile project's. Every unit of the checked-in response files (link/gta_sa.rsp,
# #4816, and link/lib/*.rsp, #4817) is an item whose command is the compile build.py gives it (build.compiler,
# pch_flags: cl 13 or VC6, the precompiled header it's made with or uses, the no-PCH exception's units), into the object
# build.py writes (build\src\<stem>.obj), so that the response files' paths are its outputs; then ML for asm/'s two files
# and src/'s three, rc for the resources, libsource.py's compiles of libjpeg, libpng and zlib (their ide/vs2025 projects'
# flags), LIB for each archive and LINK for the exe, each run in build\link7 as the response files' paths are from
# there. Each step is a target with inputs and outputs, so a build only redoes what's out of date (any header of src/
# is an input of every compile: nothing says which unit includes which). MSBuild's own CL task isn't used: it gives
# cl options cl 13 doesn't have (/FS, /Zc:inline, /diagnostics, /errorReport) in a UTF-16 response file. The compiles
# run in parallel (cl 13 has no /MP): MSBuild builds the file again as GtasaJobs project instances at once, each
# compiling every GtasaJobs-th item by its Index, in two waves so that no unit starts before the precompiled headers.
# MSBuild 4.0 (VS2010's) has all it uses: property functions, [MSBuild]::Modulo, $(MSBuildNodeCount), Exec's
# EnvironmentVariables, targets' item groups
TARGETS = "matching.targets"
# the most compiles matching.targets runs at once, each a job of its own (a project instance of MSBuild's)
MAX_JOBS = 64
# libpng as the game compiles it (libsource.prepared: thirdparty/libpng-1.0.12 with thirdparty/patches/libpng-1.0.12),
# libsource.py's checked-in copy, which the targets and build.py compile: its .c files have to be next to the changed
# png.h, as cl looks in a file's own folder first
PNG_FOLDER = r"thirdparty\prepared\libpng-1.0.12"
# each folder of build\link7 that a library's objects go to (libsource.py's compile, as its ide/vs2025 project has it): the
# library's files as the targets compile them
TARGET_LIBRARIES = {"libjpeg": JPEG_FOLDER, "libpng": PNG_FOLDER, "zlib": r"thirdparty\zlib-1.1.3"}
LINK_FOLDER = r"build\link7"
ROOT_PROPERTY = "$(GtasaRoot)"


def png_files():
    """{name: bytes}: libpng's prepared files, PNG_FOLDER's."""
    return libsource.prepared(libraries.libraries()["libpng"])


def response_inputs(path):
    """A checked-in response file's lines: (its flags, its inputs unquoted), as link7.read_response reads them."""
    with open(path) as f:
        lines = [line.rstrip("\n") for line in f if line.strip()]
    return [line for line in lines if line.startswith("/")], [line.strip('"') for line in lines if not line.startswith("/")]


def from_link_folder(path):
    """A path of a response file, which LINK and LIB read in build\\link7, from the repository's root."""
    parts = LINK_FOLDER.split(BACKSLASH)
    for part in path.split(BACKSLASH):
        if part == "..":
            parts.pop()
        else:
            parts.append(part)
    return BACKSLASH.join(parts)


# the tools matching_steps' commands name, as $(name), by their path from the root
MATCHING_TOOLS = {"GtasaCl7": r"deps\vc7\BIN\CL.EXE", "GtasaCl6": VC6_CL, "GtasaMl": VC7_ML, "GtasaRc": VC7_RC,
                  "GtasaLib": VC7_LIB, "GtasaLink": VC7_LINK}


def matching_flags():
    """The flags matching_steps' commands name, as $(name): the canonical projects' (tools/project.py), gtasa's and
    renderware's Matching definitions (cl's switches and their include folders, GtasaIncludes, from the root); ML's."""
    game, renderware = (build.project_settings(name) for name in ("gtasa", "renderware"))
    if game.includes != renderware.includes:
        sys.exit("gtasa's and renderware's Matching include folders differ, which matching.targets' GtasaIncludes can't have")
    return {"GtasaIncludes": " ".join("/I" + os.path.relpath(p, ROOT).replace(os.sep, BACKSLASH) for p in game.includes),
            "GtasaGameFlags": f"{' '.join(game.flags)} $(GtasaIncludes)",
            "GtasaRenderWareFlags": f"{' '.join(renderware.flags)} $(GtasaIncludes)",
            "GtasaMlFlags": " ".join(build.vc7.ML_FLAGS)}



def expanded(command):
    """A command of matching_steps with its $(Gtasa...) names replaced by what they stand for, run from the root."""
    names = dict(MATCHING_TOOLS, **matching_flags())
    while "$(Gtasa" in command:
        name = command.split("$(", 1)[1].split(")", 1)[0]
        if name not in names:
            sys.exit(f"matching_steps' command names $({name}), which gen-ide.py doesn't define: {command}")
        command = command.replace(f"$({name})", names[name])
    return command


def matching_steps(paths):
    """What the matching build runs, from link/'s response files and the canonical projects' settings: a dict of
    pchs and units [(source, object, command, waits)], asm [(source, object, command)], libraries [(name, folder,
    objects folder, command start, members)], archives [(response, output, inputs)], link [inputs], all paths from the
    root, commands run there (but LIB's and LINK's, in build\\link7)."""
    link = os.path.join(ROOT, "link")
    responses = [(f"lib\\{name}", os.path.join(link, "lib", name))
                 for name in sorted(os.listdir(os.path.join(link, "lib"))) if name.endswith(".rsp")]
    by_stem = {stem(p): p for p in paths if p.lower().endswith((".c", ".cpp", ".asm"))}
    asm_files = {p.rsplit(BACKSLASH, 1)[1][:-4]: p for p in tracked("asm") if p.lower().endswith(".asm")}
    steps = {"pchs": {}, "units": [], "asm": [], "members": collections.defaultdict(list), "archives": [], "link": []}
    seen = set()

    def game_pch(source):
        """(the flags of a game file's precompiled header, the .pch it waits for) as build.pch_flags gives them, with
        the vs2002 projects' names for the headers and their units (PCH_CREATOR, PCH_UNITS, SECOND_PCHS)."""
        relative = source.replace(BACKSLASH, "/")
        if not build.uses_pch(relative):
            return "", None
        second = build.second_pch_header(relative)
        if second:
            through, (unit, pch) = SECOND_PCHS[os.path.basename(second)]
            creator = f"{PCH_FOLDER}\\{unit}"
        elif source.lower().endswith(".c"):
            through, (unit, pch) = PCH_THROUGH, PCH_UNITS[".c"]
            creator = f"{PCH_FOLDER}\\{unit}"
        else:
            through, pch, creator = PCH_THROUGH, PCH_CREATOR[1], None
        target = f"build\\pch\\{pch}"
        if creator and target not in steps["pchs"]:
            # a header's own unit (/Yc with no name, through its #pragma hdrstop right after the forced include), as
            # build.py's make_c_pch and empty_pch_flags make them and vs2002's game project does
            steps["pchs"][target] = (creator, target[:-4] + ".obj",
                                     f"$(GtasaCl7) $(GtasaGameFlags) /FI{through} /Yc /Fp{target} /Fo{target[:-4]}.obj {creator}")
        return f" /FI{through} /Yu{through} /Fp{target}", target

    def unit(target, source):
        if source.lower().endswith(".asm"):
            steps["asm"].append((source, target, f"$(GtasaMl) $(GtasaMlFlags) /Fo{target} {source}"))
            return
        on_disk = os.path.join(ROOT, *source.split(BACKSLASH))
        toolchain, _ = build.compiler(on_disk)
        if toolchain != build.vc7.VC7:
            steps["units"].append((source, target, f"$(GtasaCl6) $(GtasaRenderWareFlags) /Fo{target} {source}", None))
        elif build.is_pch_creator(on_disk):
            # the game's "Create Precompiled Header" file (build.PCH_CREATOR): its object and the C++ header at once
            pch = f"build\\pch\\{PCH_CREATOR[1]}"
            steps["pchs"][pch] = (source, target,
                                  f"$(GtasaCl7) $(GtasaGameFlags) /FI{PCH_THROUGH} /Yc /Fp{pch} /Fo{target} {source}")
        else:
            flags, pch = game_pch(source)
            steps["units"].append((source, target, f"$(GtasaCl7) $(GtasaGameFlags){flags} /Fo{target} {source}", pch))

    def needed(path):
        """Records what makes a response file's input (path from build\\link7), once; gives its path from the root,
        or None for what deps/ has."""
        if path.startswith("..\\..\\deps\\"):
            return None
        target = from_link_folder(path)
        if target in seen:
            return target
        seen.add(target)
        folder, name = target.rsplit(BACKSLASH, 1)
        if folder == "build\\src":
            if name[:-4] not in by_stem:
                sys.exit(f"link/'s response files name {path}, which no file of src/ compiles to")
            unit(target, by_stem[name[:-4]])
        elif folder == "build\\obj":
            if name[:-4] not in asm_files:
                sys.exit(f"link/'s response files name {path}, which no file of asm/ assembles to")
            unit(target, asm_files[name[:-4]])
        elif folder == f"{LINK_FOLDER}\\asm":
            unit(target, by_stem[name[:-4]])
        elif folder == f"{LINK_FOLDER}\\weak":
            unit(target, f"link\\weak\\{name[:-4]}.asm")
        elif target == "build\\rsrc\\gta_sa.res":
            pass  # the resources' own target
        elif folder.startswith(LINK_FOLDER + BACKSLASH) and folder.rsplit(BACKSLASH, 1)[-1] in TARGET_LIBRARIES:
            steps["members"][folder.rsplit(BACKSLASH, 1)[-1]].append(name)
        elif not path.lower().endswith(".lib"):
            sys.exit(f"link/'s response files name {path}, which ide/{TARGETS} has no step for")
        return target

    archives = {}
    for name, path in responses:
        flags, inputs = response_inputs(path)
        out = from_link_folder(next(flag[len("/OUT:"):] for flag in flags if flag.startswith("/OUT:")))
        archives[out] = (name, inputs)
    for out, (name, inputs) in archives.items():
        steps["archives"].append((f"link\\{name}", out, [t for t in map(needed, inputs) if t]))
    _, inputs = response_inputs(os.path.join(link, "gta_sa.rsp"))
    for path in inputs:
        target = from_link_folder(path)
        target = target if target in archives else needed(path)
        if target:
            steps["link"].append(target)

    steps["libraries"] = []
    for name, folder in TARGET_LIBRARIES.items():
        settings = libsource.matching(name)
        if os.path.relpath(settings.folder, ROOT).replace(os.sep, BACKSLASH) != folder:
            sys.exit(f"ide/vs2025/{name}.vcxproj's Matching units aren't in {folder}")
        tool = "$(GtasaCl6)" if settings.toolchain == build.vc7.VC6 else "$(GtasaCl7)"
        flags = library_flags(name)
        out = f"{LINK_FOLDER}\\{name}"
        steps["libraries"].append((name, folder, out, f"{tool} /nologo /c {' '.join(flags)} /Fo{out}\\",
                                   sorted(set(steps["members"][name]))))
    return steps


def vs2005_matching(projects, paths):
    """vs2005's Matching (#4821): matching_steps as VCBuild's custom build steps, each command matching.targets' (cl 13
    and VC6 for each unit with build.py's flags and precompiled header, ML, RC, the libraries' compiles), run from the
    root with deps/'s system headers. VS2005 has no cl 13 of its own, so every compile is a file's custom build step,
    in the project that has the file in Normal: renderware (VC6 and ML), libpng and zlib (VC6), libjpeg (cl 13) and
    gtasa (the precompiled headers' units first, then the game's units, asm/'s two files, the resources, the patcher).
    gtasa's own custom build step makes RenderWare's archives with LIB (from link/lib/*.rsp: rtpng.lib has libpng's
    and zlib's objects, so it can't be renderware's) and links link/gta_sa.rsp with LINK 7.0, both in build\\link7;
    its post-build event runs the patcher and the SecuROM pass (tools/securom/securom.c, built by a file step there
    with capstone's library: no Python). Files only Matching
    compiles are added to their project and left out of Normal. Each project's Matching is a Utility configuration
    (vcproj), and gtasa waits for the four libraries (the solution's dependencies)."""
    steps = matching_steps(paths)
    by_name = {project.name: project for project in projects}
    for name in ("gtasa", "renderware", "libpng", "zlib", "libjpeg"):
        by_name[name].matching = {"steps": {}, "extra": [], "post": None}
    root = f'cd /d "{PROJECT_DIR}{UP[:-1]}"'
    include = 'set "INCLUDE=' + ";".join(from_project(p) for p in INCLUDES[3:]) + '"'

    def add(project_name, source, description, lines, outputs, dependencies=()):
        project = by_name[project_name]
        if source in project.matching["steps"]:
            sys.exit(f"ide/vs2005: two Matching steps for {source}")
        if source not in project.sources and source not in project.headers:
            project.matching["extra"].append(source)
            for p in VS2005_PLATFORMS:
                project.per_file.setdefault(source, {})["ExcludedFromBuild|" + p] = "true"
        project.matching["steps"][source] = (f"{description} {source.rsplit(BACKSLASH, 1)[1]}", lines,
                                             [from_project(o) for o in outputs],
                                             [from_project(d) for d in dependencies])

    def compile_(project_name, source, command, outputs, dependencies=()):
        tool = {"$(GtasaCl7)": "cl 13", "$(GtasaCl6)": "VC6", "$(GtasaMl)": "ML"}[command.split(" ", 1)[0]]
        add(project_name, source, tool, [root, include, expanded(command)], outputs, dependencies)

    def owner(source):
        return "renderware" if source.startswith("src\\RenderWare\\") else NAME

    # the precompiled headers' units first in gtasa's steps (/Yu of a .pch that isn't there yet fails), then the units
    # with the .pch each waits for as a dependency
    for pch, (source, obj, command) in sorted(steps["pchs"].items()):
        compile_(NAME, source, command, [pch, obj])
    for source, obj, command, pch in steps["units"]:
        compile_(owner(source), source, command, [obj], [pch] if pch else [])
    for source, obj, command in steps["asm"]:
        compile_(owner(source), source, command, [obj])
    for name, folder, out, command, members in steps["libraries"]:
        for member in members:
            source = f"{folder}\\{member[:-4]}.c"
            compile_(name, source, f"{command} {source}", [f"{out}\\{member}"])
    resources = [p for p in paths if p.startswith("src\\") and p.lower().endswith(RESOURCES)]
    rc = next(p for p in resources if p.lower().endswith(".rc"))
    res = r"build\rsrc\gta_sa.res"
    add(NAME, rc, "RC", [root, include, expanded(f"$(GtasaRc) /fo {res} {rc}")], [res],
        [p for p in resources if p != rc])
    # the compact exe's patcher, as matching.targets' GtasaPatcher builds it (tools/postlink.py's build_patcher)
    patcher_folder = r"build\postlink"
    patcher = f"{patcher_folder}\\postlink.exe"
    add(NAME, PATCHER_SOURCE, "cl 13 and LINK 7.0", [
        root, include, lib_path_line(),
        expanded(f"$(GtasaCl7) {' '.join(postlink.PATCHER_CL_FLAGS)} /Fo{patcher_folder}\\postlink.obj {PATCHER_SOURCE}"),
        expanded(f"$(GtasaLink) {' '.join(postlink.PATCHER_LINK_FLAGS)} /OUT:{patcher} {patcher_folder}\\postlink.obj")],
        [patcher, f"{patcher_folder}\\postlink.obj"])
    # the SecuROM pass, capstone's library and the exe linking it, as matching.targets' GtasaSecurom builds them
    # (tools/postlink.py's build_securom), a step on securom.c that waits for every file it reads
    securom = postlink.SECUROM
    add(NAME, SECUROM_SOURCE, "cl 13, LIB and LINK 7.0", [root, include, lib_path_line()]
        + [expanded(command) for command in securom_build()],
        [securom, postlink.CAPSTONE_LIBRARY, postlink.SECUROM_FOLDER + "\\capstone\\cs.obj"],
        [p for p in postlink.securom_inputs() if p != SECUROM_SOURCE])

    # LIB and LINK: a custom build step on each response file, after the steps whose outputs it reads (VCBuild orders a
    # project's file steps by their outputs and dependencies). Not the project's custom build step: VCBuild 8 doesn't
    # run that in a Utility configuration
    for response, tool, lines, outs, inputs in response_steps(steps):
        add(NAME, response, tool, lines, outs, inputs)
    gtasa = by_name[NAME].matching
    gtasa["post"] = (r"the patcher's passes and the SecuROM pass: build\gta_sa.exe, the compact exe; "
                     r"build\gta_sa_normal.exe, LINK's own link", compact_passes(patcher, securom))
    # each project's pre-build event makes the folders its outputs go to (cl, ML, RC and LIB don't)
    for project in by_name.values():
        if not project.matching:
            continue
        outputs = [o for _, _, outs, _ in project.matching["steps"].values() for o in outs]
        folders = sorted({o[len(PROJECT_DIR + UP):].rsplit(BACKSLASH, 1)[0] for o in outputs})
        project.matching["pre"] = ("the folders of its outputs", folders)


def matching_targets(paths):
    """ide/matching.targets (TARGETS): matching_steps as MSBuild items and targets."""
    steps = matching_steps(paths)
    root = ROOT_PROPERTY

    def x(text):
        return escape(text, {'"': "&quot;"})

    system = "%3B".join(root + p for p in INCLUDES[3:])
    lib_path = "%3B".join(root + p for p in [r"deps\vc7\LIB", r"deps\vc7\PLATFORMSDK\lib"])
    out = [
        '<?xml version="1.0" encoding="utf-8"?>',
        "<!-- vs2010's and vs2025's Matching (ide/README.md, #4821): tools/build.py's matching build as MSBuild targets",
        "     that run the original's tools from deps\\ (cl 13 for the game, VC6 SP5 for RenderWare, libpng and zlib, ML 7,",
        "     RC, LIB and LINK 7.0), each unit with build.py's flags and precompiled header, in place of the Makefile",
        "     project's Build, Rebuild and Clean. The compiles run in parallel, GtasaJobs at once (MSBuild's node count:",
        "     msbuild -m, or Visual Studio's maximum number of parallel project builds). LINK's exe is",
        "     build\\gta_sa_normal.exe; build\\gta_sa.exe, the compact exe (link\\gta_sa.sha256), is the patcher's",
        "     (tools\\postlink\\postlink.c, built here with cl 13 and LINK 7.0) and then the SecuROM pass's",
        "     (tools\\securom\\securom.c with capstone's C library, built here too): no Python. It builds on its own too:",
        "     msbuild -m ide\\matching.targets. Written by",
        "     tools/gen-ide.py from link\\gta_sa.rsp, link\\lib\\*.rsp and ide\\vs2025's projects' Matching settings: don't",
        "     edit it. -->",
        '<Project DefaultTargets="Build" ToolsVersion="4.0" xmlns="http://schemas.microsoft.com/developer/msbuild/2003">',
        "  <PropertyGroup>",
        "    <GtasaRoot>$([System.IO.Path]::GetFullPath('$(MSBuildThisFileDirectory)..\\'))</GtasaRoot>",
    ]
    out += [f"    <{name}>&quot;{root}{tool}&quot;</{name}>" for name, tool in MATCHING_TOOLS.items()]
    out.append("    <!-- ide\\vs2025\\gtasa.vcxproj's and renderware.vcxproj's Matching definitions (AdditionalOptions, AdditionalIncludeDirectories) -->")
    out += [f"    <{name}>{flags}</{name}>" for name, flags in matching_flags().items()]
    out += [
        "    <!-- cl's and rc's system headers and LINK's libraries, as tools/vc7.py's env() gives them -->",
        f"    <GtasaEnvironment>INCLUDE={system};LIB={lib_path}</GtasaEnvironment>",
        f"    <!-- how many compiles at once (at most {MAX_JOBS}): MSBuild's nodes, each a job of every GtasaJobs-th compile -->",
        "    <GtasaJobs Condition=\"'$(GtasaJobs)' == ''\">$(MSBuildNodeCount)</GtasaJobs>",
        "    <GtasaJobs Condition=\"'$(GtasaJobs)' == ''\">1</GtasaJobs>",
        f"    <GtasaJobs Condition=\"$(GtasaJobs) &gt; {MAX_JOBS}\">{MAX_JOBS}</GtasaJobs>",
        "    <!-- the job this instance is (GtasaCompiles' MSBuild task gives each its own) -->",
        "    <GtasaJob Condition=\"'$(GtasaJob)' == ''\">0</GtasaJob>",
        "  </PropertyGroup>",
        "  <ItemGroup>",
        "    <!-- every compile waits for every header of src/ -->",
        f"    <GtasaHeader Include=\"{root}src\\**\\*.h;{root}src\\**\\*.inl\" />",
        "    <!-- the jobs: this file again, once for each, built in parallel -->",
    ]
    out += [f'    <GtasaJobNumber Include="{i}" />' for i in range(MAX_JOBS)]
    out.append("    <!-- the precompiled headers: each made by its unit's /Yc (event.cpp's object too) -->")
    index = 0
    for pch, (source, obj, command) in sorted(steps["pchs"].items()):
        out += [f'    <GtasaPch Include="{root}{source}">', f"      <Index>{index}</Index>", f"      <Pch>{root}{pch}</Pch>",
                f"      <Object>{root}{obj}</Object>", f"      <Command>{x(command)}</Command>", "    </GtasaPch>"]
        index += 1
    out.append("    <!-- asm/'s files and src/'s, assembled as build.py and link7.py assemble them, and libjpeg's, libpng's and")
    out.append("         zlib's members, each compiled as tools/libsource.py compiles them: none reads src/'s headers -->")
    plain = list(steps["asm"]) + [(f"{folder}\\{member[:-4]}.c", f"{objects}\\{member}",
                                   f"{command} {folder}\\{member[:-4]}.c")
                                  for name, folder, objects, command, members in steps["libraries"]
                                  for member in members]
    for source, obj, command in plain:
        out += [f'    <GtasaPlain Include="{root}{source}">', f"      <Index>{index}</Index>",
                f"      <Object>{root}{obj}</Object>", f"      <Command>{x(command)}</Command>", "    </GtasaPlain>"]
        index += 1
    out.append("    <!-- the units of the response files, each compiled into build.py's object -->")
    index = 0
    for source, obj, command, pch in steps["units"]:
        out += [f'    <GtasaUnit Include="{root}{source}">', f"      <Index>{index}</Index>",
                f"      <Object>{root}{obj}</Object>", f"      <Pch>{root + pch if pch else ''}</Pch>",
                f"      <Command>{x(command)}</Command>", "    </GtasaUnit>"]
        index += 1
    out.append("    <!-- RenderWare's archives, each LIB's of its response file -->")
    for response, archive, inputs in steps["archives"]:
        out += [f'    <GtasaArchive Include="{root}{response}">', f"      <Archive>{root}{archive}</Archive>",
                f"      <Inputs>{';'.join(root + i for i in inputs)}</Inputs>", "    </GtasaArchive>"]
    out.append("    <!-- what LINK links, but deps\\'s libraries -->")
    out += [f'    <GtasaLinkInput Include="{root}{i}" />' for i in steps["link"]]
    out.append("    <!-- what the patcher and the SecuROM pass read, but the link -->")
    out.append(f'    <GtasaPostlinkData Include="{root}tools\\postlink\\*.txt;{root}tools\\postlink\\pe-header.bin;{root}tools\\securom\\*.csv;'
               f'{root}asm\\securom\\*.asm;{root}link\\gta_sa.sha256" />')
    out.append("    <!-- what the SecuROM pass's build reads: securom.c and capstone's files -->")
    out.append(f'    <GtasaSecuromSource Include="{";".join(root + p for p in postlink.securom_inputs())}" />')
    out += ["  </ItemGroup>", ""]

    def exec_(command, folder=root, indent="    "):
        return f'{indent}<Exec Command="{x(command)}" WorkingDirectory="{folder}" EnvironmentVariables="$(GtasaEnvironment)" />'

    def job(kind):
        # a job's share of an item type: every GtasaJobs-th item from the job's number
        return (f'      <GtasaMine{kind} Include="@(Gtasa{kind})" '
                f"Condition=\"$([MSBuild]::Modulo(%(Index), $(GtasaJobs))) == $(GtasaJob)\" />")

    patcher_folder = r"build\postlink"
    patcher = f"{patcher_folder}\\postlink.exe"
    securom = postlink.SECUROM
    folders = sorted({r"build\src", r"build\pch", r"build\obj", r"build\rsrc", patcher_folder, LINK_FOLDER + r"\asm",
                      postlink.SECUROM_FOLDER, postlink.SECUROM_FOLDER + r"\capstone",
                      LINK_FOLDER + r"\archives\again"} | {objects for _, _, objects, _, _ in steps["libraries"]})
    out += [
        '  <Target Name="GtasaFolders">',
        f"    <MakeDir Directories=\"{';'.join(root + f for f in folders)}\" />",
        "  </Target>",
        "",
        "  <!-- the compiles, in two waves of GtasaJobs jobs each: the precompiled headers, asm/ and the libraries, then the",
        "       units, which use the headers. Each wave is one MSBuild task over this file, a project instance a job -->",
        '  <Target Name="GtasaJobs">',
        "    <ItemGroup>",
        f"      <GtasaJobProject Include=\"@(GtasaJobNumber->'$(MSBuildThisFileFullPath)')\" Condition=\"%(Identity) &lt; $(GtasaJobs)\">",
        "        <AdditionalProperties>GtasaJob=%(Identity)</AdditionalProperties>",
        "      </GtasaJobProject>",
        "    </ItemGroup>",
        "  </Target>",
        "",
        '  <Target Name="GtasaCompiles" DependsOnTargets="GtasaFolders;GtasaJobs">',
        '    <MSBuild Projects="@(GtasaJobProject)" Targets="GtasaPchJob;GtasaPlainJob" BuildInParallel="true"',
        '             Properties="GtasaJobs=$(GtasaJobs)" />',
        '    <MSBuild Projects="@(GtasaJobProject)" Targets="GtasaUnitJob" BuildInParallel="true"',
        '             Properties="GtasaJobs=$(GtasaJobs)" />',
        "  </Target>",
        "",
        "  <!-- a job's compiles (GtasaJob of GtasaJobs) -->",
        '  <Target Name="GtasaMine">',
        "    <ItemGroup>",
        job("Pch"),
        job("Plain"),
        job("Unit"),
        "    </ItemGroup>",
        "  </Target>",
        "",
        '  <Target Name="GtasaPchJob" DependsOnTargets="GtasaMine" Inputs="%(GtasaMinePch.Identity);@(GtasaHeader)"',
        '          Outputs="%(GtasaMinePch.Pch);%(GtasaMinePch.Object)">',
        exec_("%(GtasaMinePch.Command)"),
        "  </Target>",
        "",
        '  <Target Name="GtasaPlainJob" DependsOnTargets="GtasaMine" Inputs="%(GtasaMinePlain.Identity)"',
        '          Outputs="%(GtasaMinePlain.Object)">',
        exec_("%(GtasaMinePlain.Command)"),
        "  </Target>",
        "",
        '  <Target Name="GtasaUnitJob" DependsOnTargets="GtasaMine"',
        '          Inputs="%(GtasaMineUnit.Identity);%(GtasaMineUnit.Pch);@(GtasaHeader)" Outputs="%(GtasaMineUnit.Object)">',
        exec_("%(GtasaMineUnit.Command)"),
        "  </Target>",
        "",
        '  <Target Name="GtasaResources" DependsOnTargets="GtasaFolders"',
        f'          Inputs="{root}src\\Game\\win\\gta_sa.rc;{root}src\\Game\\win\\gta_sa.ico" Outputs="{root}build\\rsrc\\gta_sa.res">',
        exec_(r"$(GtasaRc) /fo build\rsrc\gta_sa.res src\Game\win\gta_sa.rc"),
        "  </Target>",
        "",
        '  <Target Name="GtasaArchives" DependsOnTargets="GtasaCompiles"',
        '          Inputs="%(GtasaArchive.Identity);%(GtasaArchive.Inputs)" Outputs="%(GtasaArchive.Archive)">',
        '    <Delete Files="%(GtasaArchive.Archive)" />',
        exec_('$(GtasaLib) @"%(GtasaArchive.FullPath)"', root + LINK_FOLDER),
        "  </Target>",
        "",
        "  <!-- LINK 7.0's link of link\\gta_sa.rsp: the normal exe -->",
        '  <Target Name="GtasaLink" DependsOnTargets="GtasaArchives;GtasaResources"',
        f'          Inputs="{root}link\\gta_sa.rsp;@(GtasaLinkInput)" Outputs="{root}{LINK_FOLDER}\\gta_sa.exe">',
        exec_(r'$(GtasaLink) @"$(GtasaRoot)link\gta_sa.rsp"', root + LINK_FOLDER),
        "  </Target>",
        "",
        '  <Target Name="GtasaNormal" DependsOnTargets="GtasaLink">',
        f'    <Copy SourceFiles="{root}{LINK_FOLDER}\\gta_sa.exe" DestinationFiles="{root}build\\gta_sa_normal.exe" '
        'SkipUnchangedFiles="true" />',
        "  </Target>",
        "",
        "  <!-- the compact exe's patcher, tools\\postlink\\postlink.c, as tools\\postlink.py's build_patcher builds it -->",
        '  <Target Name="GtasaPatcher" DependsOnTargets="GtasaFolders"',
        f'          Inputs="{root}{PATCHER_SOURCE}" Outputs="{root}{patcher}">',
        exec_(f"$(GtasaCl7) {' '.join(postlink.PATCHER_CL_FLAGS)} /Fo{patcher_folder}\\postlink.obj {PATCHER_SOURCE}"),
        exec_(f"$(GtasaLink) {' '.join(postlink.PATCHER_LINK_FLAGS)} /OUT:{patcher} {patcher_folder}\\postlink.obj"),
        "  </Target>",
        "",
        "  <!-- the SecuROM pass, tools\\securom\\securom.c linked with capstone's C library, as tools\\postlink.py's",
        "       build_securom builds them -->",
        '  <Target Name="GtasaSecurom" DependsOnTargets="GtasaFolders"',
        f'          Inputs="@(GtasaSecuromSource)" Outputs="{root}{securom}">',
    ] + [exec_(command) for command in securom_build()] + [
        "  </Target>",
        "",
        "  <!-- the compact exe: the patcher's passes (the dump's IAT, the delay-load names' padding, the debug records, the",
        "       game's headers, the file's end) over LINK's exe, then the SecuROM pass, held to link\\gta_sa.sha256 -->",
        '  <Target Name="GtasaCompact" DependsOnTargets="GtasaLink;GtasaPatcher;GtasaSecurom"',
        f'          Inputs="{root}{LINK_FOLDER}\\gta_sa.exe;{root}{patcher};{root}{securom};@(GtasaPostlinkData)" '
        f'Outputs="{root}build\\gta_sa.exe">',
        exec_(f"{patcher} {LINK_FOLDER}\\gta_sa.exe {LINK_FOLDER}\\gta_sa_compact.exe tools\\postlink"),
        exec_(securom_pass(securom)),
        f'    <Copy SourceFiles="{root}{LINK_FOLDER}\\gta_sa_compact.exe" DestinationFiles="{root}build\\gta_sa.exe" />',
        "  </Target>",
        "",
        "  <!-- the Makefile project's targets, in Matching -->",
        '  <Target Name="Build" DependsOnTargets="GtasaNormal;GtasaCompact" />',
        '  <Target Name="Clean">',
        f"    <RemoveDir Directories=\"{';'.join(root + f for f in [r'build\src', r'build\pch', r'build\rsrc', patcher_folder, postlink.SECUROM_FOLDER, LINK_FOLDER])}\" />",
        f"    <Delete Files=\"{';'.join(root + f for f in [r'build\gta_sa.exe', r'build\gta_sa_normal.exe'] + [o for _, o, _ in steps['asm'] if o.startswith('build' + BACKSLASH + 'obj')])}\" />",
        "  </Target>",
        '  <Target Name="Rebuild" DependsOnTargets="Clean;Build" />',
        "</Project>",
        "",
    ]
    return "\r\n".join(out)


def outputs():
    paths = files()
    written = {}
    projects = normal_projects(paths)
    written[TARGETS] = matching_targets(paths)
    made = []
    vs2005_matching(projects, paths)
    for project in ordered(projects):
        text, project_guid = vcproj(project)
        written[f"vs2005/{project.name}.vcproj"] = text
        made.append((project.name, project_guid, project.references))
    written["vs2005/gtasa.sln"] = solution(("9.00", "# Visual Studio 2005", []), made, "vcproj",
                                           [project.name for project in projects if project.matching],
                                           VS2005_CONFIGURATIONS)
    # vs2025's are the canonical projects (CANONICAL, #4817), kept by hand: only VS2010's are written
    for folder_name, version in [("vs2010", ("11.00", "# Visual Studio 2010", []))]:
        made = []
        for project in ordered(normal_projects(paths)):
            text, project_guid = vcxproj(project, folder_name)
            written[f"{folder_name}/{project.name}.vcxproj"] = text
            written[f"{folder_name}/{project.name}.vcxproj.filters"] = filters(project, folder_name)
            # the .vcxproj projects' ProjectReference items are their dependencies
            made.append((project.name, project_guid, []))
        written[f"{folder_name}/gtasa.sln"] = solution(version, made, "vcxproj")
    written.update(vs2002(paths))
    return written


# what's kept by hand, not written here: the canonical projects (ide/vs2025/, tools/project.py) and the precompiled
# headers' units they name (ide/pch/), #4817
CANONICAL = ("ide\\vs2025\\", "ide\\pch\\")


def canonical_problems():
    """What the canonical projects are missing or have that isn't there: every file of src/ is an item of gtasa's or
    renderware's (a new file is added to the project in Visual Studio, which this then copies into the other IDEs'),
    and every item is a file. Each problem a line."""
    items = {unit.path.lower(): unit for unit in canonical.items() if unit.project in ("gtasa", "renderware")
             and unit.kind in ("ClCompile", "ClInclude", "ResourceCompile", "MASM", "None")}
    problems = []
    for path in tracked("src"):
        relative = path.replace(BACKSLASH, "/")
        if relative.lower().endswith(PROJECT_FILES) and relative.lower() not in items:
            problems.append(f"{relative} isn't in ide/vs2025/gtasa.vcxproj or renderware.vcxproj: add it to the project")
    for key, unit in sorted(items.items()):
        if not os.path.exists(os.path.join(ROOT, *unit.path.split("/"))):
            problems.append(f"ide/vs2025/{unit.project}.vcxproj has {unit.path}, which isn't there")
    return problems


def main():
    check = "--check" in sys.argv
    stale = []
    expected = set()
    for name, text in outputs().items():
        path = os.path.join(IDE, *name.split("/"))
        expected.add(os.path.normcase(os.path.normpath(path)))
        if isinstance(text, bytes):
            data = text
        else:
            data = text.encode("cp1252" if name.endswith(".vcproj") else "utf-8")
        if os.path.exists(path) and open(path, "rb").read() == data:
            continue
        stale.append(name)
        if not check:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "wb") as f:
                f.write(data)
    # what git has of an earlier layout (a project or a file that isn't written any more); files of
    # the user's own (.user, .suo, .vs/) aren't git's
    for tracked_path in tracked("ide"):
        path = os.path.join(ROOT, *tracked_path.split(BACKSLASH))
        if tracked_path == "ide\\README.md" or tracked_path.startswith(CANONICAL) or not os.path.exists(path):
            continue
        if os.path.normcase(os.path.normpath(path)) not in expected:
            stale.append(tracked_path[len("ide\\"):].replace(BACKSLASH, "/") + " (not written any more)")
            if not check:
                os.remove(path)
    stale = [f"ide/{name}" for name in stale]
    # and link/lib/'s archives against the canonical projects' units (archives.problems)
    problems = canonical_problems() + archives.problems()
    # the libraries' prepared copies the IDE projects and build.py compile (thirdparty/prepared/, #4817)
    stale += libsource.write_copies(check)
    if check:
        for name in stale:
            print(f"{name} isn't what tools/gen-ide.py writes: run it again")
        for problem in problems:
            print(problem)
        sys.exit(1 if stale or problems else 0)
    for problem in problems:
        print(problem)
    if problems:
        sys.exit(1)
    print(f"wrote {len(stale)} files" if stale else "ide/ and thirdparty/prepared/ are up to date")


if __name__ == "__main__":
    main()
