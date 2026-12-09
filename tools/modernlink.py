"""The link of modern.py's objects into a non-matching gta_sa.exe for 32-bit Windows (#4684, #3741): `modern.py --link`.

What's linked is what link7.py --nonmatching links, with clang's objects in cl's place:

- **The objects**: the checked-in response file's (link/gta_sa.rsp) in its order, RenderWare's archives' members where
  the archive comes (link7.response_layout, #4869), every file of src/ as clang compiled it
  (modern.py's build/modern/obj/, by build.py's stem), src/'s three .asm files (RenderWare's x86 maths) and what's left
  in asm/ (HASP4's code and data) as ML writes them, the resources as build.py's rc.exe writes them with NONMATCHING
  defined (build/rsrc-nonmatching/gta_sa.res: the device selection dialog with the renderer's list, #4686; lld-link
  converts it itself, as cvtres would), and EXTRA_UNITS after them: the units only this build has.
- **libjpeg, libpng and zlib** compiled by clang from thirdparty/ (their original releases, #2745) with the game's
  patches applied: the files the matching build compiles (libsource.files, thirdparty/prepared/'s copies for libjpeg
  and libpng, #4817), and their tools/libraries/libraries.csv flags as clang's (thirdparty_objects):
  the members the response file and RenderWare's archives name, given as objects.
- **The libraries** as archives, searched as LINK searches them: d3dx9.lib, DirectInput's, QuickTime's and the GUID
  libraries from deps/, the import libraries of IMPORT_LIBRARIES (the Platform SDK's, DirectX 9's, Ogg Vorbis's and
  EAX's), DELAYIMP for /DELAYLOAD, and the C runtime last.
- **The C runtime is VC7's** LIBCMT and LIBCPMT, with OLDNAMES, as the cl 13 link has (CRT_LIBRARIES): modern.py's C++
  flags keep clang's objects to what VC7's runtime has (no thread-safe statics, no sized delete, no exceptions or
  RTTI), and src/ is written against VC7's headers. A modern CRT (the UCRT) would need VC7's STL and CRT headers
  replaced for every file, which only the x64 build does (#4473, #4559). The objects' own /DEFAULTLIB (clang's
  lower-case libcmt.lib, cl's LIBCMT.LIB) are dropped with /NODEFAULTLIB and the libraries given by path, which finds
  them on a file system that has case.
- **The renderers** (modernrender.py, #4688): the D3D9 units' objects are renamed copies, and RWMBR's OpenGL renderer
  and the dispatcher between them come after EXTRA_UNITS.
- **Every name is defined in src/**, as for LINK's links: a name an object asks for that nothing defines is an error
  for lld-link too, and it needs defining in src/. (Until #4873 such names were joined by /ALTERNATENAME to what the
  matching link had at their config/aliases/ label's address, as link7.py's weak externals did for LINK; none was
  left to join.)

The linker is LLVM's lld-link (--lld-link, GTASA_LLD_LINK, else lld-link on the PATH: the devenv has it; else the one
next to clang or in LLVM's Windows installer's folder, which has lld-link.exe, #4713), which reads cl's, VC6's, ML's and clang's objects and VC7's libraries. The flags are
link7.py's but for the original's layout (no /FIXED or /FILEALIGN: the image is relocatable, as a debugger or a mod
loader may want) and with /DEBUG's PDB next to the exe, for native debugging. /SAFESEH:NO, as ML's and VC7's objects
have no safe exception handler tables.

It writes build/modern/gta_sa.exe (build/modern-fixes/ with --fixes, build/modern-opt/ with --opt), its map and PDB,
and link.rsp, the command line, and the exe's symbols file from that map, gta_sa.symbols.txt (linksymbols.py, #4750).
"""
import collections
import os
import re
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build  # noqa: E402
import libraries  # noqa: E402
import libsource  # noqa: E402
import link7  # noqa: E402
import linksymbols  # noqa: E402
import modernrender  # noqa: E402
import vc7  # noqa: E402

