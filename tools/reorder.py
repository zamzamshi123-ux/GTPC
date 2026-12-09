#!/usr/bin/env python3
"""Moves a source file's function definitions so that cl emits more of them in the original's order, which LINK 7.0
needs (docs/decompiling.md#linking-with-link-70, kind 1) and ld doesn't: no byte of the build changes.

usage: reorder.py SOURCE...              find an order, check it, and write it
       reorder.py SOURCE --dry-run        the same, but only report the counts: nothing is written
       reorder.py SOURCE --quick          only the neighbour search, not the full one or the address order
       reorder.py SOURCE --time 600       how long each search may take, in seconds (default 600)
       reorder.py SOURCE --rounds 2       search again from the order found, refitted on its object (default 1)
       reorder.py SOURCE --verbose        the model's fit and each order's count
       reorder.py SOURCE --hoist          first gather the declarations among the functions ahead of them (see 5.)
       reorder.py SOURCE --keep-sides     keep each function on its side of every count-fragile one (see 6.)
       reorder.py SOURCE --order FILE     try only the definition order FILE lists (see 7.)

A function's place is counted as `link7.py --compare` did (until #4869): the functions of the file's object (its own, not inline
copies) in section-table order, and how many of them are out of place, the count less the longest run in the
original's address order.

Definition order isn't emission order (docs/symptoms/2026-11-21-2244-*): in definition order, cl 13 emits a function at
once unless it calls a function of the file that isn't compiled yet, or waits for something of its own (a header inline
not ready yet); the ones held back come out after the rest, in passes. So the order is chosen with a model of that,
fitted to the file's current object compiled with /Zd (whose `.bf` records give each function's line), and then the
compile decides:

1. The file is split into top-level items (functions with the comments right above them, and everything else:
   declarations, directives, classes, `extern "C" {` blocks). Only the functions move; everything else keeps its
   place (but see 5.), and a function the matching link doesn't place from the file (LINK's map of it,
   tools/placed.py) moves with the function above it. A function
   isn't moved above a non-function item declaring a name it uses (a mid-file `#include`, `#define`, constant or
   prototype), nor a prototype-less free function above its definition. A free function the unit's headers declare
   (at the start of a line, in any header its quoted includes reach or the precompiled header) has a prototype, and
   an operator is named by all of it (`CEvent::operator delete` is a member, not a free `delete`).
2. The search starts from the model's best of the current order and the address order, and tries each function just
   before or after its callers, callees and two neighbours by address on each side, and swaps with them, while the
   predicted count goes down, then for fewer functions moved at the same count (docs/symptoms/2026-11-22-0113-*). A
   second search adds every function at every place, and the plain address order is a third candidate: the model
   isn't exact, so each of them is compiled (QuadTree.cpp comes out at 3 with the first, 2 with the second). Where
   Android has the file (../gtasa-android/src/Code, the same path or the same name), its definition order is a fourth
   candidate (and again without 1.'s declarations rule, which can hold back a function that would compile: try-func
   decides), a function Android lacks right after the one before it by address: the original
   defined most files in Android's order, and its held functions come out in passes over that order (ord7, Events.cpp
   15 to 3, docs/symptoms/2026-11-24-1400-*).
3. Each candidate text has to be a permutation of the file's lines. It's written and `try-func.py SOURCE` has to end
   in `0 failed`; of those, the one whose object has the fewest functions out of place (then the fewest moved) is
   kept if it has fewer than before, and otherwise the file is put back. `--rounds` refits the model on the kept
   order's object and searches again.
4. Moving definitions renumbers a file's function-static guards (`?$S16@?4??DrawBustedWastedMessage@CHud@@SAXXZ@4IA`
   comes out as `?$S17@...`), which nothing has to follow: the names are the objects' own, and the tools read them
   from the next build's map (tools/placed.py). (config/matched/ and config/data/ had them, renamed here, until
   #4886.) Whatever happens, the file is left as it was or with the order found (never with `--dry-run`), and
   reorder.py checks that it is.
5. `--hoist` lifts the placement rule of 1. where the file's own declarations hold it: before the search, every
   non-function item between the first function and the first count-fragile one (or the last function, in a unit with
   none) goes to just before the first function, in its order, with its comments
   (docs/symptoms/2026-11-23-0806-*). An item stays, and the items below it only go up to the first function after it,
   if it's a directive other than a `#define` (or a `#define` of a name the file defines twice or `#undef`s, or that
   the functions it would pass use), inside an `#if`, or uses a prototype-less free function defined above it. cl lays
   out a unit's `.data` and `.bss` in the definitions' order wherever functions come between them, so the gathered
   text has to be a permutation of the file's lines, pass `try-func.py SOURCE`, and give an object whose `.data` and
   `.bss` symbols come in the same order (a static guard by its scope); otherwise the file is left as it was. No item
   crosses a count-fragile function, so the symbols ahead of each are the same. The search starts from that text, and
   is written only with an order found.
6. `--keep-sides` adds to the rule of 1. that each function stays on its side of every count-fragile function of the
   file (count-windows.py's list): the order above and below each changes, the set of symbols ahead of it doesn't, so
   its window doesn't move and nothing has to be paid. The address order is then taken within each side.

7. `--order FILE` tries only the order FILE gives (a decorated name per line, `#` lines skipped), as 3. checks
   any candidate: an order found by another model, such as one with the precompiled header's offsets in it
   (docs/symptoms/2026-11-25-1428-*), which this one's fit can't see. A function FILE doesn't name stays right after
   the one above it, and 1.'s placement rules aren't applied.

What try-func can't see is a count-fragile function's flip in the full link (docs/decompiling.md#count-fragile-functions):
run build.py after and the other gates. VC6 files (RenderWare's) can change a caller's code when a callee moves above
it; try-func catches that and the file is put back. Run build.py first, as try-func compares against its output.
"""
import argparse
import bisect
import importlib
import os
import re
import shutil
import struct
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build  # noqa: E402
import coff  # noqa: E402
import link7  # noqa: E402
import placed  # noqa: E402

