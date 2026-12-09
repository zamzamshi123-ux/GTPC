#!/usr/bin/env python3
r"""Compiles the game and RenderWare with a modern compiler, for debugging and modding (#3741). Nothing is linked.

usage: modern.py [--x64 [--crt DIR ...]] [--fixes] [--clang PATH] [--jobs N] [--syntax-only] [--errors N] [--verbose] [--show] [FILE ...]
       modern.py --link [--opt] [--fixes] [--lld-link PATH] [--clang PATH] [--jobs N]
       modern.py --link --x64 [--msvc DIR] [--winsdk DIR [--winsdk-version V]] [--opt] [--fixes] [...]

Every .cpp and .c of src/ (or the files given) is compiled by clang as a Windows x86 compiler, `--target
i686-pc-windows-msvc` with Microsoft's extensions and a modern MSVC's language rules (-fms-compatibility-version), against
the same headers build.py gives cl: src/, RenderWare's SDK headers and deps/'s VC7, Platform SDK and DirectX 9 headers
(vc7.SYSTEM_INCLUDES), never the installed Visual Studio's or Windows SDK's. The game's files get build.py's char
unsigned (/J) and its precompiled header as a forced include, and every file NONMATCHING. C++ is compiled so that the
objects need nothing VC7's LIBCMT doesn't have (CPP_FLAGS). The objects go to build/modern/obj/, and
build/modern/report.tsv has each file's result: compiles (no warnings), warnings, or errors, with the counts and its
first error. It prints the totals, the most common errors and the warnings' flags, and exits 1 if any file failed.
--show prints the command lines instead, for an IDE or a script of one's own.

The matching build doesn't use any of it: cl 13 and VC6 still compile what's linked, and a fix made for clang must
leave what they compile unchanged. ide/README.md says how a modder uses it and what a full modern link still needs.

--x64 compiles the same files for x86-64 instead (`--target x86_64-pc-windows-msvc`, #4421) into build/modern-x64/, as a
port build (GTA_PORT defined: the switch no matching build defines), with clang's 64-bit warnings on (X64_FLAGS:
pointers cast to and from narrower integers, 64-bit values made 32-bit), and writes every file's diagnostics to
build/modern-x64/diagnostics.txt: the port's inventory of what isn't 64-bit clean.

--fixes defines GTA_FIXES as well: the fixes of PC's own bugs, which no matching build has (docs/decompiling.md,
"Fixes (GTA_FIXES)"; build.py --nonmatching --fixes for cl's non-matching build).

--link (#4684) compiles every file and links them with lld-link into build/modern/gta_sa.exe, a non-matching exe for
32-bit Windows that runs with PC's own D3D9 renderer, DirectSound and DirectInput: tools/modernlink.py says what's
linked and how (VC7's LIBCMT is its C runtime). It has OpenGL too, the Linux port's RWMBR renderer, chosen in the
device selection dialog (#4688): tools/modernrender.py builds it. It needs tools/build.py run first, whose rc.exe gives the
resources (the objects' order is link/gta_sa.rsp's). With --fixes, the objects and the exe go to
build/modern-fixes/ instead, so both builds can be kept.

--link compiles at clang's -O0, for native debugging. --opt (#4714) compiles at -O2 instead (with the same debug
information), into build/modern-opt/ (build/modern-opt-fixes/ with --fixes): the optimised exe, checked at run time.
OPT_FLAGS has what clang's optimiser may not take advantage of in the game's code, each with its evidence.

--link --x64 (#4835) builds the 64-bit Windows exe instead: the IDE's Normal x64 (ide/vs2025's Normal|x64 units and
settings, tools/project.py) compiled by clang and linked by lld-link against MSVC's x64 C runtime and the Windows
SDK's import libraries, with the same three renderers, into build/modern-x64-link/ (build/modern-x64-opt/ with --opt,
-fixes added with --fixes). tools/modernx64.py says what's compiled and linked and where MSVC and the SDK are found
(--msvc, --winsdk; on Windows as MSBuild finds them).

An x64 build compiles against a modern C runtime's headers (#4473): VC7's LIBCMT has no x64 build, so a 64-bit link
takes a modern CRT, and VC7's headers fall short for x64 (SETJMP.H has no x64 jmp_buf, which rtpng.c's png_struct
holds). --crt (or GTASA_CRT, folders separated by os.pathsep) gives its include folders, which come ahead of VC7's:
Visual Studio 2022's `VC\Tools\MSVC\<version>\include` and the Windows SDK's `Include\<version>\ucrt`. Without
--crt, wine's own (`include/wine/msvcrt` next to the `wine` on the PATH: the devenv has it) is taken, a CRT of C
headers only. A CRT without its C++ library (no <new> in its folders, as wine's) is given to the C files only, as
VC7's C++ library is written for VC7's CRT headers: the game's .cpp files keep VC7's. `--crt none` keeps VC7's
everywhere.

On Linux and macOS the headers' file names are matched without case, as cl matches them on Windows (VC7's are upper
case: `<assert.h>` is ASSERT.H): clang is given a VFS overlay of the include folders that's case-insensitive.

On Windows (#4713) it runs with Python for Windows and LLVM's own installer: clang.exe, lld-link.exe and
llvm-objcopy.exe are taken from the PATH, else from the installer's folder (its registry key's, or
%ProgramFiles%\LLVM\bin), and no overlay is needed. deps/'s VC7 tools (ML, RC) run directly, and nothing else of
Visual Studio's is needed. No IDE project runs it: their Normal configuration is the IDE's own compiler, with nothing
else run (ide/README.md).
"""
import argparse
import collections
import concurrent.futures
import json
import os
import re
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build
import modernlink
import modernx64
import vc7

