"""Runs the VS.NET 2002 toolchain from deps/, and RenderWare's VC6 compiler: directly on Windows, through wine elsewhere."""
import os
import subprocess
import sys
import threading
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VC7 = os.path.join(ROOT, "deps", "vc7")
# VC6 SP5 with the Processor Pack, RenderWare's compiler: only its BIN, as it takes VC7's headers
VC6 = os.path.join(ROOT, "deps", "vc6")
WINDOWS = sys.platform == "win32"
# seconds wine's server outlives its last client: a fresh one per tool costs about 4.6 s, more than what most compiles take
LINGER = 300
_server = threading.Lock()
_serving = False


def split_flags(text):
    """--flags' text as compiler arguments, split as a shell would but for backslashes, which are kept: on Windows they
    are the paths' own (shlex.split turned /FIC:\\a\\b.h into /FIC:ab.h). Quotes group a path with spaces."""
    import shlex
    lexer = shlex.shlex(text, posix=True)
    lexer.whitespace_split = True
    lexer.escape = ""
    return list(lexer)


def winpath(path):
    if WINDOWS:
        return path
    return "Z:" + os.path.abspath(path).replace("/", "\\")


def llvm_folders():
    """Where LLVM's Windows installer puts its tools (clang.exe, lld-link.exe, llvm-objcopy.exe), for the modern
    builds (modern.py, #4713): the folder its registry key names (HKLM\\SOFTWARE\\LLVM\\LLVM, the NSIS installer's,
    LLVM-<version>-win64.exe up to LLVM 22), then the install location of an "LLVM" in Windows' list of installed
    programs (the MSI's, LLVM-<version>-win64.msi since LLVM 23, which writes no key of its own: its uninstall entry's
    InstallLocation, #4713 tried on Windows with 23.1.7 in a folder of its own), then %ProgramFiles%\\LLVM\\bin, both
    installers' default. Neither installer changes the PATH unless asked. None elsewhere."""
    if not WINDOWS:
        return []
    folders = []
    try:
        import winreg
        for view in (winreg.KEY_WOW64_64KEY, winreg.KEY_WOW64_32KEY):
            try:
                with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\LLVM\LLVM", 0,
                                    winreg.KEY_READ | view) as key:
                    folders.append(os.path.join(winreg.QueryValueEx(key, "")[0], "bin"))
            except OSError:
                pass
        uninstall = r"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall"
        for root, view in ((winreg.HKEY_LOCAL_MACHINE, winreg.KEY_WOW64_64KEY),
                           (winreg.HKEY_LOCAL_MACHINE, winreg.KEY_WOW64_32KEY), (winreg.HKEY_CURRENT_USER, 0)):
            try:
                with winreg.OpenKey(root, uninstall, 0, winreg.KEY_READ | view) as programs:
                    for i in range(winreg.QueryInfoKey(programs)[0]):
                        try:
                            with winreg.OpenKey(programs, winreg.EnumKey(programs, i)) as program:
                                if winreg.QueryValueEx(program, "DisplayName")[0] == "LLVM":
                                    folders.append(os.path.join(winreg.QueryValueEx(program, "InstallLocation")[0],
                                                                "bin"))
                        except OSError:
                            pass
            except OSError:
                pass
    except ImportError:
        pass
    for variable in ("ProgramW6432", "ProgramFiles", "ProgramFiles(x86)"):
        if os.environ.get(variable):
            folders.append(os.path.join(os.environ[variable], "LLVM", "bin"))
    return [folder for i, folder in enumerate(folders) if folder not in folders[:i]]


def llvm_tool(name, near=None):
    """An LLVM tool (clang, lld-link, llvm-objcopy): the PATH's, else the one in near's folder (clang's), else LLVM's
    Windows installer's (llvm_folders). None when there's none."""
    import shutil

    found = shutil.which(name)
    if found:
        return found
    folders = ([os.path.dirname(near)] if near else []) + llvm_folders()
    for folder in folders:
        for candidate in (name + ".exe", name):
            path = os.path.join(folder, candidate)
            if os.path.isfile(path):
                return path
    return None


# the compilers' system headers, in cl's INCLUDE order (env); tools/modern.py gives clang the same. The DirectX 9.0b
# SDK's last, for what its headers include of each other with <>: strmif.h's <ddraw.h> (osw.cpp, dat13). Last, so that
# a name the Platform SDK has too (basetsd.h) is still the Platform SDK's, as it was before
SYSTEM_INCLUDES = [os.path.join(VC7, "INCLUDE"), os.path.join(VC7, "PLATFORMSDK", "Include"),
                   os.path.join(ROOT, "deps", "dx90bsdk", "sdk", "Include")]


