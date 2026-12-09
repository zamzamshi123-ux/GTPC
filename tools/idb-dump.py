#!/usr/bin/env python3
"""Dumps names, functions and cross references of an IDA .i64 database, without needing IDA.

usage: idb-dump.py <database.i64> <output directory>

Reads the id0 B-tree ("B-tree v2") directly and writes names.tsv (address, name), functions.tsv (start, end) and
xrefs.tsv (from, to, d for data or c for code). Everything lives in netnodes, keyed by
'.' + big endian 64-bit node + tag + index:
- the node of a named address is the address, with tag 'N' and the name as the value
- entry index in the "$ funcs" node, tag 'S', is a function's start with its packed size in the value
- from any address, tag 'd' lists data references and 'x' code references, with the target as the index
"""
import os
import struct
import sys

# the id0 section starts at this offset in databases of this version
ID0 = 0x105
FUNCS_NAME = b"$ funcs"
LAST_ADDRESS = 0x100000000


def records(data):
    page_size = struct.unpack_from("<H", data, ID0 + 4)[0]
    pages = struct.unpack_from("<I", data, ID0 + 14)[0]
    for page in range(1, pages + 1):
        base = ID0 + page * page_size
        pointer, count = struct.unpack_from("<IH", data, base)
        key = b""
        for i in range(count):
            if pointer:
                # index page: child page and record offset, with whole keys
                _, rec = struct.unpack_from("<IH", data, base + 6 + i * 6)
                indent = 0
            else:
                indent, _, rec = struct.unpack_from("<HHH", data, base + 6 + i * 6)
            klen = struct.unpack_from("<H", data, base + rec)[0]
            key = key[:indent] + data[base + rec + 2 : base + rec + 2 + klen]
            vlen = struct.unpack_from("<H", data, base + rec + 2 + klen)[0]
            yield key, data[base + rec + 4 + klen : base + rec + 4 + klen + vlen]


def unpack_dd(value, pos):
    """IDA's variable length dword: returns it and the position after it."""
    first = value[pos]
    if first & 0x80 == 0:
        return first, pos + 1
    if first & 0xc0 == 0x80:
        return ((first & 0x3f) << 8) | value[pos + 1], pos + 2
    if first & 0xe0 == 0xc0:
        return struct.unpack_from(">I", value, pos)[0] & 0x3fffffff, pos + 4
    return struct.unpack_from(">I", value, pos + 1)[0], pos + 5


def function_end(start, value):
    # low and high halves of the start, then of the size
    pos = unpack_dd(value, 0)[1]
    pos = unpack_dd(value, pos)[1]
    return start + unpack_dd(value, pos)[0]


def main():
    path, out = sys.argv[1:3]
    with open(path, "rb") as f:
        data = f.read()
    names = {}
    node_entries = []
    xrefs = set()
    funcs_node = None
    for key, value in records(data):
        if len(key) < 10 or key[0] != 0x2e:
            continue
        node = struct.unpack(">Q", key[1:9])[0]
        tag = key[9]
        if tag == 0x4e and len(key) == 10:
            name = value.rstrip(b"\0")
            names[node] = name.decode("latin1")
            if name == FUNCS_NAME:
                funcs_node = node
        elif tag == 0x53 and len(key) == 18:
            node_entries.append((node, struct.unpack(">Q", key[10:18])[0], value))
        elif tag in (0x64, 0x78) and len(key) == 18 and node < LAST_ADDRESS:
            target = struct.unpack(">Q", key[10:18])[0]
            if target < LAST_ADDRESS:
                xrefs.add((node, target, "d" if tag == 0x64 else "c"))

    functions = [(i, function_end(i, v)) for n, i, v in node_entries if n == funcs_node]
    with open(os.path.join(out, "names.tsv"), "w") as f:
        for addr, name in sorted(names.items()):
            f.write(f"{addr:08x}\t{name}\n")
    with open(os.path.join(out, "functions.tsv"), "w") as f:
        for start, end in sorted(functions):
            f.write(f"{start:08x}\t{end:08x}\n")
    with open(os.path.join(out, "xrefs.tsv"), "w") as f:
        for source, target, kind in sorted(xrefs):
            f.write(f"{source:08x}\t{target:08x}\t{kind}\n")
    print(f"{len(names)} names, {len(functions)} functions, {len(xrefs)} xrefs")


main()
