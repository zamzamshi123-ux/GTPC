#!/usr/bin/env python3
"""Turns a raw CD image of 2448-byte sectors (2352 of sector and 96 of subchannel, as Alcohol's .mdf keeps them) into an
.iso of 2048-byte sectors, which 7zz can read. tools/extract-deps.sh uses it for the Visual C++ 6.0 disc.

usage: mdf-to-iso.py <image.mdf> <image.iso>
"""
import sys

RAW = 2448
# where a sector's 2048 bytes of data start: after the sync, header and, in mode 2, its subheader
DATA = {1: 16, 2: 24}


def main():
    source, output = sys.argv[1:]
    with open(source, "rb") as f, open(output, "wb") as out:
        while True:
            sector = f.read(RAW)
            if len(sector) < RAW:
                break
            start = DATA[sector[15]]
            out.write(sector[start:start + 2048])


main()
