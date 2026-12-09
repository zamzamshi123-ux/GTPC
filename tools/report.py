#!/usr/bin/env python3
"""Writes the progress report for decompilati.onl.

usage: report.py [-o OUTPUT] [--format objdiff|native] [--summary] [--no-fuzzy]

Everything the matching build places from src/ is matching: the pipeline only reports after the game built
byte-identical, and the build is the record (#4886; config/matched/ listed it function by function until then).
tools/report/functions.csv (config/functions.csv until #4886) says what there is and where it belongs. It's frozen: tools/gen-units.py wrote it once from the
asm/ tree and Android's, and both went in #4886.

Only the game and RenderWare get decompiled. Libraries are to be linked in where they can be found, so they're left out
of the figures and only shown by --summary. Exception funclets go with the function they unwind, in bytes, and aren't functions of their own.

objdiff's format is what decompilati.onl's GitHub App imports: one category per area and one unit per file, which is two
levels. native is its own format, for its API, with the whole tree.

The fuzzy figure is the matched one, as nothing placed is a draft: its fields stay, for the site, with no draft
counted (it compared drafts' code with the original's until #4886). --no-fuzzy is still taken, and changes nothing.
"""
import argparse
import collections
import csv
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build
import securom

FUNCTIONS = os.path.join(build.ROOT, "tools", "report", "functions.csv")
REPORT = os.path.join(build.BUILD, "report.json")
LIBRARIES = "Libraries"
# the one library still assembled from asm/ (HASP4), which isn't imported
HASP = "Libraries/HASP"
FUNCLET = "eh_"


def read_units():
    """Each unit's totals: code and matched bytes, and functions and matched ones. Everything the matching build, the
    one held to the compact exe, places from an object of src/ is matching and complete (#4886: config/matched/ said so
    function by function until then), so what isn't is what's still assembled from asm/ (HASP4's code and data). A
    dual or equivalent function (tools/securom/securom.csv's status, try-func.py --dual, --equivalent) is counted
    apart, as is one whose code is cl's with only SecuROM's inline sequences spliced in from asm/securom/. An import
    thunk is imported: LINK makes it from the import libraries, and it's complete, in a unit of Libraries/, which the
    figures leave out. So is a function linked from a library's own object (libraries.py): every function of
    Libraries/ but HASP4's, which is still asm/ (import thunks counted from config/import-thunks.csv until #4886)."""
    table = securom.read_table()
    rewritten = securom.passed(table)
    # complete, as their code is cl's, but with SecuROM's own inline sequences spliced in from asm/securom/
    sequenced = {address for address in rewritten if table[address]["sequences"]}
    # funclets go with their function
    kinds = {status: {a for address, row in table.items() if row["status"] == status
                      for a in [address] + [start for start, _ in securom.funclets_of(row)]}
             for status in (build.EQUIVALENT, build.DUAL)}
    equivalent, dual = kinds[build.EQUIVALENT], kinds[build.DUAL]
    # what's still assembled from asm/, by the address its file starts at (HASP4's code and data)
    remaining = {int(os.path.basename(path)[:8], 16) for path in build.asm_files()}
    with open(FUNCTIONS) as f:
        imported = {int(row["address"], 16) for row in csv.DictReader(f)
                    if row["unit"].startswith(LIBRARIES + "/") and row["unit"] != HASP}
    remaining -= imported
    units = collections.defaultdict(collections.Counter)
    with open(FUNCTIONS) as f:
        for row in csv.DictReader(f):
            unit = units[row["unit"]]
            size = int(row["size"])
            address = int(row["address"], 16)
            complete = address not in remaining
            done = complete or address in equivalent or address in dual
            unit["total"] += size
            unit["matching"] += size * done
            unit["complete"] += size * complete
            if not row["name"].startswith(FUNCLET):
                unit["functions"] += 1
                unit["functions_matching"] += done
                unit["functions_complete"] += complete
                unit["functions_equivalent"] += address in equivalent
                unit["functions_dual"] += address in dual
                unit["functions_imported"] += address in imported
                unit["functions_sequences"] += address in sequenced
    return units