ROOT = vc7.ROOT
# the units only this build links, after src/'s, as files of the repository modern.py compiles with src/'s flags (their
# own -I given in EXTRA_INCLUDES). The renderers (#4688) aren't among them: modernrender.py compiles those with the
# Linux port's flags
EXTRA_UNITS = []
EXTRA_INCLUDES = []
# VC7's C runtime and C++ library, and OLDNAMES (the CRT's names without their underscore, which clang's objects ask
# for as cl's do), given by path last
CRT_LIBRARIES = [os.path.join(vc7.VC7, "LIB", name) for name in ("LIBCMT.LIB", "LIBCPMT.LIB", "OLDNAMES.LIB")]
DELAYIMP = os.path.join(vc7.VC7, "LIB", "DELAYIMP.LIB")
# the start-up code: wincrt0.obj's WinMainCRTStartup, given as an object of its own ahead of the others. lld-link reads
# the libraries before it looks for the entry point, and LIBCMT's crt0.obj (mainCRTStartup) defines __amsg_exit too,
# which RenderWare's objects ask for first: crt0.obj would come in for it and clash with wincrt0.obj
STARTUP = "build\\intel\\mt_obj\\wincrt0.obj"
FLAGS = ["/NOLOGO", "/MACHINE:X86", "/SUBSYSTEM:WINDOWS", "/ENTRY:WinMainCRTStartup", "/BASE:0x400000",
         "/STACK:0x200000,0x1000", "/HEAP:0x200000,0x1000", "/OPT:NOREF", "/INCREMENTAL:NO", "/SAFESEH:NO", "/NODEFAULTLIB", "/ERRORLIMIT:0",
         "/DEMANGLE:NO",
         "/DELAYLOAD:d3d9.dll", "/DELAYLOAD:DINPUT8.dll", "/DELAYLOAD:DSOUND.dll", "/DELAYLOAD:DDRAW.dll"]
# the flags whose value is a path, quoted in the response file (run)
PATH_FLAGS = ("/OUT:", "/MAP:", "/PDB:")
# lld-link's undefined symbol error, with /DEMANGLE:NO: "undefined symbol: name"
UNDEFINED = re.compile(r"undefined symbol: (\S+)$", re.M)


def lld_link(given, clang=None):
    """The lld-link to run: given, GTASA_LLD_LINK, the PATH's, or the one next to clang or in LLVM's Windows
    installer's folder (vc7.llvm_tool)."""
    path = given or os.environ.get("GTASA_LLD_LINK") or vc7.llvm_tool("lld-link", clang)
    if not path or not shutil.which(path):
        sys.exit("no lld-link: install LLVM's lld (the devenv has it; LLVM's Windows installer has lld-link.exe), or "
                 "give --lld-link or GTASA_LLD_LINK")
    return path


def clang_flags(row):
    """A library of thirdparty/'s cl flags as its canonical project has them (libsource.matching), as clang's: its
    defines, /J and /TP. The rest (/O2, /G5, /Gy, /MT...) are cl's code generation, which clang's own flags stand for."""
    flags, cpp = [], False
    for flag in libsource.matching(row["library"]).flags:
        if flag.startswith("/D"):
            flags.append("-D" + flag[2:])
        elif flag == "/J":
            flags.append("-funsigned-char")
        elif flag == "/TP":
            cpp = True
    return flags, cpp


def thirdparty_objects(compile_flags, folder, wanted):
    """Compiles with clang the members wanted names ({library: {member}}) of the libraries of thirdparty/, from the
    files libsource.files gives (the matching build's: upstream's with the game's patches and headers), into
    folder/<library>/. Gives {(library, member): object}."""
    rows = libraries.libraries()
    found = {}
    for library, members in sorted(wanted.items()):
        row = rows[library]
        files = libsource.files(row)
        # its include folders' headers (libpng's zlib), next to its own files
        for include in libsource.matching(library).includes:
            for name, data in libsource.read_folder(include).items():
                if name.endswith(".h"):
                    files.setdefault(name, data)
        source = os.path.join(folder, library, "source")
        output = os.path.join(folder, library, "obj")
        shutil.rmtree(source, ignore_errors=True)
        os.makedirs(source)
        os.makedirs(output, exist_ok=True)
        for name, data in files.items():
            with open(os.path.join(source, name), "wb") as f:
                f.write(data)
        extra, cpp = clang_flags(row)
        jobs = []
        for member in sorted(members):
            name = libsource.source_name(member)
            if name not in files:
                sys.exit(f"{library} has no source {name}")
            target = os.path.join(output, member)
            jobs.append((member, compile_flags(cpp) + extra + [f"-I{source}", "-c", "-o", target,
                                                               os.path.join(source, name)]))
            found[library, member] = target
        for member, command in jobs:
            result = subprocess.run(command, capture_output=True, text=True, errors="replace")
            if result.returncode:
                print(result.stderr[-3000:], end="")
                sys.exit(f"{library}'s {libsource.source_name(member)} didn't compile with clang")
    return found


