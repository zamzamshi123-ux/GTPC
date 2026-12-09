"""Runs Visual C++ 2010 SP1 (cl 16.00.40219) from deps/vc10, as tools/vc7.py runs cl 13: directly on Windows, through
wine elsewhere, in the same prefix. It's for comparing against the Steam re-release (tools/dual.py), never for the build.

deps/vc10 holds bin/, include/ and lib/ of the compiler, from Visual C++ 2010 Express overlaid with SP1 (see
tools/extract-deps.sh). It has no Windows SDK of its own: deps/vc7's platform SDK stands in, as only declarations come
from it and nothing is linked.
"""
import os
import subprocess

import vc7

ROOT = vc7.ROOT
VC10 = os.path.join(ROOT, "deps", "vc10")
CL = os.path.join(VC10, "bin", "cl.exe")
CL_SHA256 = "e4208d3e6a09087ad673cb061559f6f16259218fe9d88f6617fdf33f28c594fb"
winpath = vc7.winpath


def present():
    return os.path.exists(CL)


def env():
    e = vc7.env()
    include = [os.path.join(VC10, "include"), os.path.join(vc7.VC7, "PLATFORMSDK", "Include")]
    lib = [os.path.join(VC10, "lib"), os.path.join(vc7.VC7, "PLATFORMSDK", "lib")]
    e["INCLUDE"] = ";".join(winpath(p) for p in include)
    e["LIB"] = ";".join(winpath(p) for p in lib)
    if not vc7.WINDOWS:
        # cl 16 runs on the msvcr100 next to it, which wine would otherwise swap for its own
        e["WINEDLLOVERRIDES"] = "mscoree,mshtml=;msvcr100,msvcp100=n,b"
    return e


def run(tool, args, cwd):
    vc7.keep_server()
    if not vc7.WINDOWS and vc7._serving and os.path.exists(vc7.server_mark()):
        os.utime(vc7.server_mark())
    command = [os.path.join(VC10, "bin", tool)] + args
    if not vc7.WINDOWS:
        command.insert(0, "wine")
    return subprocess.run(command, cwd=cwd, env=env(), capture_output=True, text=True, errors="replace")