def measures(c):
    total = c["total"]
    return {
        "fuzzy_match_percent": 100.0 * (c["matching"] + c["fuzzy"]) / total if total else 0.0,
        "total_code": total,
        "matched_code": c["matching"],
        "complete_code": c["complete"],
        "total_functions": c["functions"],
        "matched_functions": c["functions_matching"],
    }


def summed(counters):
    total = collections.Counter()
    for c in counters:
        total.update(c)
    return total


def objdiff_report(units):
    areas = collections.defaultdict(dict)
    for path in sorted(units):
        area, _, unit = path.partition("/")
        areas[area][unit or area] = units[path]
    return {
        "measures": measures(summed(units.values())),
        "units": [
            {"name": name, "measures": measures(c), "metadata": {"progress_categories": [area.lower()]}}
            for area, members in areas.items() for name, c in members.items()
        ],
        "categories": [
            {"id": area.lower(), "name": area, "measures": measures(summed(members.values()))}
            for area, members in areas.items()
        ],
    }


def native_area(name, tree):
    """An area of the site's own format. Its totals are left for the site to add up from the children."""
    if isinstance(tree, collections.Counter):
        return {"name": name, "code": {"total": tree["total"], "matching": tree["matching"], "non_matching": tree["non_matching"]}}
    return {"name": name, "children": [native_area(child, tree[child]) for child in sorted(tree)]}


def native_report(units):
    tree = {}
    for path, counts in units.items():
        parts = path.split("/")
        # a directory can also hold files of its own, and the site goes four levels deep
        parts = parts[:3] + ["/".join(parts[3:])] if len(parts) > 4 else parts
        node = tree
        for part in parts[:-1]:
            node = node.setdefault(part, {})
        node[parts[-1]] = counts
    total = summed(units.values())
    return {
        "unit": "bytes",
        "code": {"total": total["total"], "matching": total["matching"], "non_matching": total["non_matching"]},
        "functions": {"total": total["functions"], "matching": total["functions_matching"]},
        "areas": [native_area(area, tree[area]) for area in sorted(tree)],
    }


def summary(units):
    groups = collections.defaultdict(list)
    for path, c in units.items():
        parts = path.split("/")
        groups[parts[0] if parts[0] != LIBRARIES else "/".join(parts[:2])].append(c)
    for name in sorted(groups):
        c = summed(groups[name])
        kinds = [f"{c['functions_' + kind]} {kind}" for kind in ("equivalent", "dual", "imported") if c["functions_" + kind]]
        if c["functions_sequences"]:
            kinds.append(f"{c['functions_sequences']} complete with SecuROM sequences from asm/securom/")
        equivalent = f" ({', '.join(kinds)})" if kinds else ""
        print(
            f"{name:28} {c['matching']:>8} of {c['total']:>8} bytes, {c['functions_matching']:>5} of "
            f"{c['functions']:>5} functions{equivalent}, complete {c['complete']:>8} bytes and "
            f"{c['functions_complete']:>5} functions, {len(groups[name])} files"
            + (f", {100.0 * (c['matching'] + c['fuzzy']) / c['total']:.2f}% fuzzy" if c["fuzzy"] else "")
        )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-o", "--output", default=REPORT)
    parser.add_argument("--format", choices=("objdiff", "native"), default="objdiff")
    parser.add_argument("--summary", action="store_true")
    parser.add_argument("--no-fuzzy", action="store_true")
    options = parser.parse_args()
    units = read_units()
    if options.summary:
        summary(units)
    counted = {path: c for path, c in units.items() if path.split("/")[0] != LIBRARIES}
    report = objdiff_report(counted) if options.format == "objdiff" else native_report(counted)
    os.makedirs(os.path.dirname(options.output), exist_ok=True)
    with open(options.output, "w") as f:
        json.dump(report, f, indent=1)
    print(f"wrote {options.output}")


if __name__ == "__main__":
    main()