ROOT = vc7.ROOT
SRC = os.path.join(ROOT, "src")
OUTPUT = os.path.join(ROOT, "build", "modern")
REPORT = os.path.join(OUTPUT, "report.tsv")
OVERLAY = os.path.join(OUTPUT, "headers.yaml")
# deps/'s headers with what a modern compiler refuses in them fixed, written by fixed_headers() ahead of the others
FIXED = os.path.join(OUTPUT, "include")
PRECOMPILED = os.path.join(SRC, "Game", "precompiled.h")
# Visual Studio 2022's compiler (17.10) as the one being stood in for: _MSC_VER 1940, and its language rules
MSVC_VERSION = "19.40"
FLAGS = ["--target=i686-pc-windows-msvc", "-fms-extensions", "-fms-compatibility",
         f"-fms-compatibility-version={MSVC_VERSION}", "-DNONMATCHING",
         # RenderWare's headers' own switch for their one __asm clang can't read (rwplcore.h's RwFastRealToUInt32Inline,
         # `DWord Ptr`): its C form instead
         "-DNOASM",
         # the include folders' names are matched without case (write_overlay), so a header's case doesn't matter
         "-Wno-nonportable-include-path",
         # narrowing in braces (skeleton.cpp's key tables, clouds.cpp's RwRGBA, garages.cpp's case -2) is cl 13's text,
         # which MSVC 2022 takes with warnings (C4838, C4305, C4309): clang's errors are made warnings to match
         "-Wno-error=c++11-narrowing",
         # the game reads one type through a pointer to another all over, which cl never took advantage of (the Linux
         # port's switch too)
         "-fno-strict-aliasing",
         # the headers are deps/'s, not a Visual Studio or Windows SDK clang would look for (nor its INCLUDE variable)
         "-nostdlibinc",
         # cl's diagnostics are what an IDE's error list reads; one line each, without the source line under it
         "-fdiagnostics-format=msvc", "-fno-caret-diagnostics", "-fno-color-diagnostics"]
# C++14, MSVC 2022's default, without what needs a newer CRT than VC7's LIBCMT, which a link would take: thread-safe
# statics' _Init_thread_header and its TLS, C++14's sized operator delete (??3@YAXPAXI@Z), and the unwinding tables'
# __CxxFrameHandler3 (VC7's is __CxxFrameHandler; the game throws and catches nothing, and VC7's STL headers leave out
# their try blocks without _CPPUNWIND). And no RTTI, as cl 13's default (build.py gives no /GR). -fno-strict-return:
# cl returns what's in eax from a non-void function that ends without a return (AEVorbisDecoder.cpp's vorbisCloseCB,
# whose original returns what Close leaves there), where clang's C++ takes the end as unreachable and traps (ud2), as
# the Linux port found (port/linux/CMakeLists.txt)
CPP_FLAGS = ["-xc++", "-std=c++14", "-fno-threadsafe-statics", "-fno-sized-deallocation", "-fno-exceptions",
             "-fno-rtti", "-fno-strict-return"]