FRAGILE = set(importlib.import_module("count-windows").FRAGILE)

ROOT = build.ROOT
IDENTIFIER = re.compile(r"[A-Za-z_]\w*")
DECLARED = re.compile(r"([A-Za-z_]\w*)\s*(?=[\[=;(,{}])")
KEYWORDS = set("""if else for while do switch case return sizeof static const extern int float char void unsigned
signed short long double bool struct class enum union typedef inline volatile new delete operator this public private
protected virtual default break continue goto true false NULL""".split())


# --- the file's items ---------------------------------------------------------------------------------------------

def items(text):
    """[(start, end, kind)] covering the text: kind 'f' for a function definition, 'o' for anything else."""
    out, i, n, start = [], 0, len(text), 0
    depth = 0
    head_start = None
    kind = None

    def end_of_line(k):
        j = text.find("\n", k)
        return n if j < 0 else j + 1

    def rest_of_line(k, e):
        rest = text[k:e].strip()
        return rest not in ("", ";") and not rest.startswith("//")

    while i < n:
        c = text[i]
        if text.startswith("//", i):
            i = end_of_line(i)
            continue
        if text.startswith("/*", i):
            i = text.find("*/", i + 2) + 2
            continue
        if c in "\"'":
            j = i + 1
            while text[j] != c:
                j += 2 if text[j] == "\\" else 1
            i = j + 1
            continue
        if c == "#" and depth == 0 and text[text.rfind("\n", 0, i) + 1:i].strip() == "":
            j = i
            while True:
                e = end_of_line(j)
                if text[j:e].rstrip("\r\n").endswith("\\"):
                    j = e
                else:
                    break
            if head_start is None:
                out.append((start, e, "o"))
                start = e
            i = e
            continue
        if c.isspace():
            i += 1
            continue
        if depth == 0 and head_start is None:
            head_start, kind = i, None
        if c in "([":
            depth += 1
        elif c in ")]":
            depth -= 1
        elif c == "{":
            if depth == 0 and kind is None:
                head = re.sub(r"//.*|/\*.*?\*/", " ", text[head_start:i], flags=re.S)
                before = head.split("(")[0]
                # only a bare extern "C" before the brace is a block: extern "C" char **f() { is a function
                block = re.search(r"\b(class|struct|union|enum|namespace)\b", before) or head.rstrip().endswith("=") \
                    or "(" not in head or head.strip() == 'extern "C"'
                kind = "o" if block else "f"
                # an extern "C" { or namespace block ends at its brace: no ; follows it (script5.cpp's DbgLineColour)
                if head.strip() == 'extern "C"' or re.match(r"\s*namespace\b", head):
                    kind = "b"
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0 and kind in ("f", "b"):
                e = end_of_line(i)
                if rest_of_line(i + 1, e):
                    e = i + 1
                out.append((start, e, "f" if kind == "f" else "o"))
                start, head_start, i = e, None, e
                continue
        elif c == ";" and depth == 0:
            e = end_of_line(i)
            if rest_of_line(i + 1, e):
                e = i + 1
            out.append((start, e, "o"))
            start, head_start, i = e, None, e
            continue
        i += 1
    if start < n:
        out.append((start, n, "o"))
    return out


def split(text):
    """items(), with a function's leading comments up to the last blank line left behind when what's above it isn't
    a function: they belong to the declarations above."""
    fixed = []
    for s, e, kind in items(text):
        if kind == "f" and not (fixed and fixed[-1][2] == "f"):
            lead = re.match(r"(\s|//[^\n]*\n|/\*.*?\*/)*", text[s:e], re.S).group(0)
            cut = lead.rfind("\n\n")
            if cut >= 0:
                fixed.append((s, s + cut + 1, "o"))
                s = s + cut + 1
        fixed.append((s, e, kind))
    return fixed


