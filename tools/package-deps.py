#!/usr/bin/env python3
"""Packs what a build needs into build/gtasa-buildtools.zip, for pipelines: no game files, only the toolchain and SDKs.

usage: package-deps.py

Unzip it in the repository's root. Windows needs nothing else; anything else also needs wine. Its sha256 is written
to tools/deps-zip.sha256, what README.md's "Getting started" checks the public copy against: commit it with the
upload of a new zip, with README.md's link's `?v=` (the sha256's first 16 characters; the downloads in README.md and
.github/ take theirs from tools/deps-zip.sha256), which gets past the server's cache of the plain URL.
"""
import hashlib
import os
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT = os.path.join(ROOT, "build", "gtasa-buildtools.zip")
SHA256 = os.path.join(ROOT, "tools", "deps-zip.sha256")
PATHS = [
    "deps/vc7/BIN",
    "deps/vc7/INCLUDE",
    "deps/vc7/LIB",
    "deps/vc7/PLATFORMSDK/Include",
    "deps/vc7/PLATFORMSDK/lib",
    # VC6 SP5 with the Processor Pack, RenderWare's compiler
    "deps/vc6/BIN",
    "deps/dx90bsdk/sdk",
    "deps/rw36/RW36/Graphics/rwsdk",
    "deps/qt6sdk/QT6 SDK (Win)",
    # the Windows Media Format 9 Series SDK's headers and libraries
    "deps/wmfsdk9/sdk",
    # the Ogg Vorbis SDK's headers and vorbisfile.lib, and Creative's EAX 4.0 eax.h
    "deps/oggvorbis-win32sdk-1.0.1/include",
    "deps/oggvorbis-win32sdk-1.0.1/lib",
    "deps/eax40/include",
    "deps/eax-unified/lib",
    # the IDE projects' Normal x64 (#4835): Microsoft's D3DX9 package's x64 d3dx9.lib and d3dx9_43.dll
    "deps/dxsdk-d3dx/build",
    # and vs2025's Normal (#4835): OpenAL Soft's and FFmpeg's headers, import libraries, DLLs and licences
    "deps/openal-soft/build",
    "deps/ffmpeg-win64/build",
    # Visual C++ 2010 SP1, for comparing against the Steam exe (tools/dual.py)
    "deps/vc10/bin",
    "deps/vc10/include",
    "deps/vc10/lib",
]
# debug information of the libraries, nothing links against it
SKIPPED = (".pdb", ".obj.txt")


def main():
    # deps/vc7/LIB/crt/LIBCMT.LIB, LINK's LIBCMT, is in the zip (deps/vc7/LIB): it has to be crt-library.py's (#4818)
    import subprocess
    check = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "crt-library.py"), "--check"])
    if check.returncode:
        sys.exit("run tools/crt-library.py first")
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    count = 0
    with zipfile.ZipFile(OUTPUT, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for path in PATHS:
            full = os.path.join(ROOT, path)
            if not os.path.isdir(full):
                sys.exit(f"{path} is missing, run tools/extract-deps.sh first")
            for directory, _, files in os.walk(full):
                for name in sorted(files):
                    if name.lower().endswith(SKIPPED):
                        continue
                    source = os.path.join(directory, name)
                    z.write(source, os.path.relpath(source, ROOT))
                    count += 1
    digest = hashlib.sha256()
    with open(OUTPUT, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            digest.update(block)
    with open(SHA256, "w") as f:
        f.write(digest.hexdigest() + "\n")
    print(f"{count} files, {os.path.getsize(OUTPUT) / 1048576:.0f} MB, sha256 {digest.hexdigest()} "
          f"(in {os.path.relpath(SHA256, ROOT)})")


main()