# a C pointer passed as another type's (d3d9device.c's RwUInt32 * as a DWORD *, effectPipesD3D9.c's DWORD tables as
# RwUInt32 *: the same 32 bits to cl) is a warning to cl and to clang 21 (the devenv's), an error to clang 23 (LLVM's
# Windows installer 23.1.7, #4713): made a warning again
C_FLAGS = ["-xc", "-Wno-error=incompatible-pointer-types"]
# --x64 (#4421): a port build (GTA_PORT: what src/ changes for the ports, never defined by a matching build), and what
# isn't 64-bit clean in it: a pointer held in or made from a 32-bit integer, and a 64-bit value (size_t, a pointer
# difference) stored in a 32-bit one
X64_TARGET = "--target=x86_64-pc-windows-msvc"
# RWINT32FROMFLOAT: the SDK's own switch for rwplcore.h's other __asm, int32fromreal's x87 fistp in truncating mode,
# which leaves RwInt32FromRealMacro its C cast, the same truncation (#4472: a port build has no __asm; with NOASM
# above, none is left in RenderWare's headers)
X64_FLAGS = ["-DGTA_PORT", "-DRWINT32FROMFLOAT", "-Wpointer-to-int-cast", "-Wint-to-pointer-cast",
             "-Wvoid-pointer-to-int-cast", "-Wshorten-64-to-32"]
# build.py's GAME_FLAGS: the game's char is unsigned
GAME_FLAGS = ["-funsigned-char"]
# --x64's modern CRT (modern_crt()): its folders ahead of VC7's, the ones after every other (what it includes that
# deps/'s headers don't have: wine's msvcrt headers take <sal.h> from wine's windows folder), and whether the C++ files
# get it too (it has a C++ library)
CRT = []
CRT_AFTER = []
CRT_CPP = False
# --link --opt (#4714): clang's -O2. -fno-strict-aliasing and -fno-strict-return (FLAGS, CPP_FLAGS) keep the two kinds
# of undefined behaviour cl never took advantage of out of its reach, as the Linux port does
# (port/linux/CMakeLists.txt); add others here only with a run's evidence. -fno-builtin-exp2: the optimiser makes
# pow(2, x) a call of C99's exp2, which VC7's LIBCMT hasn't got (the link's _exp2)
OPT_FLAGS = ["-O2", "-fno-builtin-exp2"]
# --link: CodeView debug information, for the PDB lld-link writes (a debugger on Windows, winedbg)
DEBUG_INFO = []
DIAGNOSTIC = re.compile(r"^(.*?)\((\d+)(?:,\d+)?\)\s*: (warning|error|fatal error): (.*)$")


def real_clang(clang):
    """The clang binary itself: a wrapper (nix's cc-wrapper) adds its host's flags, -fPIC, which the Windows target
    refuses. clang --version names the folder it's really in."""
    result = subprocess.run([clang, "--version"], capture_output=True, text=True, errors="replace")
    match = re.search(r"^InstalledDir: (.+)$", result.stdout, re.M)
    if match:
        for name in ("clang.exe", "clang"):
            path = os.path.join(match.group(1).strip(), name)
            if os.path.isfile(path):
                return path
    return clang


def sources(link=False):
    """Every .cpp and .c of src/, in a fixed order; for --link, modernlink.EXTRA_UNITS after them."""
    found = []
    for folder, _, names in os.walk(SRC):
        found += [os.path.join(folder, name) for name in names if name.endswith((".cpp", ".c"))]
    extra = [os.path.join(ROOT, *path.split("/")) for path in modernlink.EXTRA_UNITS] if link else []
    return sorted(found) + extra