def strip(text):
    text = re.sub(r"//[^\n]*|/\*.*?\*/", " ", text, flags=re.S)
    return re.sub(r'"(\\.|[^"\\])*"|\'(\\.|[^\'\\])*\'', '""', text)


def declared(text):
    """The names a non-function item declares, or {'*'} for a directive that may declare anything."""
    text = strip(text).strip()
    m = re.match(r"#\s*define\s+(\w+)", text)
    if m:
        return {m[1]}
    if text.startswith("#"):
        return {"*"}
    return set(DECLARED.findall(text)) - KEYWORDS


INCLUDE = re.compile(r'^\s*#\s*include\s+"([^"]+)"', re.M)
# the free functions the unit's headers declare (search_orders sets it): their users may go above their definitions
PROTOTYPED = set()


def header_prototypes(source):
    """The names of the free functions declared (`name(...);`) in the headers a unit's quoted includes reach, and in
    the precompiled header."""
    src = os.path.join(ROOT, "src")
    index = {}
    for folder, _, names in os.walk(src):
        for name in names:
            index[os.path.join(folder, name).lower()] = os.path.join(folder, name)
    path = os.path.join(ROOT, source)
    seen, todo, names = set(), [os.path.join(src, "Game", "precompiled.h")], set()
    with open(path, encoding="latin-1") as f:
        unit = f.read()
    for include in INCLUDE.findall(unit):
        for base in (os.path.dirname(path), src):
            found = index.get(os.path.normpath(os.path.join(base, include)).lower())
            if found:
                todo.append(found)
                break
    while todo:
        header = todo.pop()
        if header.lower() in seen or not os.path.exists(header):
            continue
        seen.add(header.lower())
        with open(header, encoding="latin-1") as f:
            code = f.read()
        for include in INCLUDE.findall(code):
            for base in (os.path.dirname(header), src):
                found = index.get(os.path.normpath(os.path.join(base, include)).lower())
                if found:
                    todo.append(found)
                    break
        # at the start of a line: a class's members are indented
        names |= set(re.findall(r"^(?:[A-Za-z_][\w\s*&:<>,]*?[\s*&])?(\w+)\s*\([^;{}()]*(?:\([^;{}()]*\)[^;{}()]*)*\)\s*;",
                                strip(code), re.M))
    return names


def function_name(text):
    """A function item's name as written (`CFoo::Bar`, `Baz`), or ''."""
    head = strip(text).lstrip()
    if "(" not in head:
        return ""
    before = head.split("(")[0]
    # an operator's name is more than its last word: `CEvent::operator delete` is a member, not a free `delete`
    m = re.search(r"((?:[\w~]+\s*::\s*)*operator\b.*)$", before)
    if m:
        return re.sub(r"\s+", " ", m[1]).strip()
    return before.split()[-1].lstrip("*&")


def hoist(text, stop_line):
    """(the text with its non-function items between functions gathered ahead of the first function, how many moved):
    those above the function at stop_line, or above the last function if it's None (see 5. above)."""
    its = split(text)
    functions = [k for k, (_, _, kind) in enumerate(its) if kind == "f"]
    if not functions:
        return text, 0
    first, last = functions[0], functions[-1]
    if stop_line is not None:
        last = next((k for k in functions if stop_line < text.count("\n", 0, its[k][1]) + 1), last)
    code = strip(text)
    defines = re.findall(r"#\s*define\s+(\w+)", code)
    unsafe = set(re.findall(r"#\s*undef\s+(\w+)", code)) | {d for d in defines if defines.count(d) > 1}
    moved, target, depth, free = {}, first, 0, set()
    for k, (s, e, kind) in enumerate(its[:last]):
        body = strip(text[s:e]).strip()
        directive = re.match(r"#\s*(\w*)", body)
        directive = directive[1] if directive else None
        if kind == "f":
            name = function_name(text[s:e])
            if name and "::" not in name and name not in PROTOTYPED:
                free.add(name)
            if target is None:
                target = k
            continue
        conditional = directive in ("if", "ifdef", "ifndef", "elif", "else", "endif")
        depth += (directive in ("if", "ifdef", "ifndef")) - (directive == "endif")
        if k < first or not body:
            continue
        names = set(IDENTIFIER.findall(body))
        if directive == "define" and target is not None:
            name = re.match(r"#\s*define\s+(\w+)", body)[1]
            passed = "".join(text[its[j][0]:its[j][1]] for j in range(target, k))
            fits = name not in unsafe and name not in IDENTIFIER.findall(strip(passed))
        else:
            fits = directive is None
        if fits and not conditional and depth == 0 and not names & free:
            if target is not None:
                moved.setdefault(target, []).append(k)
        else:
            target = None
    skipped = {k for ks in moved.values() for k in ks}
    out = []
    for k, (s, e, _) in enumerate(its):
        out += [text[its[j][0]:its[j][1]] for j in moved.get(k, [])]
        if k not in skipped:
            out.append(text[s:e])
    return "".join(out), len(skipped)


# --- objects --------------------------------------------------------------------------------------------------------