def assembled(source, folder):
    """A .asm file of src/ as ML writes it, into folder."""
    stem = source.replace("/", "_")[:-4]
    os.makedirs(folder, exist_ok=True)
    result = vc7.run("ML.EXE", vc7.ML_FLAGS + [f"/Fo{stem}.obj", vc7.winpath(os.path.join(ROOT, source))], folder)
    if result.returncode:
        sys.exit(result.stdout)
    return os.path.join(folder, stem + ".obj")


def inputs(objects_folder, output, compile_flags):
    """(objects, archives): what lld-link is given, in the checked-in response file's order (link7.response_layout,
    #4869), and the archives of deps/ it searches."""
    order, given_libraries = link7.response_layout()
    compiled = {}
    for name in os.listdir(objects_folder):
        if name.endswith(".obj"):
            compiled[name[:-4]] = os.path.join(objects_folder, name)
    asm_sources = {source.replace("/", "_")[:-4]: source for source in link7.ASM_SOURCES}
    rows = libraries.libraries()
    wanted = collections.defaultdict(set)
    for kind, *rest in order:
        if kind == "member":
            wanted[rest[0]].add(rest[1])
    thirdparty = thirdparty_objects(compile_flags, os.path.join(output, "thirdparty"), wanted)
    objects, used = [], set()
    # the libraries of deps/ the response file has but the import libraries (import_libraries), DELAYIMP and the C
    # runtime, which link() gives
    plain = {os.path.normcase(os.path.normpath(path)) for path in import_libraries() + [DELAYIMP] + CRT_LIBRARIES}
    archives = [path for path in given_libraries if os.path.normcase(os.path.normpath(path)) not in plain]
    for kind, *rest in order:
        if kind == "member":
            objects.append(thirdparty[rest[0], rest[1]])
        elif kind == "res":
            # the non-matching builds' resources: the device selection dialog with the renderer's choice (#4686)
            build.compile_resources(nonmatching=True)
            objects.append(os.path.join(build.RESOURCE_NONMATCHING_FOLDER, "gta_sa.res"))
        elif kind == "file":
            # asm/'s: HASP4's code and data, as ML wrote them for build.py
            objects.append(rest[0])
        elif kind == "asm":
            objects.append(assembled(asm_sources[rest[0]], os.path.join(output, "asm")))
        elif rest[0] in compiled:
            objects.append(compiled[rest[0]])
            used.add(rest[0])
        else:
            sys.exit(f"no object of clang's for {rest[0]} in {os.path.relpath(objects_folder, ROOT)}: run modern.py")
    for source in EXTRA_UNITS:
        stem = source.replace("/", "_").rsplit(".", 1)[0]
        objects.append(compiled[stem])
        used.add(stem)
    # the renderers (modernrender.py, #4688): the D3D9 units' objects as the D3D9 set's, and RWMBR's set after them
    d3d9 = [compiled[source.replace("/", "_").rsplit(".", 1)[0]] for source in modernrender.D3D9_UNITS]
    render = modernrender.objects(compile_flags(True)[0], compile_flags, objects_folder, output, d3d9,
                                  [path for path in objects if path not in d3d9])
    renamed = dict(zip(d3d9, render[:len(d3d9)]))
    objects = [renamed.get(path, path) for path in objects] + render[len(d3d9):]
    left = sorted(set(compiled) - used)
    if left:
        print(f"{len(left)} objects of clang's not linked, as the reference link has nothing of theirs: "
              f"{', '.join(left[:5])}{', ...' if len(left) > 5 else ''}")
    return objects, archives


def startup(output):
    """LIBCMT's STARTUP member, written into output."""
    for name, data in libraries.members(CRT_LIBRARIES[0]):
        if name == STARTUP:
            path = os.path.join(output, "wincrt0.obj")
            with open(path, "wb") as f:
                f.write(data)
            return path
    sys.exit(f"{os.path.relpath(CRT_LIBRARIES[0], ROOT)} has no {STARTUP}")