# (system header, its text, what a modern compiler takes instead): what of deps/'s headers clang refuses, made a copy of
# in FIXED at each run, as deps/ isn't ours to change. Each changes no meaning
HEADER_FIXES = [
    # VC7's STL: npos's initialiser casts to a dependent type with no typename, which modern compilers refuse (cl 13
    # takes it, and its declaration three lines up has the typename commented out)
    (os.path.join(vc7.VC7, "INCLUDE", "XSTRING"), "\t\t\t(basic_string<_Elem, _Traits, _Alloc>::size_type)(-1);",
     "\t\t\t(typename basic_string<_Elem, _Traits, _Alloc>::size_type)(-1);"),
    # VC7's x86 va_start is the address of the last named parameter plus its size, which only works where the
    # arguments stay in their stack slots. At -O2 (--opt, #4714) clang inlines a variadic function using it (the
    # Windows renderers' port_snprintf, win32_compat.h) and the address points at whatever is next on the caller's
    # stack: BuildVertexSource's `VTX("Out_Tex0 = %s;", texSrcBuffer)` gave _output the buffer's text as the %s
    # pointer, a fault on OpenGL's and Vulkan's first shader. clang's builtins instead (its va_list on this target is
    # a char *, as VC7's, so a va_list still goes to LIBCMT's _vsnprintf as it is)
    (os.path.join(vc7.VC7, "INCLUDE", "STDARG.H"),
     "#define va_start(ap,v)  ( ap = (va_list)_ADDRESSOF(v) + _INTSIZEOF(v) )\r\n"
     "#define va_arg(ap,t)    ( *(t *)((ap += _INTSIZEOF(t)) - _INTSIZEOF(t)) )\r\n"
     "#define va_end(ap)      ( ap = (va_list)0 )\r\n",
     "#define va_start(ap,v)  __builtin_va_start(ap, v)\r\n"
     "#define va_arg(ap,t)    __builtin_va_arg(ap, t)\r\n"
     "#define va_end(ap)      __builtin_va_end(ap)\r\n"),
]


def fixed_headers(folder=None):
    """Writes HEADER_FIXES' copies into folder (FIXED), under the names they have in deps/. vkspirv.py's VC7 build of
    its host program takes them too."""
    folder = folder or FIXED
    os.makedirs(folder, exist_ok=True)
    for path, old, new in HEADER_FIXES:
        # latin-1 both ways: the bytes as they are, whatever the host's own encoding (Windows' is a code page)
        with open(path, newline="", encoding="latin-1") as f:
            text = f.read()
        if old not in text:
            sys.exit(f"{os.path.relpath(path, ROOT)} isn't the one modern.py knows: {old.strip()!r} isn't in it")
        with open(os.path.join(folder, os.path.basename(path)), "w", newline="", encoding="latin-1") as f:
            f.write(text.replace(old, new))


def wine_crt():
    """wine's msvcrt headers, next to the `wine` on the PATH (its include/wine/msvcrt, with include/wine/windows for
    what they include of the Windows headers), or None."""
    wine = shutil.which("wine")
    if not wine:
        return None
    include = os.path.join(os.path.dirname(os.path.dirname(os.path.realpath(wine))), "include", "wine")
    if not os.path.isfile(os.path.join(include, "msvcrt", "setjmp.h")):
        return None
    return [os.path.join(include, "msvcrt")], [os.path.join(include, "windows")]


def has_cpp_library(folders):
    """Whether a CRT's folders have a C++ library: its <new>, as MSVC's include folder has (wine's has none)."""
    return any(name.lower() == "new" for folder in folders for name in os.listdir(folder))


def modern_crt(given):
    """Sets CRT, CRT_AFTER and CRT_CPP from --crt's folders (or GTASA_CRT's, or wine's), and says what they are."""
    global CRT, CRT_AFTER, CRT_CPP
    if not given and os.environ.get("GTASA_CRT"):
        given = [path for path in os.environ["GTASA_CRT"].split(os.pathsep) if path]
    if given == ["none"]:
        return "none: VC7's headers (rtpng.c's setjmp.h has no x64 jmp_buf in them)"
    if given:
        for path in given:
            if not os.path.isdir(path):
                sys.exit(f"--crt: {path} isn't a folder")
        CRT, what = [os.path.abspath(path) for path in given], "given"
        # a wine's msvcrt folder takes <sal.h> from the windows folder beside it, after deps/'s headers
        CRT_AFTER = [os.path.join(os.path.dirname(path), "windows") for path in CRT
                     if os.path.basename(path) == "msvcrt"
                     and os.path.isfile(os.path.join(os.path.dirname(path), "windows", "sal.h"))]
    else:
        found = wine_crt()
        if not found:
            sys.exit("--x64 needs a modern CRT's headers (VC7's SETJMP.H has no x64 jmp_buf): give --crt (Visual "
                     "Studio 2022's include and the Windows SDK's ucrt folders), or put wine on the PATH, or --crt none")
        (CRT, CRT_AFTER), what = found, "wine's"
    CRT_CPP = has_cpp_library(CRT)
    return (f"{what}, {os.pathsep.join(CRT)}" +
            ("" if CRT_CPP else " (no C++ library in it: the C files only, the C++ files keep VC7's)"))