def function_lines(path):
    """{symbol: (section index, line)} of a /Zd object's functions, the line from each one's .bf record."""
    with open(path, "rb") as f:
        data = f.read()
    table, count = struct.unpack_from("<II", data, 8)
    strings = table + count * coff.SYMBOL_SIZE

    def name(offset):
        raw = data[offset:offset + 8]
        if raw[:4] == b"\0\0\0\0":
            s = strings + struct.unpack_from("<I", raw, 4)[0]
            return data[s:data.index(b"\0", s)].decode("latin-1")
        return raw.rstrip(b"\0").decode("latin-1")

    out, i, current = {}, 0, None
    while i < count:
        offset = table + i * coff.SYMBOL_SIZE
        section, kind, storage, aux = struct.unpack_from("<hHBB", data, offset + 12)
        symbol = name(offset)
        if kind & coff.FUNCTION_TYPE and section > 0 and storage in (coff.EXTERNAL, coff.STATIC):
            current = symbol
            out[symbol] = (section - 1, None)
        elif symbol == ".bf" and current and aux:
            out[current] = (out[current][0], struct.unpack_from("<H", data, offset + coff.SYMBOL_SIZE + 4)[0])
            current = None
        i += 1 + aux
    return out


def own_functions(path, rows):
    """{symbol: section} of the object's own functions with a row (not inline copies, COMDAT selection 2), and its
    section table, as link7.py --compare counted them (until #4869)."""
    with open(path, "rb") as f:
        selection, _ = link7.section_symbols(f.read())
    obj = coff.Object(path)
    functions = obj.functions()
    own = {s: functions[s] for s in rows if s in functions and selection.get(functions[s]) != 2
           and obj.sections[functions[s]]["name"] == ".text"}
    return own, obj


def out_of_place(addresses):
    """How many of a sequence of addresses are out of place: its length less its longest increasing run."""
    tails = []
    for a in addresses:
        i = bisect.bisect_left(tails, a)
        tails[i:i + 1] = [a]
    return len(addresses) - len(tails)


def measure(path, rows):
    own, _ = own_functions(path, rows)
    sequence = [rows[s] for s in sorted(own, key=own.get)]
    return out_of_place(sequence), len(sequence)


def data_order(path):
    """[(section name, symbol)] of an object's `.data` and `.bss` symbols in its order, a static guard by its scope."""
    obj = coff.Object(path)
    out = []
    for s in sorted(obj.symbols.values(), key=lambda s: (s["section"], s["value"])):
        if s["section"] > 0:
            section = obj.sections[s["section"] - 1]["name"]
            if section in (".data", ".bss") and s["name"] != section and not s["name"].startswith("$"):
                out.append((section, re.sub(r"^\?\$S\d+@", "?$S@", s["name"])))
    return out


def compile_source(source, folder, flags=""):
    """try-func.py SOURCE (with flags, if any): (its last line, the object it compiled)."""
    shutil.rmtree(folder, ignore_errors=True)
    command = [sys.executable, os.path.join(ROOT, "tools", "try-func.py"), source, "--keep", folder]
    if flags:
        command += ["--flags", flags]
    result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, errors="replace")
    lines = (result.stdout + result.stderr).strip().splitlines()
    objects = [os.path.join(folder, n) for n in sorted(os.listdir(folder)) if n.endswith(".obj")
               and ".nonmatching" not in n] if os.path.isdir(folder) else []
    return (lines[-1] if lines else ""), (objects[0] if objects else None), result.stdout


# --- the model and the search ----------------------------------------------------------------------------------------

