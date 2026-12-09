#!/usr/bin/env python3
"""Checks the compile cache against fresh compiles: whether what it holds under each key this tree reads is what cl makes
of that key's inputs now.

usage: verify-cache.py [--cache DIR] [--source SOURCE ...] [--includes]

For every unit of src/ the canonical projects' Matching has (build.unit_sources), with NONMATCHING defined and without, and the /Od compile of each
(build.keyed_object), the key is worked out as build.compile_source does. Where the cache has an object under it, the
file is compiled again, past the cache, into a folder of this run's own, and the two are compared: every section's name,
flags, bytes and relocations, and every symbol. The timestamp, .debug$S (which has the object's path in it) and .comment
(where RenderWare's headers put __DATE__ and __TIME__) are left out, as they differ between any two compiles. Each key
that disagrees is printed with whether build.py's own links read it, and the file to remove; nothing is removed.

DIR is the cache, $GTASA_OBJ_CACHE by default (its compiled/ folder is what's checked). --includes also preprocesses each
file (cl /E) and lists any file of src/ it reads that the key's header walk (build.include_tree) doesn't reach.

A key that only a try-func.py --flags run made, as a /FI sweep's, can't be checked: nothing says what it was made from.
Keys of this tree are what a build or try-func.py --all reads, and those are what's checked.
"""
import argparse
import concurrent.futures
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build
import coff
import securom
import vc7

# sections that differ between any two compiles of the same thing
UNSTABLE = (".debug$S", ".comment")
LINE = re.compile(r'^#line \d+ "(.*)"', re.M)


def fingerprint(path):
    """What of an object decides the build: sections (but UNSTABLE ones' contents) with their relocations by name, and
    the symbols."""
    obj = coff.Object(path)
    sections = [
        (s["name"], s["flags"], None if s["name"] in UNSTABLE else s["data"],
         [(offset, obj.symbols[index]["name"], kind) for offset, index, kind in s["relocations"]])
        for s in obj.sections
    ]
    symbols = [(s["name"], s["section"], s["value"], s["storage"], s["type"]) for _, s in sorted(obj.symbols.items())]
    return sections, symbols


def what_differs(cached, fresh):
    a, b = fingerprint(cached), fingerprint(fresh)
    if len(a[0]) != len(b[0]):
        return f"{len(a[0])} sections against {len(b[0])}"
    for i, (x, y) in enumerate(zip(a[0], b[0])):
        if x != y:
            return f"section {i + 1} ({x[0]}) differs from {y[0]}'s"
    if a[1] != b[1]:
        return "the symbols differ"
    return None


def build_reads():
    """The (source, nonmatching) compiles build.py's links read: the matching one (both exes'), with what the SecuROM
    pass rewrites, and --nonmatching."""
    sources = [source for source in build.unit_sources() if not source.endswith(build.ASM)]
    # the non-matching build defines NONMATCHING in the files of a dual or equivalent function (link7.nonmatching_objects)
    rewritten = {row["source"] for row in securom.read_table().values()}
    return {(source, False) for source in sources} | {(source, source in rewritten) for source in sources}


def check(job):
    """(source, nonmatching, extra): None if the cache has nothing under its key, else (key's file, what differs or None)."""
    source, nonmatching, extra = job
    path = os.path.join(build.ROOT, source)
    _, _, stem, cached = build.compile_key(path, nonmatching, extra)
    if not os.path.exists(cached):
        return None
    output = build.private_folder(f"{stem}.{int(nonmatching)}.{'od' if extra else 'o2'}")
    fresh = build.compile_source(path, nonmatching, extra, output, cache=False)
    if not fresh:
        return cached, "it doesn't compile now"
    why = what_differs(cached, fresh)
    os.remove(fresh)
    return cached, why


def includes_missed(source):
    """The files of src/ cl's preprocessor reads for a source that build.include_tree doesn't reach."""
    path = os.path.join(build.ROOT, source)
    toolchain, flags = build.compiler(path)
    output = build.private_folder("includes." + source.replace("/", "_"))
    includes = [f"/I{vc7.winpath(p)}" for p in build.INCLUDES]
    result = vc7.run("CL.EXE", [f for f in flags if f != "/c"] + includes + ["/E", vc7.winpath(path)], output, toolchain)
    read = set()
    for name in LINE.findall(result.stdout):
        name = os.path.normpath(build.local_file(name.replace("\\\\", "\\")))
        if name.startswith(os.path.join(build.ROOT, "src") + os.sep):
            read.add(name)
    walked = {name for name, _ in build.include_tree(path)}
    return sorted(os.path.relpath(name, build.ROOT) for name in read - walked)


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--cache", default=build.OBJECT_CACHE, help="the cache to check, $GTASA_OBJ_CACHE by default")
    parser.add_argument("--source", action="append", help="only this file of src/ (more than once for more)")
    parser.add_argument("--includes", action="store_true", help="also check the key's header walk against cl /E")
    options = parser.parse_args()
    if not options.cache:
        sys.exit("no cache: give --cache or set GTASA_OBJ_CACHE")
    build.COMPILE_CACHE = os.path.join(os.path.abspath(options.cache), "compiled")
    sources = [source for source in build.unit_sources() if not source.endswith(build.ASM)]
    if options.source:
        wanted = {os.path.relpath(os.path.abspath(s), build.ROOT).replace(os.sep, "/") for s in options.source}
        sources = [s for s in sources if s in wanted]
    reads = build_reads()
    jobs = [(source, nonmatching, extra) for source in sources for nonmatching in (False, True) for extra in ((), ("/Od",))]
    checked = bad = 0
    with concurrent.futures.ThreadPoolExecutor(vc7.JOBS) as pool:
        for (source, nonmatching, extra), result in zip(jobs, pool.map(check, jobs)):
            if result is None:
                continue
            checked += 1
            cached, why = result
            if why:
                bad += 1
                reader = "build.py reads it" if (source, nonmatching) in reads else "only try-func.py reads it"
                kind = " ".join(["NONMATCHING" if nonmatching else "matching"] + list(extra))
                print(f"BAD {source} ({kind}): {why}; {reader}\n  remove {cached}")
        if options.includes:
            for source, missed in zip(sources, pool.map(includes_missed, sources)):
                for name in missed:
                    print(f"MISSED {source} reads {name}, which its key doesn't cover")
    print(f"{checked} cached objects checked of {len(jobs)} keys, {bad} bad")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
