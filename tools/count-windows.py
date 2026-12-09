#!/usr/bin/env python3
"""Maps the count-fragile functions' windows: which top-of-file shifts of their unit's symbol numbers keep their bytes
(docs/decompiling.md#count-fragile-functions).

usage: count-windows.py                      every count-fragile function, shifts -8 to +8
       count-windows.py --shifts -32:31      a range of shifts (all 64 are -32:31)
       count-windows.py --only Camera.cpp    the units whose path has this in it
       count-windows.py --jobs 2             how many try-func runs at once (default 2)
       count-windows.py --reads Core/Pad.h   only list the fragile units whose includes reach that header (no compile)
       count-windows.py --shifts -2:2 --check tools/count-windows.csv
                                             exit 1 if a window is narrower than the file's (verify.yml's gate)
       count-windows.py --shifts -2:2 --write tools/count-windows.csv
                                             write the windows measured, for --check

A shift of +N is N - 1 `extern int` declarations force-included ahead of the unit (`try-func.py --flags /FI...`: the
`#include` itself is one more symbol), which moves every symbol of the unit by N. A shift of -N is 64 - N of them, as
the windows have period 64 (docs/symptoms/2026-11-19-1136-*). Each function prints one character per shift, `#` where
try-func says it matches and `.` where it differs, then how far its window goes either side of 0, so a change that costs
a unit k symbols ahead of its key symbols fits if every function of the unit matches at -k.

What a change costs each unit is the difference in its key symbols' numbers (`il-dump.py SOURCE --grep NAME` before and
after); the key symbols are in docs/decompiling.md#count-fragile-functions. A header edit only moves the symbols after
it, so for a unit whose function follows symbols on both sides of the edit (Camera.cpp's ProcessArrestCamOne) a
top-of-file shift is an approximation: check the result with try-func.

--reads walks each unit's `#include "..."` lines (relative to the including file, then src/, case-insensitive), as only
the units that read a header can be moved by it (docs/symptoms/2026-11-19-1828-*).

--check fails if a function doesn't match at 0, or reaches fewer shifts either way than tools/count-windows.csv
(address, down, up) gives it, which is main's room within the same shifts: a pull request may widen a window but not
narrow one. One that has to (by the maintainer's ruling) writes the file again with --write in the same pull request,
where review sees it.

Run build.py first: try-func compares against its output.
"""
import argparse
import concurrent.futures
import csv
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build

ROOT = build.ROOT
# the known count-fragile functions (docs/decompiling.md#count-fragile-functions)
FRAGILE = [0x5F8180, 0x518500, 0x51A740, 0x51B120, 0x51B850, 0x52FE10, 0x55A780, 0x5BD830, 0x4C2610, 0x49B6A0,
           0x6F8170, 0x430050, 0x4E4840, 0x4E6C30, 0x4E6F60, 0x710D50, 0x41DA30, 0x42F3C0, 0x4087E0]
PERIOD = 64
VERDICT = re.compile(r"^([0-9a-f]{8}) \S+: (\w+)")
INCLUDE = re.compile(r'^\s*#\s*include\s+"([^"]+)"', re.M)


def includes(unit):
    """Every file under src/ a unit's quoted includes reach, lowercased."""
    src = os.path.join(ROOT, "src")
    index = {}
    for folder, _, names in os.walk(src):
        for name in names:
            index[os.path.join(folder, name).lower()] = os.path.join(folder, name)
    seen, todo = set(), [os.path.join(ROOT, unit)]
    while todo:
        path = todo.pop()
        if path.lower() in seen:
            continue
        seen.add(path.lower())
        for name in INCLUDE.findall(open(path, errors="replace").read()):
            for base in (os.path.dirname(path), src):
                found = index.get(os.path.normpath(os.path.join(base, name)).lower())
                if found:
                    todo.append(found)
                    break
    return seen


def fragile_rows():
    """{source: [(address, symbol)]} of the count-fragile functions, from LINK's map of the matching link
    (tools/placed.py; config/matched/ until #4886)."""
    import placed

    units = {}
    for address, function in sorted(placed.by_address().items()):
        if address in FRAGILE:
            units.setdefault(function.source, []).append((address, function.name))
    return units


def pad_file(folder, shift):
    """The /FI file for a shift, or None for 0."""
    count = shift % PERIOD
    if not count:
        return None
    path = os.path.join(folder, f"pad{count}.h")
    if not os.path.exists(path):
        with open(path, "w") as f:
            f.write("".join(f"extern int zzCountPad{i};\n" for i in range(count - 1)))
    return path