class Model:
    """Groups (a function with a row and the row-less functions after it), their calls, and which wait on their own,
    fitted to the object so that it predicts the object's emission order."""

    def __init__(self, text, zd_object, rows, log, keep_sides=False):
        self.text, self.log = text, log
        self.its = split(text)
        starts = [text.count("\n", 0, s) + 1 for s, _, _ in self.its]
        ends = [text.count("\n", 0, e) + 1 for _, e, _ in self.its]
        self.starts = starts
        own_sections, obj = own_functions(zd_object, rows)
        lines = function_lines(zd_object)
        own = {}
        for symbol, section in own_sections.items():
            line = lines.get(symbol, (None, None))[1]
            k = next((k for k, (_, _, kind) in enumerate(self.its) if kind == "f" and line is not None
                      and starts[k] <= line < ends[k]), None)
            if k is None:
                log(f"warning: {symbol} (line {line}) isn't in a function the splitter found")
                continue
            own[symbol] = (section, k)
        per_item = {}
        for symbol, (_, k) in own.items():
            per_item.setdefault(k, []).append(symbol)
        self.fslots = [k for k, (_, _, kind) in enumerate(self.its) if kind == "f"]
        groups = []
        for k in self.fslots:
            if k in per_item or not groups:
                groups.append([k])
            else:
                groups[-1].append(k)
        self.groups = groups
        self.gaddr, group_of, self.fragile = [], {}, []
        for gi, g in enumerate(groups):
            addresses = [rows[s] for k in g for s in per_item.get(k, [])]
            self.gaddr.append(min(addresses) if addresses else -1)
            if keep_sides and FRAGILE & set(addresses):
                self.fragile.append(gi)
            for k in g:
                group_of[k] = gi
        symbol_group = {s: group_of[k] for s, (_, k) in own.items()}
        self.symbol_group = symbol_group
        calls = [set() for _ in groups]
        for symbol, (section, k) in own.items():
            for _, index, _ in obj.sections[section]["relocations"]:
                g = symbol_group.get(obj.symbols[index]["name"])
                if g is not None and g != group_of[k]:
                    calls[group_of[k]].add(g)
        # and the calls cl may have inlined: an own function's name in a body
        by_name = {}
        for symbol, (_, k) in own.items():
            base = None
            if symbol.startswith("?") and not symbol.startswith("??"):
                base = symbol[1:].split("@")[0]
            elif symbol.startswith("_") and "@" not in symbol:
                base = symbol[1:]
            if base:
                by_name.setdefault(base, set()).add(group_of[k])
        self.used = []
        for gi, g in enumerate(groups):
            body = strip("".join(text[self.its[k][0]:self.its[k][1]] for k in g))
            names = set(IDENTIFIER.findall(body))
            self.used.append(names)
            for name in set(IDENTIFIER.findall(body[body.find("{"):])):
                calls[gi] |= by_name.get(name, set()) - {gi}
        self.calls = calls
        emitted = []
        for section in sorted({sec for sec, _ in own.values()}):
            g = next(group_of[k] for sec, k in own.values() if sec == section)
            if g not in emitted:
                emitted.append(g)
        self.emitted = emitted
        self.current = list(range(len(groups)))
        self.intrinsic = set()
        self.fit()
        self.constraints()

    def simulate(self, order, first_pass=False):
        done, now, later = set(), [], []
        for g in order:
            if self.gaddr[g] < 0:
                continue
            if g in self.intrinsic or any(c not in done for c in self.calls[g]):
                later.append(g)
            else:
                done.add(g)
                now.append(g)
        if first_pass:
            return now
        out = now
        while later:
            rest, progress = [], False
            for g in later:
                if all(c in done for c in self.calls[g]):
                    done.add(g)
                    out.append(g)
                    progress = True
                else:
                    rest.append(g)
            if not progress:
                g = rest.pop(0)
                done.add(g)
                out.append(g)
            later = rest
        return out

    def fit(self):
        emitted, current = self.emitted, self.current
        for _ in range(200):
            predicted = self.simulate(current)
            if predicted == emitted:
                break
            i = next(j for j in range(len(predicted)) if predicted[j] != emitted[j])
            x, y = emitted[i], predicted[i]
            now = set(self.simulate(current, True))
            done = set(emitted[:i])
            x_first = all(e < x for e in emitted[:i])
            pending = {c for c in self.calls[x] if c not in done}
            if y in now and (x in now or not x_first):
                self.intrinsic.add(y)  # y came out later than predicted: it waits on its own
            elif pending:
                self.calls[x] -= pending  # x wasn't waiting for these: a name shared with another function
            elif y in now:
                self.intrinsic.add(y)
            else:
                j = emitted.index(y)  # y waited for what the calls don't show: the one emitted before it
                if j and emitted[j - 1] not in self.calls[y]:
                    self.calls[y].add(emitted[j - 1])
                else:
                    break
        self.fits = self.simulate(current) == emitted
        self.log(f"model {'fits' if self.fits else 'does not fit'}; waiting on their own: {len(self.intrinsic)}; "
                 f"out of place now: {self.misplaced(emitted)}")

    def misplaced(self, sequence):
        return out_of_place([self.gaddr[g] for g in sequence])

    def constraints(self):
        groups, its, text = self.groups, self.its, self.text
        self.keyed, last = [], -1
        for g in self.current:
            if self.gaddr[g] >= 0:
                last = self.gaddr[g]
            self.keyed.append(last)
        # lowest slot: after the last non-function item declaring a name the group uses
        declarations, slot = [], 0
        for s, e, kind in its:
            if kind == "f":
                slot += 1
            else:
                names = declared(text[s:e])
                if names:
                    declarations.append((slot, names))
        declared_any = set().union(*[d for _, d in declarations]) if declarations else set()
        current_slot = [self.fslots.index(g[0]) for g in groups]
        self.lowest = [0] * len(groups)
        for gi in range(len(groups)):
            for s, names in declarations:
                if s <= current_slot[gi] and (self.used[gi] & names or "*" in names):
                    self.lowest[gi] = max(self.lowest[gi], s)
        # a free function with no prototype comes before its users
        self.after = [set() for _ in groups]
        for gi, g in enumerate(groups):
            name = function_name(text[its[g[0]][0]:its[g[0]][1]])
            if not name or "::" in name or name in declared_any or name in PROTOTYPED:
                continue
            for gj in range(len(groups)):
                if gj != gi and name in self.used[gj]:
                    self.after[gj].add(gi)

    def on_its_side(self, g, placed):
        """Whether g can come next after placed under --keep-sides: the groups above each fragile one are the ones
        above it now (self.current is range(len(groups)), so they're the lower numbers)."""
        return all((f in placed) == (g > f) for f in self.fragile if f != g) and \
            (g not in self.fragile or len(placed) == g)

    def violations(self, order):
        placed, slot, bad = set(), 0, 0
        for g in order:
            bad += self.lowest[g] > slot or not self.after[g] <= placed or not self.on_its_side(g, placed)
            placed.add(g)
            slot += len(self.groups[g])
        return bad

    def cost(self, order):
        return self.violations(order), self.misplaced(self.simulate(order)), out_of_place(order)

    def given_order(self, symbols):
        """--order: the groups in the order their symbols have in the list, a group none of whose symbols is listed
        right after the group before it in the current order. No constraint of 1. is applied: try-func decides."""
        rank = {s: i for i, s in enumerate(symbols)}
        key, last = [], (-1, 0)
        for g in self.current:
            listed = [rank[s] for s, gs in self.symbol_group.items() if gs == g and s in rank]
            last = (min(listed), 0) if listed else (last[0], last[1] + 1)
            key.append(last)
        return sorted(self.current, key=lambda g: key[g])

    def address_order(self):
        out, placed, slot, left = [], set(), 0, list(self.current)
        while left:
            ready = [g for g in left if self.lowest[g] <= slot and self.after[g] <= placed
                     and self.on_its_side(g, placed)]
            if not ready:
                ready = [min(left, key=lambda g: self.lowest[g])]
                self.log(f"warning: a constraint was forced at slot {slot}")
            g = min(ready, key=lambda g: (self.keyed[g], g))
            out.append(g)
            placed.add(g)
            left.remove(g)
            slot += len(self.groups[g])
        return out

    def android_order(self, android_text, declarations=True):
        """Android's definition order of the groups, by each group's first function's name (overloads paired in
        address order with Android's in text order), under the constraints as address_order has them; a group Android
        lacks goes right after the one with the next lower address."""
        found = {}
        for m in ANDROID_HEAD.finditer(android_text):
            name = re.sub(r"\s+", " ", m[1]).strip()
            found.setdefault("::".join(name.replace(" ", "").split("::")[-2:]), []).append(m.start())
        names = {}
        for g in sorted(range(len(self.groups)), key=lambda g: (self.gaddr[g] < 0, self.gaddr[g])):
            k = self.groups[g][0]
            name = function_name(self.text[self.its[k][0]:self.its[k][1]]).replace(" ", "")
            names.setdefault("::".join(name.split("::")[-2:]), []).append(g)
        key = [None] * len(self.groups)
        for name, gs in names.items():
            for g, position in zip(gs, found.get(name, [])):
                key[g] = (position, 0)
        if not any(key):
            return None
        by_address = sorted(range(len(self.groups)), key=lambda g: (self.gaddr[g] < 0, self.gaddr[g], g))
        last = (-1, 0)
        for g in by_address:
            if key[g] is None:
                key[g] = (last[0], 1 + g)
            else:
                last = key[g]
        # two overloads of a prototype-less free function each "use" the other's name: neither has to wait for it
        group_name = [function_name(self.text[self.its[g[0]][0]:self.its[g[0]][1]]) for g in self.groups]
        after = [{h for h in self.after[g] if group_name[h] != group_name[g]} for g in range(len(self.groups))]
        out, placed, slot, left = [], set(), 0, list(self.current)
        while left:
            ready = [g for g in left if (self.lowest[g] <= slot or not declarations) and after[g] <= placed
                     and self.on_its_side(g, placed)]
            if not ready:
                ready = [min(left, key=lambda g: self.lowest[g])]
            g = min(ready, key=lambda g: (key[g], g))
            out.append(g)
            placed.add(g)
            left.remove(g)
            slot += len(self.groups[g])
        return out

    def search(self, limit, full):
        best = min([self.current, self.address_order()], key=self.cost)
        cost = self.cost(best)
        start = time.time()
        by_address = sorted((g for g in range(len(self.groups)) if self.gaddr[g] >= 0), key=lambda g: self.gaddr[g])
        rank = {g: i for i, g in enumerate(by_address)}
        callers = [set() for _ in self.groups]
        for gi, called in enumerate(self.calls):
            for c in called:
                callers[c].add(gi)

        def anchors(g):
            near = set(self.calls[g]) | callers[g]
            if g in rank:
                for d in (-2, -1, 1, 2):
                    if 0 <= rank[g] + d < len(by_address):
                        near.add(by_address[rank[g] + d])
            near.discard(g)
            return near

        def better():
            nonlocal best, cost
            for g in list(best):
                rest = [x for x in best if x != g]
                position = {x: i for i, x in enumerate(rest)}
                for j in sorted({p for h in anchors(g) for p in (position[h], position[h] + 1)}):
                    candidate = rest[:j] + [g] + rest[j:]
                    c = self.cost(candidate)
                    if candidate != best and c < cost:
                        best, cost = candidate, c
                        return True
            for g in list(best):
                for h in anchors(g):
                    candidate = list(best)
                    i, j = candidate.index(g), candidate.index(h)
                    candidate[i], candidate[j] = candidate[j], candidate[i]
                    c = self.cost(candidate)
                    if c < cost:
                        best, cost = candidate, c
                        return True
            if not full:
                return False
            for i, g in enumerate(best):
                rest = best[:i] + best[i + 1:]
                for j in range(len(best)):
                    if j != i:
                        candidate = rest[:j] + [g] + rest[j:]
                        c = self.cost(candidate)
                        if c < cost:
                            best, cost = candidate, c
                            return True
                if time.time() - start > limit:
                    return False
            return False

        while time.time() - start < limit and better():
            pass
        self.log(f"search: {time.time() - start:.0f}s, predicted {cost[1]} out of place, {cost[2]} groups moved")
        return best

    def write(self, order):
        """The text with the groups in this order: only function items move, into the function slots."""
        ordered = iter([k for g in order for k in self.groups[g]])
        out = []
        for s, e, kind in self.its:
            if kind == "f":
                k = next(ordered)
                out.append(self.text[self.its[k][0]:self.its[k][1]])
            else:
                out.append(self.text[s:e])
        return "".join(out)