def is_renderware(source):
    return build.RENDERWARE in os.path.relpath(source, ROOT).replace(os.sep, "/").split("/")


def include_folders(source=None):
    """(src/, the other folders): build.py's -I folders, then cl's INCLUDE ones in its order, with --x64's modern CRT
    ahead of them where a source gets it (any source when none is given). All but src/ are given as system headers, so
    that what clang warns of in deps/'s headers isn't counted."""
    crt = CRT if source is None or CRT_CPP or source.endswith(".c") else []
    after = CRT_AFTER if crt else []
    return build.INCLUDES[:1], build.INCLUDES[1:] + [FIXED] + crt + list(vc7.SYSTEM_INCLUDES) + after


def write_overlay():
    """A VFS overlay giving clang every header of the include folders without case, as Windows does (not needed there:
    None). Each folder is a directory of the overlay with its files listed, as a remapped directory would be looked
    up with the case it has on disk."""
    if vc7.WINDOWS:
        return None

    def directory(path, name):
        contents = []
        for entry in sorted(os.listdir(path)):
            full = os.path.join(path, entry)
            if os.path.isdir(full):
                contents.append(directory(full, entry))
            elif os.path.isfile(full):
                contents.append({"type": "file", "name": entry, "external-contents": full})
        # a root by its full path, a folder in it by its own name (VC7's SYS, for <sys/types.h>)
        return {"type": "directory", "name": name, "contents": contents}

    local, system = include_folders()
    roots = [directory(path, path) for path in local + system]
    os.makedirs(OUTPUT, exist_ok=True)
    with open(OVERLAY, "w") as f:
        json.dump({"version": 0, "case-sensitive": "false", "roots": roots}, f)
    return OVERLAY


def command(clang, source, overlay, syntax_only):
    """clang's command line for a file of src/."""
    local, system = include_folders(source)
    flags = [clang] + FLAGS + (C_FLAGS if source.endswith(".c") else CPP_FLAGS)
    if not is_renderware(source):
        flags += GAME_FLAGS
        if source.endswith(".cpp"):
            flags += ["-include", PRECOMPILED]
    if overlay:
        flags += ["-ivfsoverlay", overlay]
    flags += [f"-I{path}" for path in local]
    if os.path.relpath(source, ROOT).replace(os.sep, "/") in modernlink.EXTRA_UNITS:
        flags += [f"-I{os.path.join(ROOT, *path.split('/'))}" for path in modernlink.EXTRA_INCLUDES]
    for path in system:
        flags += ["-isystem", path]
    if syntax_only:
        return flags + ["-fsyntax-only", source]
    stem = os.path.relpath(source, ROOT).replace(os.sep, "_").replace("/", "_").rsplit(".", 1)[0]
    if DEBUG_INFO:
        flags += DEBUG_INFO
    return flags + ["-c", "-o", os.path.join(OUTPUT, "obj", stem + ".obj"), source]


def library_command(clang, overlay, cpp):
    """clang's command line for a library of thirdparty/ (modernlink.thirdparty_objects): FLAGS and the system
    headers, without the game's own folder or flags."""
    flags = [clang] + FLAGS + (CPP_FLAGS if cpp else C_FLAGS)
    if overlay:
        flags += ["-ivfsoverlay", overlay]
    for path in include_folders()[1]:
        flags += ["-isystem", path]
    return flags


