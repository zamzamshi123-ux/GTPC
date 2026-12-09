#!/usr/bin/env python3
"""Rebuilds VC7/PlatformSDK from the cabinets embedded in VS_SETUP.MSI.

usage: extract-psdk.py <VS_SETUP.MSI> <output dir>

The MSI's File table maps each cabinet member to its name and component, Component gives its directory and
Directory the tree.
"""
import os
import shutil
import subprocess
import sys
import tempfile


def table(msi, name):
    out = subprocess.run(["msiinfo", "export", msi, name], check=True, stdout=subprocess.PIPE).stdout
    rows = out.decode("latin1").split("\n")[3:]
    return [r.rstrip("\r").split("\t") for r in rows if r]


def long_name(field):
    # target[:source], each short|long
    return field.split(":")[0].split("|")[-1]


def main():
    msi, out = sys.argv[1:3]
    with tempfile.TemporaryDirectory() as work:
        dirs = {r[0]: (r[1], long_name(r[2])) for r in table(msi, "Directory")}
        media = sorted((int(r[1]), r[3]) for r in table(msi, "Media"))
        components = {r[0]: r[2] for r in table(msi, "Component")}

        def path(d):
            # the part below PlatformSDK, None for anything outside it
            parts = []
            while d:
                parent, name = dirs[d]
                if d.startswith("PlatformSDK."):
                    return parts
                if name != ".":
                    parts.insert(0, name)
                d = parent
            return None

        wanted = {}
        for r in table(msi, "File"):
            sub = path(components[r[1]])
            if sub is None:
                continue
            seq = int(r[7])
            cab = next(c for last, c in media if seq <= last)
            wanted.setdefault(cab, []).append((r[0], sub, r[2].split("|")[-1]))

        for cab, files in sorted(wanted.items()):
            assert cab.startswith("#"), f"{cab} is not embedded in the MSI"
            with open(f"{work}/cab", "wb") as f:
                subprocess.run(["msiinfo", "extract", msi, cab[1:]], check=True, stdout=f)
            shutil.rmtree(f"{work}/x", ignore_errors=True)
            subprocess.run(["7zz", "x", "-y", "-bso0", "-bsp0", f"-o{work}/x", f"{work}/cab"], check=True)
            for key, sub, name in files:
                dest = os.path.join(out, *sub)
                os.makedirs(dest, exist_ok=True)
                shutil.move(f"{work}/x/{key}", os.path.join(dest, name))
        print(f"{sum(len(f) for f in wanted.values())} files from {len(wanted)} cabinets")


main()
