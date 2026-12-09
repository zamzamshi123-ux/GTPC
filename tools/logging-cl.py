#!/usr/bin/env python3
"""Runs cl with a logging copy of C2.DLL, to see the inliner's decisions and the block frequencies behind them, the
constant temporaries' order, the register allocator's choices, which floating-point values stay on the x87 stack, the
scheduler's choices, the block layout's, the order of commutative operations' operands and how the stack frame is packed
(docs/decompiling.md#the-logging-compiler).

usage: logging-cl.py [--vc6] <cl's arguments>      as in: logging-cl.py /nologo /c /O2 /d2Fgout.log file.cpp

A source under a RenderWare folder, as in the build, or --vc6, runs RenderWare's VC6 instead of cl 13: its C2.DLL has no
-Fg, so /d2Fg<file> is passed to it as /d2db<file>, an option it parses and never uses, and its log has the constant
temporaries, the register allocator, its own inliner's decisions (tools/vc6-inline.py replays them), the operand order,
the block layout and the scheduler, but not the block frequencies, the x87 stack or the frame. The build's flags aren't
added: pass RenderWare's /G5 /Ob2.

The first run makes the copy in build/logging-cl (BIN for cl 13, VC6 for VC6), with a wine prefix of its own, and never
touches deps/, and it's made again when tools/patch-c2.py is newer. The build doesn't use this: it's only for finding
things out. It runs in the folder it's started from, so the log goes there.
"""
import os
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vc7

OUTPUT = os.path.join(vc7.ROOT, "build", "logging-cl")
PATCHER = os.path.join(vc7.ROOT, "tools", "patch-c2.py")
RENDERWARE = "RenderWare"


def make_copy(toolchain, copy):
    partial = copy + ".partial"
    shutil.rmtree(partial, ignore_errors=True)
    shutil.copytree(os.path.join(toolchain, "BIN"), partial)
    clean = os.path.join(toolchain, "BIN", "C2.DLL")
    os.remove(os.path.join(partial, "C2.DLL"))  # copied read-only
    subprocess.run([sys.executable, PATCHER, clean, os.path.join(partial, "C2.DLL")], check=True)
    os.replace(partial, copy)


def renderware(argument):
    """a source the build compiles with VC6"""
    return os.path.isfile(argument) and RENDERWARE in os.path.abspath(argument).replace(os.sep, "/").split("/")


def main():
    arguments = sys.argv[1:]
    vc6 = "--vc6" in arguments or any(renderware(a) for a in arguments)
    arguments = [a for a in arguments if a != "--vc6"]
    toolchain, copy = (vc7.VC6, os.path.join(OUTPUT, "VC6")) if vc6 else (vc7.VC7, os.path.join(OUTPUT, "BIN"))
    if vc6:
        arguments = ["/d2db" + a[5:] if a.startswith(("/d2Fg", "-d2Fg")) else a for a in arguments]
    # cl would take an absolute path for an option
    arguments = [vc7.winpath(a) if os.path.isabs(a) and os.path.isfile(a) else a for a in arguments]
    # a copy made by an older patch-c2.py lacks what it logs now
    if not os.path.isdir(copy) or os.path.getmtime(os.path.join(copy, "C2.DLL")) < os.path.getmtime(PATCHER):
        shutil.rmtree(copy, ignore_errors=True)
        make_copy(toolchain, copy)
    env = vc7.env()
    command = [os.path.join(copy, "CL.EXE")] + arguments
    if not vc7.WINDOWS:
        env["WINEPREFIX"] = os.path.join(OUTPUT, "wine")
        command.insert(0, "wine")
    return subprocess.run(command, env=env).returncode


if __name__ == "__main__":
    sys.exit(main())