# the import libraries LINK takes the game's imports from, by folder of deps/ (imports.py's until #4886)
IMPORT_LIBRARIES = [
    ("vc7/PLATFORMSDK/lib", ["AdvAPI32.Lib", "Gdi32.Lib", "Kernel32.Lib", "Ole32.Lib", "User32.Lib", "WinMM.Lib",
                             "WS2_32.Lib"]),
    ("dx90bsdk/sdk/Lib", ["d3d9.lib", "ddraw.lib", "dinput8.lib", "dsound.lib"]),
    ("oggvorbis-win32sdk-1.0.1/lib", ["vorbisfile.lib"]),
    ("eax-unified/lib", ["eax.lib"]),
]


def import_libraries():
    return [os.path.join(ROOT, "deps", folder, name) for folder, names in IMPORT_LIBRARIES for name in names]


def run(linker, objects, libraries_, flags, output):
    rsp = os.path.join(output, "link.rsp")
    # every path in quotes, a flag's too (/OUT:"C:\Users\A Name\..."): a folder may have spaces. UTF-8, which lld-link
    # reads a response file as, whatever the host's code page
    quoted = [f'{flag.split(":", 1)[0]}:"{flag.split(":", 1)[1]}"' if flag.startswith(PATH_FLAGS) else flag
              for flag in flags]
    with open(rsp, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(quoted + [f'"{path}"' for path in objects + libraries_]) + "\n")
    result = subprocess.run([linker, "@" + rsp], capture_output=True, text=True, errors="replace")
    return result.returncode, result.stdout + result.stderr


def without_type_servers(libraries_, output):
    """libraries_, each that has a PDB of its name beside it given as a copy in output's lib folder instead. VC7's
    LIBCMT.LIB and LIBCPMT.LIB were compiled with /Zi, their objects' types in a PDB of the library's name
    (f:\\vs70builds\\...\\libcmt.pdb), which lld-link also looks for beside the library: on Windows, which matches file
    names without case, it finds deps\\vc7\\LIB\\LIBCMT.PDB (deps/ made from the original downloads or an install
    keeps it; the prepared zip leaves .pdb files out), a VS.NET 2002 PDB it can't read, and stops ("Type server does not
    have TPI stream", #4713, tried on Windows). Elsewhere the name's case keeps it from being found, and the debug
    information is left out with a warning, as it is from the copy."""
    folder = os.path.join(output, "lib")
    given = []
    for path in libraries_:
        if os.path.exists(os.path.splitext(path)[0] + ".pdb"):
            os.makedirs(folder, exist_ok=True)
            copy = os.path.join(folder, os.path.basename(path))
            if not os.path.exists(copy) or os.path.getmtime(copy) < os.path.getmtime(path):
                shutil.copy2(path, copy)
            path = copy
        given.append(path)
    return given


def link(linker, objects_folder, output, compile_flags):
    """Links build/modern's objects into output/gta_sa.exe."""
    if not os.path.exists(os.path.join(build.RESOURCE_FOLDER, "gta_sa.res")):
        sys.exit("no build/rsrc/gta_sa.res: run tools/build.py first")
    objects, archives = inputs(objects_folder, output, compile_flags)
    objects.insert(0, startup(output))
    libs = without_type_servers(link7.library_order([], archives + import_libraries(), True) + [DELAYIMP] +
                                CRT_LIBRARIES, output)
    exe = os.path.join(output, "gta_sa.exe")
    flags = FLAGS + [f"/OUT:{exe}", f"/MAP:{exe[:-4]}.map", "/DEBUG", f"/PDB:{exe[:-4]}.pdb"]
    code, log = run(linker, objects, libs, flags, output)
    with open(os.path.join(output, "link.log"), "w") as f:
        f.write(log)
    if code:
        print(build.tail(log, 3000), end="")
        names = sorted(set(UNDEFINED.findall(log)))
        if names:
            sys.exit(f"lld-link failed: {len(names)} names nothing defines, which need defining in src/")
        sys.exit("lld-link failed")
    warnings = [line for line in log.splitlines() if "warning" in line]
    print(f"linked {os.path.relpath(exe, ROOT)} ({len(objects)} objects, {len(warnings)} warnings in link.log)")
    # its symbols file, from its own map (#4750)
    if not linksymbols.run(exe):
        sys.exit(1)
    return exe