# --- Android's order ---------------------------------------------------------------------------------------------------

ANDROID_HEAD = re.compile(r"^[A-Za-z_][\w \*&:<>,]*?\b((?:\w+::)+~?\w+|(?:\w+::)*operator\s*[\w=]+|\w+)\s*\([^;{]*\)\s*"
                          r"(?:const)?\s*(?::[^{;]*)?\{", re.M)


def android_source(source):
    """The text of Android's file of the source (src/Code/ with the same path under src/Game/, or else the one file of
    that name), or None."""
    root = os.environ.get("GTASA_ANDROID")
    if not root:
        roots = [ROOT]
        common = subprocess.run(["git", "-C", ROOT, "rev-parse", "--git-common-dir"], capture_output=True,
                                text=True).stdout.strip()
        if common:
            roots.append(os.path.dirname(os.path.abspath(os.path.join(ROOT, common))))
        root = next((p for p in (os.path.normpath(os.path.join(r, "..", "gtasa-android")) for r in roots)
                     if os.path.isdir(p)), None)
    if not root or not source.startswith("src/Game/"):
        return None
    code = os.path.join(root, "src", "Code")
    path = os.path.join(code, source[len("src/Game/"):])
    if not os.path.isfile(path):
        base = os.path.basename(source).lower()
        matches = [os.path.join(d, n) for d, _, files in os.walk(code) for n in files if n.lower() == base]
        if len(matches) != 1:
            return None
        path = matches[0]
    with open(path, encoding="latin-1") as f:
        return f.read()