def compile_one(clang, source, overlay, syntax_only):
    """(source, warnings, errors, first error, clang's output)."""
    result = subprocess.run(command(clang, source, overlay, syntax_only), capture_output=True, text=True,
                            errors="replace")
    warnings, errors = [], []
    for line in result.stderr.splitlines():
        match = DIAGNOSTIC.match(line)
        if match:
            (errors if "error" in match.group(3) else warnings).append(line)
    if result.returncode and not errors:
        errors.append(result.stderr.strip().splitlines()[-1] if result.stderr.strip() else f"exit {result.returncode}")
    return source, warnings, errors, result.stderr


def kind(line):
    """An error or warning without its place and names, to count the common ones."""
    match = DIAGNOSTIC.match(line)
    text = match.group(4) if match else line
    return re.sub(r"'[^']*'", "'_'", text)


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("files", nargs="*", help="files of src/ (default: all of them)")
    parser.add_argument("--x64", action="store_true", help="compile for x86-64 into build/modern-x64/ (#4421)")
    parser.add_argument("--fixes", action="store_true", help="define GTA_FIXES: the fixes of PC's own bugs")
    parser.add_argument("--crt", action="append", metavar="DIR",
                        help="--x64: a modern CRT's include folder, ahead of VC7's (default: GTASA_CRT, else wine's; "
                             "none: VC7's)")
    parser.add_argument("--link", action="store_true",
                        help="compile everything and link it with lld-link into build/modern/gta_sa.exe (#4684)")
    parser.add_argument("--opt", action="store_true",
                        help="--link: compile at -O2 into build/modern-opt/ (default -O0, for debugging; #4714)")
    parser.add_argument("--msvc", help="--link --x64: MSVC's toolset folder, VC\\Tools\\MSVC\\<version> (default: "
                                       "GTASA_MSVC, VCToolsInstallDir, else vswhere's on Windows)")
    parser.add_argument("--winsdk", help="--link --x64: the Windows SDK's folder, Windows Kits\\10 (default: GTASA_WINSDK, "
                                         "WindowsSdkDir, else its registry key on Windows)")
    parser.add_argument("--winsdk-version", help="--link --x64: the SDK version (default: the newest with x64 libraries)")
    parser.add_argument("--lld-link", help="--link: the lld-link to run (default: GTASA_LLD_LINK, else the PATH's, else "
                                           "the one next to clang)")
    parser.add_argument("--clang", default=os.environ.get("GTASA_CLANG"),
                        help="the clang to run (default: GTASA_CLANG, else clang on the PATH, else LLVM's Windows "
                             "installer's: its registry key's or install location's folder, or "
                             "%%ProgramFiles%%\\LLVM\\bin)")
    parser.add_argument("--jobs", type=int, default=os.cpu_count() or 4)
    parser.add_argument("--syntax-only", action="store_true", help="check the files, without writing objects")
    parser.add_argument("--errors", type=int, default=15, help="how many of the most common errors to print")
    parser.add_argument("--verbose", action="store_true", help="print each failing file's diagnostics")
    parser.add_argument("--show", action="store_true", help="print each file's clang command line, and compile nothing")
    args = parser.parse_args()

    global OUTPUT, REPORT, OVERLAY, FIXED, FLAGS, DEBUG_INFO
    if (args.msvc or args.winsdk or args.winsdk_version) and not (args.link and args.x64):
        sys.exit("--msvc, --winsdk and --winsdk-version are for --link --x64")
    if args.link and args.x64:
        if args.files or args.syntax_only or args.show or args.crt:
            sys.exit("--link --x64 compiles and links the Normal|x64 project's units: no files, --syntax-only, --show "
                     "or --crt (its headers are --msvc's and --winsdk's)")
        given = args.clang or vc7.llvm_tool("clang")
        if not given or not shutil.which(given):
            sys.exit(f"{given or 'clang'} isn't there: install clang or give --clang or GTASA_CLANG")
        clang = real_clang(given)
        return modernx64.build_exe(clang, modernlink.lld_link(args.lld_link, clang), args, OPT_FLAGS)
    if args.link:
        if args.files or args.syntax_only or args.show:
            sys.exit("--link compiles and links every file for x86: no files, --syntax-only or --show")
        DEBUG_INFO = ["-g", "-gcodeview"]
        # osw.cpp's renderer choice calls the renderers' dispatcher, which only this link has (modernrender.py, #4688)
        FLAGS = FLAGS + ["-DGTASA_RENDER_SETS"]
        if args.opt:
            FLAGS = FLAGS + OPT_FLAGS
        if args.fixes or args.opt:
            suffix = ("-opt" if args.opt else "") + ("-fixes" if args.fixes else "")
            OUTPUT = os.path.join(ROOT, "build", "modern" + suffix)
            REPORT = os.path.join(OUTPUT, "report.tsv")
            OVERLAY = os.path.join(OUTPUT, "headers.yaml")
            FIXED = os.path.join(OUTPUT, "include")
    elif args.lld_link or args.opt:
        sys.exit("--lld-link and --opt are for --link")
    if args.x64:
        OUTPUT = os.path.join(ROOT, "build", "modern-x64")
        REPORT = os.path.join(OUTPUT, "report.tsv")
        OVERLAY = os.path.join(OUTPUT, "headers.yaml")
        FIXED = os.path.join(OUTPUT, "include")
        FLAGS = [X64_TARGET] + FLAGS[1:] + X64_FLAGS
        crt = modern_crt(args.crt)
    elif args.crt:
        sys.exit("--crt is for --x64: the x86 build's CRT is VC7's LIBCMT")
    if args.fixes:
        FLAGS = FLAGS + ["-DGTA_FIXES"]
    given = args.clang or vc7.llvm_tool("clang")
    if not given or not shutil.which(given):
        sys.exit(f"{given or 'clang'} isn't there: install clang (any recent one; on Windows LLVM's installer, which "
                 "this finds in its own folder) or give --clang or GTASA_CLANG")
    clang = real_clang(given)
    if args.link:
        linker = modernlink.lld_link(args.lld_link, clang)
    files = [os.path.abspath(path) for path in args.files] or sources(args.link)
    os.makedirs(os.path.join(OUTPUT, "obj"), exist_ok=True)
    fixed_headers()
    overlay = write_overlay()
    if args.x64 and not args.show:
        print(f"modern CRT: {crt}")
    if args.show:
        for source in files:
            print(subprocess.list2cmdline(command(clang, source, overlay, args.syntax_only)))
        return 0

    results = []
    with concurrent.futures.ThreadPoolExecutor(args.jobs) as pool:
        for result in pool.map(lambda source: compile_one(clang, source, overlay, args.syntax_only), files):
            results.append(result)
            if args.verbose and result[2]:
                print(result[3], end="")

    counts = collections.Counter()
    common = collections.Counter()
    flags = collections.Counter()
    with open(REPORT, "w", newline="") as f:
        f.write("file\tresult\twarnings\terrors\tfirst error\n")
        for source, warnings, errors, _ in results:
            status = "errors" if errors else "warnings" if warnings else "compiles"
            counts[status] += 1
            common.update(set(kind(line) for line in errors))
            flags.update(set(re.findall(r"\[(-W[^\],]+)", "\n".join(warnings))))
            first = errors[0].replace("\t", " ") if errors else ""
            f.write(f"{os.path.relpath(source, ROOT)}\t{status}\t{len(warnings)}\t{len(errors)}\t{first}\n")
    if args.x64:
        with open(os.path.join(OUTPUT, "diagnostics.txt"), "w", newline="") as f:
            for _, _, _, output in results:
                f.write(output)
    print(f"{len(results)} files: {counts['compiles']} compile, {counts['warnings']} compile with warnings, "
          f"{counts['errors']} don't compile ({os.path.relpath(REPORT, ROOT)})")
    for text, count in common.most_common(args.errors):
        print(f"  {count:4} files: {text}")
    if flags:
        print("warnings: " + ", ".join(f"{flag} ({count} files)" for flag, count in flags.most_common()))
    if counts["errors"]:
        return 1
    if args.link:
        modernlink.link(linker, os.path.join(OUTPUT, "obj"), OUTPUT,
                        lambda cpp: library_command(clang, overlay, cpp) + (DEBUG_INFO if DEBUG_INFO else []))
    return 0


if __name__ == "__main__":
    sys.exit(main())
