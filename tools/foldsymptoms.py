#!/usr/bin/env python3
"""Folds the symptom files staged in docs/symptoms/ into the tables of docs/decompiling.md.

usage: foldsymptoms.py [--dry-run]

Each staged file (docs/symptoms/*.md but README.md) is named <date>-<symptom>.md and has a `Family:` line naming its table,
a **Symptom:** paragraph and a **Try:** paragraph (see docs/symptoms/README.md). Each becomes a row at the end of its table,
oldest first, is listed in the README and is deleted. If any file is wrong, nothing changes.

A file folded by hand already, which says so on the first line under its title ("Folded into docs/decompiling.md#..."
or "Superseded by ..."), is kept as it is and left out.
"""
import argparse
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOC = os.path.join(ROOT, "docs", "decompiling.md")
SYMPTOMS = os.path.join(ROOT, "docs", "symptoms")
README = os.path.join(SYMPTOMS, "README.md")
NAME = re.compile(r"^\d{4}-\d{2}-\d{2}-\d{4}-[a-z0-9-]+\.md$")
# the line under the title of a file folded by hand (docs/symptoms/README.md#folded-by-hand)
FOLDED = re.compile(r"^(Folded into docs/decompiling\.md|Superseded by)")


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def write(path, text):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def anchor(title):
    return re.sub(r"[^\w\- ]", "", title.strip().lower()).replace(" ", "-")


def escape(text):
    return re.sub(r"(?<!\\)\|", r"\\|", text)


def capitalised(text):
    return text[0].upper() + text[1:]


def families(lines):
    """{family: (title, index of the table's last line)}, from the `### Title (family)` headings under ## Symptoms."""
    found = {}
    family = None
    inside = False
    for i, line in enumerate(lines):
        if line.startswith("## "):
            inside = line.strip() == "## Symptoms"
            family = None
            continue
        heading = re.match(r"^### (.*) \(`(\w+)`\)$", line)
        if inside and heading:
            family = heading.group(2)
            found[family] = (heading.group(1), None)
        elif family and line.startswith("|"):
            found[family] = (found[family][0], i)
    return found


def folded(name):
    """Whether a file says under its title that it was folded by hand already."""
    lines = [line for line in read(os.path.join(SYMPTOMS, name)).split("\n") if line.strip()]
    return len(lines) > 1 and lines[0].startswith("# ") and FOLDED.match(lines[1]) is not None


def parse(name, known):
    """(family, row), or a string saying what's wrong with the file."""
    if not NAME.match(name):
        return "not named <date -u +%Y-%m-%d-%H%M>-<symptom>.md"
    text = read(os.path.join(SYMPTOMS, name))
    family = re.search(r"^Family:\s*(\S+)\s*$", text, re.M)
    if not family:
        return "no `Family:` line"
    if family.group(1) not in known:
        return f"unknown family {family.group(1)} (known: {', '.join(known)})"
    body = re.sub(r"^Family:.*$", "", text, flags=re.M)
    body = "\n".join(line for line in body.split("\n") if not line.startswith("# "))
    parts = re.search(r"\*\*Symptom:\*\*\s*(.*?)\s*\*\*Try:\*\*\s*(.*)$", body, re.S)
    if not parts:
        return "no **Symptom:** and **Try:** paragraphs"
    symptom, attempt = (" ".join(part.split()) for part in parts.groups())
    if not symptom or not attempt:
        return "an empty **Symptom:** or **Try:**"
    return family.group(1), f"| {escape(capitalised(symptom))} | {escape(capitalised(attempt))} |"


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--dry-run", action="store_true", help="print what would be done, change nothing")
    args = parser.parse_args()

    lines = read(DOC).split("\n")
    known = families(lines)
    if not known or None in [last for _, last in known.values()]:
        sys.exit(f"{DOC}: every section under ## Symptoms needs a table")
    staged = sorted(name for name in os.listdir(SYMPTOMS) if name.endswith(".md") and name != "README.md")
    by_hand = [name for name in staged if folded(name)]
    staged = [name for name in staged if name not in by_hand]
    if by_hand:
        print(f"{len(by_hand)} file(s) folded by hand already, left as they are")
    if not staged:
        print("nothing staged in docs/symptoms/")
        return 0

    parsed = {name: parse(name, known) for name in staged}
    wrong = {name: result for name, result in parsed.items() if isinstance(result, str)}
    if wrong:
        print("refusing: fix these files first (nothing was changed)", file=sys.stderr)
        for name, reason in wrong.items():
            print(f"  docs/symptoms/{name}: {reason}", file=sys.stderr)
        return 1

    # from the bottom up, so that the indices of earlier tables stay valid
    for family in sorted(known, key=lambda family: known[family][1], reverse=True):
        rows = [row for found, row in parsed.values() if found == family]
        last = known[family][1]
        lines[last + 1:last + 1] = rows

    index = []
    for name, (family, row) in parsed.items():
        title = known[family][0]
        print(f"docs/symptoms/{name} -> {title}")
        index.append(f"| `{name}` | [{title}](../decompiling.md#{anchor(title)}-{family}) |")
    if args.dry_run:
        print(f"dry run: {len(parsed)} file(s) would be folded")
        return 0

    write(DOC, "\n".join(lines))
    write(README, read(README).rstrip("\n") + "\n" + "\n".join(index) + "\n")
    for name in parsed:
        os.remove(os.path.join(SYMPTOMS, name))
    print(f"folded {len(parsed)} file(s) into docs/decompiling.md and listed them in docs/symptoms/README.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