# --- one file ---------------------------------------------------------------------------------------------------------

def gather(source, original, zd_object, rows, folder, log):
    """--hoist: (the gathered text, its /Zd object), checked as 5. above says, or raises with the file put back."""
    lines = function_lines(zd_object)
    fragile = [lines[s][1] for s in rows if rows[s] in FRAGILE and s in lines and lines[s][1] is not None]
    text, count = hoist(original, min(fragile) if fragile else None)
    log(f"hoist: {count} items gathered ahead of the first function"
        + (f", above line {min(fragile)} (the first count-fragile function)" if fragile else ""))
    if not count:
        return original, zd_object
    if sorted(text.splitlines(True)) != sorted(original.splitlines(True)):
        raise ValueError("the gathered text isn't a permutation of the file's lines")
    path = os.path.join(ROOT, source)
    with open(path, "w", encoding="latin-1", newline="") as f:
        f.write(text)
    try:
        line, _, _ = compile_source(source, os.path.join(folder, "new"))
        _, hoisted, _ = compile_source(source, os.path.join(folder, "hoisted"), "/Zd")
    finally:
        with open(path, "w", encoding="latin-1", newline="") as f:
            f.write(original)
    if line != "0 failed" or not hoisted:
        raise ValueError(f"with its declarations gathered, try-func says {line}")
    if data_order(hoisted) != data_order(zd_object):
        raise ValueError("with its declarations gathered, its .data or .bss comes out in another order")
    log(f"hoist: {measure(hoisted, rows)[0]} out of place with the declarations gathered, the data in its order")
    return text, hoisted


def write_file(path, text):
    with open(path, "w", encoding="latin-1", newline="") as f:
        f.write(text)


def reorder(source, options, log):
    """Returns (before, after, total) and leaves the file as written, or raises. Whatever
    happens, the file ends up as it was or with the order found (never with --dry-run), and that is checked."""
    path = os.path.join(ROOT, source)
    with open(path, encoding="latin-1", newline="") as f:
        original = f.read()
    final = original
    try:
        result, final = search_orders(source, path, original, options, log)
        return result
    finally:
        write_file(path, final)
        with open(path, encoding="latin-1", newline="") as f:
            if f.read() != final:
                raise ValueError(f"{source} on disk isn't the text it should have been left with")