def env():
    e = dict(os.environ)
    lib = [os.path.join(VC7, "LIB"), os.path.join(VC7, "PLATFORMSDK", "lib")]
    e["INCLUDE"] = ";".join(winpath(p) for p in SYSTEM_INCLUDES)
    e["LIB"] = ";".join(winpath(p) for p in lib)
    if not WINDOWS:
        e["WINEPREFIX"] = os.path.join(ROOT, "deps", "wine")
        e["WINEDEBUG"] = "-all"
        e["WINEDLLOVERRIDES"] = "mscoree,mshtml="
    return e


def server_mark():
    return os.path.join(ROOT, "deps", "wine", "server-lingers")


def mark_server():
    with open(server_mark(), "w"):
        pass


def server_lingers():
    return os.path.exists(server_mark()) and time.time() - os.path.getmtime(server_mark()) < LINGER / 2


def keep_server():
    """Keeps the prefix's wineserver running between tools, once per process. A server that's running already refuses
    -p, and one started by a tool ends a few seconds after it, so that's waited for and tried again. Wine's background
    services are started here with nothing to write to: started by a tool, they'd hold on to its output, and run() would
    wait for the end of that output for as long as the server lives."""
    global _serving
    with _server:
        if WINDOWS or _serving:
            return
        _serving = True
        quiet = {"env": env(), "stdin": subprocess.DEVNULL, "stdout": subprocess.DEVNULL, "stderr": subprocess.DEVNULL}

        def wine(*command, timeout=30):
            try:
                return subprocess.run(list(command), timeout=timeout, **quiet).returncode
            except (subprocess.TimeoutExpired, OSError):
                return -1

        # another process's server is still lingering, which refuses -p just as an ending one does, but won't end for -w
        if server_lingers():
            return

        if wine("wineserver", f"-p{LINGER}"):
            wine("wineserver", "-w", timeout=10)
            if wine("wineserver", f"-p{LINGER}"):
                return
        wine("wine", "cmd", "/c", "exit", timeout=120)
        mark_server()


def run(tool, args, cwd, toolchain=VC7):
    keep_server()
    if not WINDOWS and _serving and os.path.exists(server_mark()):
        os.utime(server_mark())
    command = [os.path.join(toolchain, "BIN", tool)] + args
    if not WINDOWS:
        command.insert(0, "wine")
    return subprocess.run(command, cwd=cwd, env=env(), capture_output=True, text=True, errors="replace")


# ML starts a process per file at once, of 9 MB under wine, so these multiplied are how many run at the same time
BATCH = 32
JOBS = 8
# asm/'s flags, and those of hand-written asm in src/
ML_FLAGS = ["/nologo", "/c", "/coff", "/Cp"]


def assemble(sources, output, batch=BATCH, jobs=JOBS):
    """Assembles files into output, in batches as ML takes many on one command line. Returns (stem, line) errors."""
    import concurrent.futures
    import re

    os.makedirs(output, exist_ok=True)
    # ML runs itself again for each file of its command line after the first, with its own path unquoted: from a folder
    # with a space in its name that path is two arguments, the second a file it can't open ("cannot open file :
    # only\BIN\ML.EXE", on Windows, #4713), and the rest of the batch isn't assembled. There each file gets an ML of its own
    if " " in VC7:
        batch = 1

    def one(chunk):
        # an object from an earlier build would otherwise pass for the output of a batch that died
        for source in chunk:
            stem = os.path.splitext(os.path.basename(source))[0]
            if os.path.exists(os.path.join(output, stem + ".obj")):
                os.remove(os.path.join(output, stem + ".obj"))
        args = ML_FLAGS + [os.path.relpath(s, output).replace("/", "\\") for s in chunk]
        result = run("ML.EXE", args, output)
        if result.returncode and " error " not in result.stdout:
            print(f"ML died with {result.returncode}: {result.stdout[-200:]} {result.stderr[-200:]}")
        return result.stdout

    errors = []
    chunks = [sources[i : i + batch] for i in range(0, len(sources), batch)]
    with concurrent.futures.ThreadPoolExecutor(jobs) as pool:
        for out in pool.map(one, chunks):
            for name, line in re.findall(r"([^\\/\s(]+)\.asm\((\d+)\) : (?:fatal )?error", out):
                errors.append((name, int(line)))
            if "Internal Assembler Error" in out:
                errors.append(("ML", 0))
    return errors