def run(source, shift, folder):
    pad = pad_file(folder, shift)
    command = [sys.executable, os.path.join(ROOT, "tools", "try-func.py"), source]
    if pad:
        # quoted for try-func's split of --flags (vc7.split_flags), as the path may have spaces
        command += ["--flags", f'"/FI{pad}"']
    result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, errors="replace")
    verdicts = {int(m[1], 16): m[2] == "matches" for m in map(VERDICT.match, result.stdout.splitlines()) if m}
    if not verdicts and result.returncode:
        # try-func stopped before comparing (its pad didn't compile...): say why, else it reads as a narrow window
        said = (result.stdout + result.stderr).strip().splitlines()
        print(f"{source} at {shift:+d}: try-func failed: {said[-1] if said else result.returncode}", file=sys.stderr)
    return source, shift, verdicts


def reach(marks, shifts, step):
    """How many shifts in a row from 0 (exclusive) in one direction match."""
    n, s = 0, step
    while s in marks and marks[s]:
        n, s = n + 1, s + step
    return n


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--shifts", default="-8:8")
    parser.add_argument("--only")
    parser.add_argument("--jobs", type=int, default=2)
    parser.add_argument("--reads")
    parser.add_argument("--check", metavar="FILE")
    parser.add_argument("--write", metavar="FILE")
    argv = sys.argv[1:]
    # `--shifts -2:2`: an older Python's argparse (3.10, as on the Windows laptop, #4713) takes -2:2 for an option
    for i, arg in enumerate(argv[:-1]):
        if arg == "--shifts" and argv[i + 1].startswith("-"):
            argv[i:i + 2] = [f"--shifts={argv[i + 1]}"]
            break
    options = parser.parse_args(argv)
    if options.reads:
        wanted = os.path.normpath(options.reads).lower()
        for source in sorted(fragile_rows()):
            if any(path.endswith(wanted) for path in includes(source)):
                print(source)
        return
    low, high = (int(x) for x in options.shifts.split(":"))
    shifts = list(range(low, high + 1))
    units = {s: f for s, f in fragile_rows().items() if not options.only or options.only in s}
    folder = build.private_folder("count-windows")
    marks = {}
    with concurrent.futures.ThreadPoolExecutor(options.jobs) as pool:
        jobs = [pool.submit(run, source, shift, folder) for source in units for shift in shifts]
        for job in concurrent.futures.as_completed(jobs):
            source, shift, verdicts = job.result()
            for address, _ in units[source]:
                marks.setdefault(address, {})[shift] = verdicts.get(address, False)
    print(f"shifts {low} to {high}; 0 is under the ^")
    for source in sorted(units):
        print(source)
        for address, symbol in sorted(units[source]):
            m = marks.get(address, {})
            line = "".join("#" if m.get(s) else "." for s in shifts)
            here = "matches" if m.get(0) else "DIFFERS"
            print(f"  {address:06x} {line}  {here}, -{reach(m, shifts, -1)} +{reach(m, shifts, 1)}")
        print(f"         {' ' * (0 - low)}^")
    measured = {address: (m.get(0, False), reach(m, shifts, -1), reach(m, shifts, 1)) for address, m in marks.items()}
    if options.write:
        with open(options.write, "w", newline="\n") as f:
            f.write("address,down,up\n")
            for address, (_, down, up) in sorted(measured.items()):
                f.write(f"{address:06x},{down},{up}\n")
        print(f"wrote {options.write}")
    if options.check:
        with open(options.check, newline="") as f:
            room = {int(row["address"], 16): (int(row["down"]), int(row["up"])) for row in csv.DictReader(f)}
        problems = []
        for address, (here, down, up) in sorted(measured.items()):
            want = room.get(address, (0, 0))
            if not here:
                problems.append(f"{address:06x} doesn't match")
            elif down < want[0] or up < want[1]:
                problems.append(f"{address:06x} has -{down} +{up}, narrower than {options.check}'s -{want[0]} +{want[1]}")
            elif (down, up) != want:
                print(f"{address:06x} has -{down} +{up}, wider than {options.check}'s -{want[0]} +{want[1]}: --write it")
        for problem in problems:
            print(problem)
        if problems:
            sys.exit(1)
        print(f"every window is at least {options.check}'s")


if __name__ == "__main__":
    main()