def search_orders(source, path, original, options, log):
    """reorder()'s work: ((before, after, total), the text the file is to be left with). It may leave any
    text in the file: reorder() writes the one returned, and original when it raises."""
    global PROTOTYPED
    PROTOTYPED = header_prototypes(source)
    rows = {f.name: f.address for f in placed.functions() if f.source == source}
    folder = build.private_folder("reorder")
    line, zd_object, _ = compile_source(source, os.path.join(folder, "zd"), "/Zd")
    if not zd_object:
        raise ValueError(f"{source} didn't compile with /Zd: {line}")
    before, total = measure(zd_object, rows)
    log(f"{source}: {before} of {total} functions out of place")
    if not before:
        return (before, before, total), original
    text, best, best_object = original, before, None
    if options.hoist:
        text, zd_object = gather(source, original, zd_object, rows, folder, log)
    for round_ in range(options.rounds):
        ending = "" if text.endswith("\n") else "\n"
        model = Model(text + ending, zd_object, rows, log, options.keep_sides)
        orders = {"neighbours": lambda: model.search(options.time, False)}
        if options.order:
            with open(options.order) as f:
                listed = [line.strip() for line in f if line.strip() and not line.startswith("#")]
            orders = {"given": lambda: model.given_order(listed)}
        elif not options.quick:
            orders["full"] = lambda: model.search(options.time, True)
            orders["address"] = model.address_order
            android = android_source(source)
            if android:
                orders["android"] = lambda: model.android_order(android)
                # the declarations rule is a name match, so it can hold a function back that would compile
                orders["android, past declarations"] = lambda: model.android_order(android, False)
        tried, found = set(), None
        for kind, make in orders.items():
            order = make()
            if order is None:
                continue
            candidate = model.write(order)
            if ending:
                candidate = candidate[:-1]
            if candidate == text or candidate in tried:
                continue
            tried.add(candidate)
            if sorted(candidate.splitlines(True)) != sorted(original.splitlines(True)):
                raise ValueError("the new order isn't a permutation of the file's lines")
            write_file(path, candidate)
            line, new_object, _ = compile_source(source, os.path.join(folder, "new"))
            if line != "0 failed" or not new_object:
                log(f"{kind} order: try-func says {line}")
                continue
            after, _ = measure(new_object, rows)
            moved = out_of_place(order)
            log(f"{kind} order: {after} out of place compiled, {moved} groups moved")
            if after < best and (found is None or (after, moved) < found[:2]):
                found = (after, moved, candidate, shutil.copy(new_object, os.path.join(folder, "best.obj")))
        if found is None:
            break
        best, _, text, best_object = found
        if round_ + 1 < options.rounds:
            write_file(path, text)
            _, zd_object, _ = compile_source(source, os.path.join(folder, "zd"), "/Zd")
            if not zd_object:
                break
    if best_object is None or options.dry_run:
        return (before, best if best_object is not None else before, total), original
    return (before, best, total), text


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("sources", nargs="+", help="source files, as src/Game/FrontEnd/hud.cpp")
    parser.add_argument("--dry-run", action="store_true", help="only report the counts: write nothing")
    parser.add_argument("--quick", action="store_true", help="only the neighbour search, not the full one or address order")
    parser.add_argument("--time", type=float, default=600, help="the search's limit in seconds (default 600)")
    parser.add_argument("--rounds", type=int, default=1, help="searches, each refitted on the last (default 1)")
    parser.add_argument("--verbose", action="store_true", help="print the model's and the search's progress")
    parser.add_argument("--hoist", action="store_true",
                        help="first gather the declarations among the functions, down to the first count-fragile one")
    parser.add_argument("--order", metavar="FILE",
                        help="try only this definition order: the decorated names, one per line (see 7.)")
    parser.add_argument("--keep-sides", action="store_true",
                        help="keep each function on its side of every count-fragile function")
    options = parser.parse_args()
    if os.path.exists(build.DOESNT_MATCH):
        sys.exit("the last build didn't match: get build.py to \"matches\" first")

    def log(message):
        if options.verbose:
            print("  " + message, file=sys.stderr, flush=True)

    status = 0
    for given in options.sources:
        source = os.path.relpath(os.path.abspath(given), ROOT).replace(os.sep, "/")
        try:
            before, after, total = reorder(source, options, log)
        except ValueError as error:
            print(f"{source}: left as it was: {error}", flush=True)
            status = 1
            continue
        verb = "would go" if options.dry_run else "goes"
        if after < before:
            print(f"{source}: {verb} from {before} of {total} functions out of place to {after}", flush=True)
        else:
            print(f"{source}: {before} of {total} functions out of place, no better order found", flush=True)
    sys.exit(status)


if __name__ == "__main__":
    main()
