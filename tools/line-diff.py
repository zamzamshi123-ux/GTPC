#!/usr/bin/env python3
"""Diff a function's DWARF line table, as our source gives it under libGTASA's compiler, against libGTASA.so's.

    tools/line-diff.py SOURCE ADDRESS [-v] [--text FILE] [--prelude FILE] [--line N] [--android]
    tools/line-diff.py --fakematch [-j 8] [--json OUT]

The Android build's r15c clang reproduces the original's line table (its rows' lines, columns and is_stmt flags), so a
statement written the original's way gets the original's rows. This compiles OUR text of one function with it, in place
of Android's definition in a copy of Android's source of the unit (so everything it uses is declared), and lines its
rows up with libGTASA.so's for the same function.

It only reads: nothing in this checkout or in Android's is written (the compiles go to a temporary directory, or to
--keep), and nothing it does is linked. From ../gtasa-android (GTASA_ANDROID overrides, and from a worktree the main
checkout's sibling is found) it needs lib/armeabi-v7a/libGTASA.so, src/ (the unit's file and Android's -Isrc),
tools/cc.sh (run with GTASA_CLANG=linux, so the Linux NDK r15c's ndk-clang++ rather than wine) and its devenv profile's
.devenv/profile/bin (ndk-clang++, llvm-dwarfdump, llvm-objdump, llvm-readelf); ANDROID_NDK_HOME is taken from the
environment, or from the devenv's ndk-clang++ wrapper. llvm-undname comes from this checkout's devenv. Linux only, as cc.sh is.

1. Our definition (from SOURCE, or from --text, a file holding another text of it) replaces Android's, under `#line`
   directives that keep our file's line numbers (and a file name of its own, as they can be another function's in
   Android's file). Multi-line statements are put on their first line. --prelude adds declarations ahead of it for
   names Android's file doesn't have. It's compiled with Android's tools/cc.sh (GTASA_CLANG=linux, Android's -I, and
   -fno-access-control, as our text can use members Android's class makes private). Of overloads, on both sides, the
   definition is the one whose parameter count, then parameter types, fit llvm-undname's reading of the decorated name.
2. Android's line numbers aren't the original's (Timer.cpp's UpdateVariables is at 118 in Android, 369 in libGTASA), so
   lines are paired by the code: both functions' instructions (mnemonic, callee) are aligned with difflib, each pair
   votes for (our line, original line), and the heaviest chain that never goes back in either file is the mapping.
   Where one original line has the code of several of ours with nothing else between (a one-line if), those are
   joined and the function compiled again, so the columns line up (`layout:`).
3. Reported, in our file's line numbers:
   - `split`  one original line has the code of two or more of ours (an extra local, a statement written in two);
   - `merge`  one line of ours has the code of two or more original lines (two statements in one);
   - `moved`  a line of ours whose code is an original line the chain couldn't pair: a statement in another order;
   - `ours`   a line of ours with rows no original line pairs with; `orig` the other way round;
   - `col`    a paired line whose columns differ beyond its offset (an operator order, a macro against an inline: a
              macro's expansion has one column, a written-out sum one per operator, a cast or a local one more);
   - `shift`  the same columns, but moved by other than the indentation (a tab or four spaces a depth): text of
              another length ahead of the line's code, such as `uint32 key2 = ` against `key = `;
   - `stmt`   a column that is a statement start (is_stmt, shown without `~`) on one side only;
   - `hdr`    an inlined header function whose rows span another number of lines (an if/else against a ternary);
   - `kw`, `wrap` (with -v) layout only: `if (` against `if(`, a statement the original also wraps.
   The same diff runs on Android's own text as a baseline, and a hunk it has too is marked `=`: the original was
   written differently from both texts there. --android shows that diff alone; -v also prints the line pairing.

Most `col` hunks with the same count of columns are spacing (`a*b` against `a * b`); a missing row proves nothing,
as clang folds stores into selects and drops no-op statements without one; and where Android's function is a mobile
rewrite (a different sequence of calls, a low similarity on Android's line too), nothing here applies.
"""
import argparse
import bisect
import collections
import difflib
import glob
import json
import os
import re
import subprocess
import sys
import tempfile

PC = os.environ.get("GTASA_PC", os.getcwd())


def _android_root():
    """../gtasa-android next to this checkout (or next to the main checkout, from a worktree)."""
    if os.environ.get("GTASA_ANDROID"):
        return os.environ["GTASA_ANDROID"]
    roots = [PC]
    common = subprocess.run(["git", "-C", PC, "rev-parse", "--git-common-dir"], capture_output=True,
                            text=True).stdout.strip()
    if common:
        roots.append(os.path.dirname(os.path.abspath(os.path.join(PC, common))))
    for r in roots:
        p = os.path.normpath(os.path.join(r, "..", "gtasa-android"))
        if os.path.isdir(p):
            return p
    sys.exit("no ../gtasa-android: set GTASA_ANDROID")


ANDROID = _android_root()
LIB = os.path.join(ANDROID, "lib", "armeabi-v7a", "libGTASA.so")
BIN = os.path.join(ANDROID, ".devenv", "profile", "bin")
def _ndk_root():
    """ANDROID_NDK_HOME, or the NDK that Android's devenv wrapper for ndk-clang++ runs."""
    if os.environ.get("ANDROID_NDK_HOME"):
        return os.environ["ANDROID_NDK_HOME"]
    try:
        with open(os.path.join(BIN, "ndk-clang++")) as f:
            m = re.search(r"(\S+)/toolchains/llvm/prebuilt/", f.read())
        if m:
            return m.group(1)
    except OSError:
        pass
    sys.exit("no ANDROID_NDK_HOME, and no ndk-clang++ in Android's devenv profile")


NDK = _ndk_root()


def tool(name):
    p = os.path.join(BIN, name)
    return p if os.path.exists(p) else name


# ---------------------------------------------------------------------------------------------------------------
# C++ tokens

TOKEN = re.compile(r"""
    (?P<ws>[ \t\r\f\v]+)
  | (?P<nl>\n)
  | (?P<lc>//[^\n]*)
  | (?P<bc>/\*.*?\*/)
  | (?P<pp>^[ \t]*\#(?:[^\n\\]|\\.|\\\n)*)
  | (?P<str>L?"(?:[^"\\\n]|\\.)*")
  | (?P<chr>L?'(?:[^'\\\n]|\\.)*')
  | (?P<num>(?:0[xX][0-9a-fA-F]+|\d+\.?\d*(?:[eE][+-]?\d+)?|\.\d+(?:[eE][+-]?\d+)?)[uUlLfF]*)
  | (?P<id>[A-Za-z_]\w*)
  | (?P<op>::|->\*?|\+\+|--|<<=|>>=|<<|>>|<=|>=|==|!=|&&|\|\||[-+*/%&|^]=|\.\.\.|\.\*|[-+*/%&|^~!=<>?:;,.()\[\]{}\#])
""", re.X | re.S | re.M)


def tokens(text):
    """[(kind, text, line, col)] with comments and whitespace dropped; line is 1-based, col 1-based in characters (a
    tab is one column, as clang counts)."""
    out, line, lstart, pos = [], 1, 0, 0
    while pos < len(text):
        m = TOKEN.match(text, pos)
        if not m:
            out.append(("other", text[pos], line, pos - lstart + 1))
            pos += 1
            continue
        kind, s = m.lastgroup, m.group()
        if kind not in ("ws", "nl", "lc", "bc"):
            out.append((kind, s, line, pos - lstart + 1))
        nls = s.count("\n")
        if nls:
            line += nls
            lstart = pos + s.rfind("\n") + 1
        pos = m.end()
    return out


_TOKCACHE = {}


def _tokens_cached(text):
    key = hash(text)
    if key not in _TOKCACHE:
        _TOKCACHE.clear()
        _TOKCACHE[key] = tokens(text)
    return _TOKCACHE[key]


def find_definitions(text, qual, params=False):
    """[(first line, last line, open-brace line, parameter count)] for each definition of `qual` (A::B::name) at
    namespace scope in `text`. The first line is the line of the name's first part (the return type is expected on
    it), the last is the closing brace's. With `params`, each also has a fifth item: the parameters' token texts, a
    list per parameter (for `signature_score`)."""
    parts = qual.split("::")
    if parts[-1].split("operator")[-1] not in text:
        return []
    toks = _tokens_cached(text)
    n = len(toks)
    out = []
    depth = 0
    i = 0
    while i < n:
        k, s = toks[i][0], toks[i][1]
        if s == "{":
            depth += 1
        elif s == "}":
            depth -= 1
        if depth == 0 and k == "id" and s == parts[0] and (i == 0 or toks[i - 1][1] != "::"):
            j, ok = i, True
            for p in parts[1:]:
                if j + 2 < n and toks[j + 1][1] == "::" and toks[j + 2][1] == p:
                    j += 2
                elif p.startswith("~") and j + 3 < n and toks[j + 1][1] == "::" and toks[j + 2][1] == "~" \
                        and toks[j + 3][1] == p[1:]:
                    j += 3
                elif p.startswith("operator") and j + 2 < n and toks[j + 1][1] == "::" and toks[j + 2][1] == "operator":
                    j += 2
                    while j + 1 < n and toks[j + 1][1] != "(":
                        j += 1
                else:
                    ok = False
                    break
            if ok and len(parts) == 1 and i > 0 and toks[i - 1][1] in (".", "->"):
                ok = False
            if ok and j + 1 < n and toks[j + 1][1] == "(":
                # the parameter list, then qualifiers or an initializer list, then { (a definition) or ; (not)
                k2, d, commas, empty, plist = j + 1, 0, 0, True, [[]]
                while k2 < n:
                    t = toks[k2][1]
                    if t in "([{":
                        d += 1
                    elif t in ")]}":
                        d -= 1
                        if d == 0:
                            break
                    elif t == "," and d == 1:
                        commas += 1
                        plist.append([])
                        k2 += 1
                        continue
                    elif d >= 1 and not (t == "void" and toks[k2 + 1][1] == ")" and toks[k2 - 1][1] == "("):
                        empty = False
                    if not (d == 1 and t == "("):
                        plist[-1].append(t)
                    k2 += 1
                k3 = k2 + 1
                while k3 < n and toks[k3][1] not in ("{", ";"):
                    k3 += 1
                if k3 < n and toks[k3][1] == "{":
                    d, k4 = 0, k3
                    while k4 < n:
                        if toks[k4][1] == "{":
                            d += 1
                        elif toks[k4][1] == "}":
                            d -= 1
                            if d == 0:
                                break
                        k4 += 1
                    item = (toks[i][2], toks[k4][2], toks[k3][2], 0 if empty else commas + 1)
                    out.append(item + (([] if empty else plist,) if params else ()))
                    i = k4 + 1
                    continue
        i += 1
    return out


def strip_comment(line):
    """`line` without a trailing // comment (outside string and character literals)."""
    q = None
    i = 0
    while i < len(line):
        c = line[i]
        if q:
            if c == "\\":
                i += 1
            elif c == q:
                q = None
        elif c in "\"'":
            q = c
        elif line.startswith("//", i):
            return line[:i].rstrip()
        elif line.startswith("/*", i):
            j = line.find("*/", i + 2)
            if j < 0:
                return line[:i].rstrip()
            i = j + 1
        i += 1
    return line


CONTROL = re.compile(r"^\s*(if|else|for|while|switch|do|case|default)\b")
BINARY_START = re.compile(r"^\s*(\*|/(?![/*])|%|\+|-(?!>)|&&|\|\||\?|:(?!:)|\.(?!\.)|->|\||&|\^|<|>|==|!=)")


def fold(lines, first, joins=(), folded=None):
    """Our text with each multi-line statement on its first line, as [text], with `#line` directives so that every
    line keeps its number: clang gives a continuation line's code that line's number, which pairs one original line
    with two of ours. The original's own continuation lines then show as a `merge`. A line in `joins` is put on
    the line before it too (the second pass: the original wrote those on one line). The lines that took others are
    added to `folded`."""
    out, cur, curno, depth = [], None, None, 0
    clean = [strip_comment(l) for l in lines]
    for i, l in enumerate(clean):
        no = first + i
        s = l.strip()
        if s.startswith("#") or (cur is None and not s):
            if cur is not None:
                out += [f"#line {curno}", cur]
                cur = None
            out += [f"#line {no}", l]
            continue
        if cur is not None and s:
            prev = cur.rstrip()
            last = prev[-1:] if prev else ""
            cont = depth > 0 or (last not in (";", "{", "}") and (
                re.search(r"(&&|\|\||[-+*/%=,?|&^<>(\[])$", prev) or
                (BINARY_START.match(s) and not CONTROL.match(cur) and last != ":")))
            if cont or no in joins:
                cur = prev + " " + s
                depth += l.count("(") + l.count("[") - l.count(")") - l.count("]")
                if folded is not None and cont:
                    folded.add(curno)
                continue
            out += [f"#line {curno}", cur]
            cur = None
        if not s:
            continue
        cur, curno = l, no
        depth = l.count("(") + l.count("[") - l.count(")") - l.count("]")
    if cur is not None:
        out += [f"#line {curno}", cur]
    return out


def joinable(mapping, rows_lines, text_lines, first):
    """Lines of ours to put on the line before them: where one original line has the code of several of ours
    (`split`), and nothing between them has code of another original line, the original wrote them on one line
    (a one-line if, a declaration and its statement); joining ours the same way lines their columns up. Returns
    {line} of the lines to join (each one's predecessors up to the group's first)."""
    b2o = collections.defaultdict(list)
    for a, b in mapping:
        b2o[b].append(a)
    owner = collections.defaultdict(set)
    for a, b in mapping:
        owner[a].add(b)
    joins = set()
    for b, al in b2o.items():
        if len(al) < 2:
            continue
        lo, hi = min(al), max(al)
        if any(owner[x] - {b} for x in range(lo, hi + 1)) or any(x in rows_lines and x not in al
                                                                    for x in range(lo + 1, hi)):
            continue
        # only brace lines, blanks and comments between them
        between = [text_lines[x - first].strip() for x in range(lo + 1, hi) if 0 <= x - first < len(text_lines)]
        if any(strip_comment(t).strip() not in ("", "{", "}") and x not in al
               for t, x in zip(between, range(lo + 1, hi))):
            continue
        joins.update(range(lo + 1, hi + 1))
    return joins


def _undname(decorated):
    """(`A::B::name`, [each parameter's type, as llvm-undname writes it]) from an MSVC decorated name, or None."""
    if not decorated.startswith("?"):
        return None
    exe = next((p for p in (tool("llvm-undname"),
                            os.path.join(PC, ".devenv", "profile", "bin", "llvm-undname")) if os.path.exists(p)),
               "llvm-undname")
    try:
        out = run([exe, decorated]).stdout.strip().splitlines()[-1]
    except (OSError, IndexError):
        out = ""
    m = re.search(r"([\w:~]+(?:operator\S*?)?)\((.*)\)", out)
    if not m:
        return None
    name = m.group(1).split(" ")[-1]
    params, d, cur, types = m.group(2).strip(), 0, "", []
    if params in ("", "void"):
        return name, []
    for c in params:
        d += c in "(<" and 1 or (c in ")>" and -1 or 0)
        if c == "," and d == 0:
            types.append(cur.strip())
            cur = ""
        else:
            cur += c
    return name, types + [cur.strip()]


def undecorate(decorated):
    """(`A::B::name`, parameter count or None) from an MSVC decorated name, by llvm-undname."""
    u = _undname(decorated)
    if u:
        return u[0], len(u[1])
    return msvc_name(decorated), None


def signature(decorated):
    """The parameter types llvm-undname gives an MSVC decorated name (a list of strings), or None."""
    u = _undname(decorated)
    return u[1] if u else None


BUILTIN = {"void", "bool", "char", "short", "int", "long", "float", "double", "signed", "unsigned", "__int64",
           "wchar_t"}
TAGGED = re.compile(r"\b(?:class|struct|union|enum)\s+([\w:]+)")


def _param_fits(undname_type, toks):
    """Whether a definition's parameter (its token texts) can be llvm-undname's type: the same `*`s and `&`s, and the
    same class, struct, union or enum name, or for a built-in type the same built-in words where the text has any (a
    typedef such as UInt32 is taken to fit)."""
    if "=" in toks:
        toks = toks[:toks.index("=")]
    if "(" in toks:   # a function pointer: not compared
        return True
    toks = ["*" if t == "[" else t for t in toks if t != "]" and not re.fullmatch(r"\d\w*", t)]
    ids = [t for t in toks if re.fullmatch(r"\w+", t) and t not in ("const", "volatile")]
    if len(ids) > 1 and ids[-1] not in BUILTIN:
        ids = ids[:-1]   # the parameter's name
    if "".join(t for t in toks if t in "*&") != "".join(c for c in undname_type if c in "*&"):
        return False
    tag = TAGGED.search(undname_type)
    if tag:
        return tag.group(1).split("::")[-1] in ids
    words = {w for w in re.findall(r"\w+", undname_type) if w in BUILTIN}
    mine = {w for w in ids if w in BUILTIN}
    return not mine or (mine | {"int"}) == (words | {"int"})


def signature_score(sig, params):
    """How many of a definition's parameters (find_definitions(..., params=True)'s fifth item) fit `sig`, a
    signature() list; -1 when the counts differ."""
    if sig is None or len(sig) != len(params):
        return -1
    return sum(_param_fits(t, p) for t, p in zip(sig, params))


def by_signature(defs, sig):
    """Of find_definitions(..., params=True)'s `defs`, those whose parameter types fit `sig` best, in their order."""
    scores = [signature_score(sig, d[4]) for d in defs]
    return [d for d, s in zip(defs, scores) if s == max(scores)]


def pick_definition(defs, decorated):
    """Our definition of `decorated` among find_definitions(..., params=True)'s `defs`: overloads by their parameter
    count, then by how many parameter types fit llvm-undname's (CSkidmarks::RegisterOne's two take seven each); of
    several left (a draft's #ifdef NONMATCHING copy), the last."""
    _, count = undecorate(decorated)
    if count is not None and any(d[3] == count for d in defs):
        defs = [d for d in defs if d[3] == count]
    return by_signature(defs, signature(decorated))[-1]


def msvc_name(decorated):
    """`A::B::name` from an MSVC decorated name (or a C name)."""
    if not decorated.startswith("?"):
        return decorated.lstrip("_")
    s = decorated[1:]
    special = None
    if s.startswith("?"):
        code = s[1]
        special = {"0": "ctor", "1": "dtor", "4": "operator=", "8": "operator==", "9": "operator!=",
                   "A": "operator[]", "H": "operator+", "G": "operator-", "D": "operator*", "Y": "operator+=",
                   "Z": "operator-=", "X": "operator*="}.get(code)
        s = s[2:]
        if code == "_":
            special = None
    names = []
    while s and not s.startswith("@"):
        m = re.match(r"([^@]+)@", s)
        if not m:
            break
        names.append(m.group(1))
        s = s[m.end():]
    if special in ("ctor", "dtor"):
        cls = names[0]
        names.insert(0, cls if special == "ctor" else "~" + cls)
    elif special:
        names.insert(0, special)
    return "::".join(reversed(names))


# ---------------------------------------------------------------------------------------------------------------
# objects and line tables

def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, errors="replace", **kw)


ROW = re.compile(r"^\s*0x([0-9a-f]+)\s+(\d+)\s+(\d+)\s+(\d+)\s+\d+\s+\d+\s+\d+\s*(.*)$")


def parse_lines(text):
    """[(files, rows, set_address offsets)] from `llvm-dwarfdump --debug-line [-v]`; a row is (address, file index,
    line, column, flags)."""
    out, dirs, files, rows, sets, cur = [], {}, {}, None, None, None
    for l in text.splitlines():
        if l.startswith("debug_line["):
            dirs, files, rows, sets = {}, {}, [], []
            out.append((files, rows, sets))
            continue
        m = re.match(r'^include_directories\[\s*(\d+)\] = "(.*)"', l)
        if m:
            dirs[int(m.group(1))] = m.group(2)
            continue
        m = re.match(r"^file_names\[\s*(\d+)\]:", l)
        if m:
            cur = int(m.group(1))
            continue
        m = re.match(r'^\s+name: "(.*)"', l)
        if m and cur is not None:
            files[cur] = m.group(1)
            continue
        m = re.match(r"^\s+dir_index: (\d+)", l)
        if m and cur is not None:
            d = dirs.get(int(m.group(1)))
            files[cur] = os.path.basename(files[cur])
            cur = None
            continue
        m = re.match(r"^(0x[0-9a-f]+): 00 DW_LNE_set_address", l)
        if m and rows is not None:
            sets.append((int(m.group(1), 16), len(rows)))
            continue
        m = ROW.match(l)
        if m and rows is not None:
            rows.append((int(m.group(1), 16), int(m.group(4)), int(m.group(2)), int(m.group(3)), m.group(5)))
    return out


class Elf:
    """Function symbols and line-table rows of an object or of libGTASA.so."""

    def __init__(self, path):
        self.path = path
        self.rel = path.endswith(".o")
        # llvm-readelf, not pyelftools: libGTASA.so's symbol table takes pyelftools half a minute
        syms, self.funcs, self.sections = {}, {}, {}
        for l in run([tool("llvm-readelf"), "-sW", path]).stdout.splitlines():
            m = re.match(r"^\s*(\d+): ([0-9a-f]+)\s+(\d+) (\w+)\s+\w+\s+\w+\s+(\w+)\s*(.*)$", l)
            if not m:
                if "Symbol table '.dynsym'" in l:
                    syms = {}
                continue
            num, value, size, typ, ndx, name = m.groups()
            value, size = int(value, 16), int(size)
            syms[int(num)] = (int(ndx) if ndx.isdigit() else -1, value & ~1 if typ != "SECTION" else 0)
            if typ == "FUNC" and size and name not in self.funcs:
                self.funcs[name] = (value & ~1, size, int(ndx) if ndx.isdigit() else -1)
        for l in run([tool("llvm-readelf"), "-SW", path]).stdout.splitlines():
            m = re.match(r"^\s*\[\s*(\d+)\] (\S+)", l)
            if m:
                self.sections[int(m.group(1))] = m.group(2)
        self._seqs, self._cus = None, {}
        if self.rel:
            relocs, inside = {}, False
            for l in run([tool("llvm-readelf"), "-rW", path]).stdout.splitlines():
                if l.startswith("Relocation section"):
                    inside = "'.rel.debug_line'" in l or "'.rela.debug_line'" in l
                    continue
                m = re.match(r"^([0-9a-f]+)\s+([0-9a-f]+)\s+R_", l)
                if inside and m:
                    relocs[int(m.group(1), 16)] = syms[int(m.group(2), 16) >> 8]
            files, rows, sets = parse_lines(run([tool("llvm-dwarfdump"), "--debug-line", "-v", path]).stdout)[0]
            self.files = files
            self._seqs = []
            for (off, first), (_, last) in zip(sets, sets[1:] + [(None, len(rows))]):
                target = next((relocs[o] for o in range(off, off + 8) if o in relocs), None)
                if target:
                    self._seqs.append((target[0], [(r[0] + target[1],) + r[1:] for r in rows[first:last]]))

    def rows(self, name, first=False):
        """[(address, file, line, column, is_stmt)] for function `name`, address order, last row per address (the
        first with `first`)."""
        start, size, shndx = self.funcs[name]
        stop = start + size
        if self.rel:
            seq = [r for sec, rs in self._seqs if sec == shndx for r in rs]
            files = self.files
        else:
            out = run([tool("llvm-dwarfdump"), f"--lookup={start:#x}", self.path]).stdout
            m = re.search(r"DW_AT_stmt_list\s+\((0x[0-9a-f]+)\)", out)
            if not m:
                return []
            if m.group(1) not in self._cus:
                self._cus[m.group(1)] = parse_lines(run([tool("llvm-dwarfdump"), f"--debug-line={m.group(1)}",
                                                         self.path]).stdout)[0]
            files, seq, _ = self._cus[m.group(1)]
        out = []
        for addr, file, line, col, flags in seq:
            if not start <= addr < stop or "end_sequence" in flags:
                continue
            r = (addr, files.get(file, "?"), line, col, "is_stmt" in flags)
            if out and out[-1][0] == addr:
                if not first:
                    out[-1] = r
            else:
                out.append(r)
        out.sort(key=lambda r: r[0])
        return out

    def insns(self, name):
        """[(address, normalised instruction)]: the mnemonic, and a call's callee."""
        start, size, shndx = self.funcs[name]
        cmd = [tool("llvm-objdump"), "-d", "--no-show-raw-insn", f"--start-address={start:#x}",
               f"--stop-address={start + size:#x}"]
        if self.rel:
            cmd += ["-r", f"--section={self.sections[shndx]}"]
        out = []
        for l in run(cmd + [self.path]).stdout.splitlines():
            m = re.match(r"^\s+([0-9a-f]+):\s+R_ARM_THM_(?:CALL|JUMP24)\s+(\S+)", l)
            if m and out and out[-1][0] == int(m.group(1), 16):
                out[-1][1] = "call " + m.group(2)
                continue
            if re.search(r"\sR_ARM_|\.(word|short|byte)\b|^\s+[0-9a-f]+:\s+[0-9a-f]{2} ", l):
                continue   # relocations and literal pools
            m = re.match(r"^\s+([0-9a-f]+):\s+(\S+)\s*(.*)$", l)
            if m:
                mn = m.group(2).split(".")[0]
                if mn in ("bl", "blx"):
                    t = re.search(r"<([^>+@]+)", m.group(3))
                    mn = "call " + (t.group(1) if t and not self.rel else "?")
                out.append([int(m.group(1), 16), mn])
                continue
            m = re.match(r"^\s+([0-9a-f]+):\s+R_ARM_THM_(?:CALL|JUMP24)\s+(\S+)", l)
            if m and out and out[-1][0] == int(m.group(1), 16):
                out[-1][1] = "call " + m.group(2)
        return [tuple(x) for x in out]


def joined(elf, name, mainfile):
    """[(normalised instruction, (file, line, column, is_stmt) or None)] per instruction; file is None for the
    main file."""
    rows = elf.rows(name)
    addrs = [r[0] for r in rows]
    out = []
    for addr, ins in elf.insns(name):
        k = bisect.bisect_right(addrs, addr) - 1
        if k < 0:
            out.append((ins, None))
            continue
        _, f, line, col, st = rows[k]
        out.append((ins, (None if f == mainfile else f, line, col, st)))
    return out, rows


# ---------------------------------------------------------------------------------------------------------------
# compiling

def android_source(qual, hint=None):
    """(Android source path, definitions) for `qual`: the unit's file if `hint`'s basename has one, else any."""
    base = os.path.basename(hint) if hint else None
    cands = []
    if base:
        cands = glob.glob(os.path.join(ANDROID, "src", "**", base), recursive=True)
    for p in cands:
        with open(p, errors="replace") as f:
            d = find_definitions(f.read(), qual, params=True)
        if d:
            return p, d
    out = run(["grep", "-rlE", r"\b" + re.escape(qual.split("::")[-1]) + r"\s*\(", os.path.join(ANDROID, "src"),
               "--include=*.cpp", "--include=*.c"]).stdout.split()
    for p in out:
        with open(p, errors="replace") as f:
            d = find_definitions(f.read(), qual, params=True)
        if d:
            return p, d
    return None, []


def compile_unit(src_text, path, out):
    """Compile `src_text` as Android's `path` would be; (ok, stderr)."""
    d = os.path.dirname(out)
    tmp = os.path.join(d, os.path.basename(path))
    with open(tmp, "w") as f:
        f.write(src_text)
    env = dict(os.environ, GTASA_CLANG="linux", ANDROID_NDK_HOME=NDK, PATH=BIN + os.pathsep + os.environ["PATH"])
    r = run([os.path.join(ANDROID, "tools", "cc.sh"), tmp, out, "-I" + os.path.join(ANDROID, "src"),
             "-iquote", os.path.dirname(path), "-w",
             # our text sits where Android's class may not grant it access (a PC member Android made private, a
             # function Android's class doesn't befriend); access checks change no code and no rows
             "-fno-access-control"], env=env, cwd=ANDROID)
    return r.returncode == 0, r.stderr


def symbol_at(elf, mainfile, lo, hi):
    """The function symbol whose prologue row is a main-file line in [lo, hi]; of several, the one with the most
    main-file rows there."""
    best = None
    for name in elf.funcs:
        rs = [r for r in elf.rows(name) if r[2] and r[1] == mainfile]
        # the prologue's row is the definition's own line: a function that only inlines this one starts elsewhere.
        # It's the first row at the function's address: where nothing comes before an inline's code (no push), the
        # inline's row shares that address and is the last row there (50eae0's first row is Placeable.h's)
        pro = [r for r in elf.rows(name, first=True) if r[2]][:1]
        if rs and pro and pro[0][1] == mainfile and lo <= pro[0][2] <= hi:
            inside = sum(lo <= r[2] <= hi for r in rs)
            if best is None or inside > best[0]:
                best = (inside, name)
    return best and best[1]


# ---------------------------------------------------------------------------------------------------------------
# the diff

def chain(votes):
    """The heaviest set of (a, b) pairs, from `votes` {(a, b): weight}, that is non-decreasing in both a and b."""
    pairs = sorted(votes)
    best = []
    for i, (a, b) in enumerate(pairs):
        w, prev = votes[(a, b)], None
        for j in range(i):
            pa, pb = pairs[j]
            if pa <= a and pb <= b and (pa, pb) != (a, b):
                if prev is None or best[j][0] > best[prev][0]:
                    prev = j
        best.append((w + (best[prev][0] if prev is not None else 0), prev))
    if not pairs:
        return set()
    i = max(range(len(pairs)), key=lambda k: best[k][0])
    out = set()
    while i is not None:
        out.add(pairs[i])
        i = best[i][1]
    return out


def diff(ours, orig, indent, folded=()):
    """Hunks between two [(instruction, row)] lists (ours, the original's); `indent` is {our line: (depth,
    leading characters)}; `folded` our lines that had continuation lines put on them."""
    sm = difflib.SequenceMatcher(None, [i for i, _ in ours], [i for i, _ in orig], autojunk=False)
    votes = collections.Counter()
    colpairs = collections.defaultdict(collections.Counter)
    for a, b, n in sm.get_matching_blocks():
        for k in range(n):
            ra, rb = ours[a + k][1], orig[b + k][1]
            if ra and rb and ra[0] is None and rb[0] is None and ra[1] and rb[1]:
                votes[(ra[1], rb[1])] += 1
                colpairs[(ra[1], rb[1])][rb[2] - ra[2]] += 1
    mapping = chain(votes)

    def cols(rows, line):
        c = {}
        for r in rows:
            if r and r[0] is None and r[1] == line:
                c[r[2]] = c.get(r[2], False) or r[3]
        return c

    ourlines = sorted({r[1] for _, r in ours if r and r[0] is None and r[1]})
    origlines = sorted({r[1] for _, r in orig if r and r[0] is None and r[1]})
    o2b = collections.defaultdict(list)
    b2o = collections.defaultdict(list)
    for a, b in sorted(mapping):
        o2b[a].append(b)
        b2o[b].append(a)
    hunks = []
    for b, al in sorted(b2o.items()):
        if len(al) > 1:
            hunks.append(("split", al, [b], f"orig {b} <- ours {', '.join(map(str, al))}", len(al)))
    for a, bl in sorted(o2b.items()):
        if len(bl) > 1:
            # a statement of ours written over several lines, which the original also wraps, is only layout
            kind = "wrap" if a in folded else "merge"
            hunks.append((kind, [a], bl, f"ours {a} -> orig {', '.join(map(str, bl))}", len(bl)))
    # an unpaired line of ours whose code went to an unpaired original line is a statement in another order: the
    # chain can't take both orders, so it leaves both out
    moved = set()
    for a in ourlines:
        if a in o2b:
            continue
        best = None
        for b in origlines:
            if b in b2o or b in {m[1] for m in moved} or not votes.get((a, b)):
                continue
            if best is None or votes[(a, b)] > votes[(a, best)]:
                best = b
        if best is not None:
            ca, cb = cols([r for _, r in ours], a), cols([r for _, r in orig], best)
            same = [k - min(ca) for k in sorted(ca)] == [k - min(cb) for k in sorted(cb)]
            moved.add((a, best))
            hunks.append(("moved", [a], [best], f"ours {a} is orig {best}, in another order against the lines round it:"
                          f" ours {fmt(ca)} orig {fmt(cb)}{' (same shape)' if same else ''}", 0))
    for a in ourlines:
        if a not in o2b and a not in {m[0] for m in moved}:
            c = cols([r for _, r in ours], a)
            hunks.append(("ours", [a], [], f"ours {a}: cols {fmt(c)}, no original line",
                          tuple(k - min(c) for k in sorted(c))))
    for b in origlines:
        if b not in b2o and b not in {m[1] for m in moved}:
            hunks.append(("orig", [], [b], f"orig {b}: cols {fmt(cols([r for _, r in orig], b))}, no line of ours", 0))
    # the offset between our columns and the original's is the indentation's difference (spaces against tabs), so
    # one per nesting depth: a line whose own offset isn't its depth's has text of another length before its code
    # The original indents with a tab per depth or four spaces (the files mix them, symptom 2026-11-14-0429), so a
    # line's offset is one of two; anything else means text of another length before the line's code.
    ones = [(a, b) for a, bl in sorted(o2b.items()) for b in bl if len(bl) == 1 and len(b2o[b]) == 1]
    for a, b in ones:
        ca, cb = cols([r for _, r in ours], a), cols([r for _, r in orig], b)
        if ca.keys() == {0} or cb.keys() == {0}:
            continue
        d = colpairs[(a, b)].most_common(1)[0][0]
        depth, chars, text = indent.get(a, (0, 0, ""))
        tabs, spaces = depth - chars, 4 * depth - chars
        want = d if d in (tabs, spaces) else tabs
        shifted = {c + d: s for c, s in ca.items()}
        if set(shifted) != set(cb):
            same_rank = len(ca) == len(cb)
            hunks.append(("col", [a], [b], f"ours {a} -> orig {b}: ours {fmt(ca)} orig {fmt(cb)} (offset {d:+d}"
                          f"{', same count' if same_rank else ''})", tuple(sorted(shifted))))
        elif d != want:
            # `if (` against `if(` is a character, and only spacing
            kind = "kw" if abs(d - want) == 1 and CONTROL.match(text) else "shift"
            hunks.append((kind, [a], [b], f"ours {a} -> orig {b}: ours {fmt(ca)} orig {fmt(cb)} (offset {d:+d}, "
                          f"the depth's {want:+d}: {d - want:+d} characters before the code)", d - want))
        elif any(shifted[c] != cb[c] for c in cb):
            hunks.append(("stmt", [a], [b], f"ours {a} -> orig {b}: ours {fmt(ca)} orig {fmt(cb)}",
                          tuple(sorted(shifted.items()))))
    # inlined headers: per file, the distinct lines and (line, column)s
    def hdr(rows):
        h = collections.defaultdict(set)
        for _, r in rows:
            if r and r[0] is not None and r[1]:
                h[r[0]].add((r[1], r[2]))
        return h
    ha, hb = hdr(ours), hdr(orig)
    for f in sorted(set(ha) | set(hb)):
        la, lb = {l for l, _ in ha[f]}, {l for l, _ in hb[f]}
        # Android's headers aren't at the original's line numbers either: only how many lines each inline has
        if len(la) != len(lb):
            hunks.append(("hdr", [], [f], f"{f}: ours {hfmt(ha[f])} orig {hfmt(hb[f])}", hfmt(ha[f])))
    table = []
    for a, b in sorted(mapping):
        table.append((a, b, fmt(cols([r for _, r in ours], a)), fmt(cols([r for _, r in orig], b)), votes[(a, b)]))
    return hunks, mapping, sm.ratio(), table


def fmt(c):
    return "[" + " ".join(f"{k}{'' if s else '~'}" for k, s in sorted(c.items())) + "]"


def hfmt(s):
    by = collections.defaultdict(list)
    for l, c in sorted(s):
        by[l].append(c)
    return " ".join(f"{l}:{','.join(map(str, cs))}" for l, cs in sorted(by.items())) or "-"


# ---------------------------------------------------------------------------------------------------------------

_LIB = None


def matched_rows():
    """{address in hex: {"source", "symbol"}} of every function the matching link places from src/, from LINK's map of
    it (tools/placed.py; config/matched/ until #4886): run tools/build.py first."""
    sys.path.insert(0, os.path.join(PC, "tools"))
    import placed

    return {f"{a:x}": {"address": f"{a:x}", "source": f.source, "symbol": f.name}
            for a, f in placed.by_address(os.path.join(PC, "build", "link7", "gta_sa.map")).items()}


def analyse(source, func, text=None, line=None, tmpdir=None, prelude=None):
    rows = matched_rows()
    if re.fullmatch(r"[0-9a-f]{6}", func):
        decorated = rows[func]["symbol"]
        source = source or rows[func]["source"]
    else:
        decorated = func
    qual, count = undecorate(decorated)
    sig = signature(decorated)
    res = {"function": func, "symbol": decorated, "name": qual, "source": source}

    with open(text or os.path.join(PC, source), errors="replace") as f:
        ourfile = f.read()
    defs = find_definitions(ourfile, qual, params=True)
    if line:
        defs = [d for d in defs if d[0] <= line <= d[1]]
    if True:
        if not defs:
            res["error"] = f"no definition of {qual} in {text or source}"
            return res
        lo, hi, _, nparams, _ = pick_definition(defs, decorated)
        body = "\n".join(ourfile.splitlines()[lo - 1:hi])
        first = lo
    apath, adefs = android_source(qual, source)
    if not apath:
        res["error"] = "Android has no definition"
        return res
    if len(adefs) > 1:
        same = [d for d in adefs if d[3] == nparams]
        adefs = by_signature(same or adefs, sig)
    alo, ahi = adefs[0][0], adefs[0][1]
    res["android"] = f"{os.path.relpath(apath, ANDROID)}:{alo}-{ahi}"
    with open(apath, errors="replace") as f:
        alines = f.read().split("\n")
    mainfile = os.path.basename(apath)
    tmpdir = tmpdir or tempfile.mkdtemp(prefix="line-diff.")
    # Android's own text, for its mangled name
    ok, err = compile_unit("\n".join(alines), apath, os.path.join(tmpdir, "android.o"))
    if not ok:
        res["error"] = "Android's file doesn't compile:\n" + err[-2000:]
        return res
    aelf = Elf(os.path.join(tmpdir, "android.o"))
    asym = symbol_at(aelf, mainfile, alo, ahi)
    if not asym:
        res["error"] = "no symbol for Android's definition"
        return res
    res["mangled"] = asym
    global _LIB
    if _LIB is None:
        _LIB = Elf(LIB)
    lib = _LIB
    if asym not in lib.funcs:
        res["error"] = f"{asym} isn't in libGTASA.so"
        return res
    orig, _ = joined(lib, asym, mainfile)
    res["tmp"] = tmpdir

    def depths(lines, base):
        out = {}
        for i, l in enumerate(lines):
            raw = l[:len(l) - len(l.lstrip())]
            out[base + i] = (len(raw.replace("\t", "    ")) // 4, len(raw), l.strip())
        return out

    def two_passes(fn_lines, fn_first, name, expect):
        """Compile `fn_lines` (numbered from `fn_first`) in place of Android's definition, diff it, then again with
        the lines the original has on one line joined. (hunks, mapping, ratio, table, instructions, layout notes,
        symbol) or an error string."""
        joins, notes, folded = set(), [], set()
        for npass in (1, 2):
            # the function's rows under a file name of their own, as its line numbers can be another function's
            own = f"{name}-{mainfile}"
            body_lines = [re.sub(r"^#line (\d+)$", rf'#line \1 "{own}"', l) for l in fold(fn_lines, fn_first, joins,
                                                                                           folded)]
            unit = os.path.join(tmpdir, mainfile)
            pre = []
            if prelude and name == "ours":
                with open(prelude) as f:
                    pre = ['#line 1 "prelude"'] + f.read().split("\n")
            spliced = alines[:alo - 1] + pre + body_lines + [f'#line {ahi + 1} "{unit}"'] + alines[ahi:]
            obj = os.path.join(tmpdir, f"{name}{npass}.o")
            ok, err = compile_unit("\n".join(spliced), apath, obj)
            if not ok:
                return f"{name} doesn't compile in Android's file:\n" + "\n".join(
                    l for l in err.splitlines() if "error" in l)[:3000]
            elf = Elf(obj)
            sym = symbol_at(elf, own, fn_first, fn_first + len(fn_lines) - 1)
            if not sym:
                return f"no symbol for {name}'s definition"
            ins, rows = joined(elf, sym, own)
            rows = [(r[0], mainfile if r[1] == own else r[1]) + r[2:] for r in rows]
            got = diff(ins, orig, depths(fn_lines, fn_first), folded)
            if npass == 1:
                joins = joinable(got[1], {r[2] for r in rows if r[1] == mainfile}, fn_lines, fn_first)
                if not joins:
                    break
                notes = sorted(joins)
        return got + (ins, notes, sym)

    a = two_passes(alines[alo - 1:ahi], alo, "android", asym)
    if isinstance(a, str):
        res["error"] = a
        return res
    o = two_passes(body.split("\n"), first, "ours", asym)
    if isinstance(o, str):
        res["error"] = o
        return res
    hunks, mapping, ratio, table, o_ins, onotes, osym = o
    ahunks, amapping, aratio, atable, a_ins, anotes, _ = a
    if osym != asym:
        res["note"] = f"our definition is {osym}"
    res["sizes"] = {"orig": len(orig), "android": len(a_ins), "ours": len(o_ins)}
    res["joined"] = onotes
    res["table"], res["android_table"] = table, atable
    res["ratio"], res["android_ratio"] = round(ratio, 3), round(aratio, 3)
    # a hunk Android shares: same kind on the same original lines (or the same header text)
    shared = {(h[0], tuple(h[2]), h[4]) for h in ahunks}
    res["hunks"] = []
    for h in hunks:
        key = (h[0], tuple(h[2]), h[4])
        res["hunks"].append({"kind": h[0], "ours": h[1], "orig": h[2], "text": h[3], "android_too": key in shared})
    res["android_hunks"] = [{"kind": h[0], "text": h[3]} for h in ahunks]
    res["map"] = sorted(mapping)
    return res


def show(res, verbose=False, android=False):
    print(f"== {res['function']} {res['name']} ({res['source']})")
    if "error" in res:
        print("  error: " + res["error"].replace("\n", "\n  "))
        return
    print(f"  android {res['android']}  {res['mangled']}  instructions orig {res['sizes']['orig']} android "
          f"{res['sizes']['android']} ours {res['sizes']['ours']}  similarity ours {res['ratio']} android "
          f"{res['android_ratio']}" + (f"  ({res['note']})" if "note" in res else ""))
    if verbose:
        for a, b, ca, cb, v in res["android_table" if android else "table"]:
            print(f"    {a:5} -> {b:5}  {ca:28} {cb:28} ({v})")
    if android:
        for h in res["android_hunks"]:
            print(f"  {h['kind']:5} {h['text']}")
        return
    if res.get("joined"):
        print(f"  layout: the original has these lines of ours on the line before them: "
              f"{', '.join(map(str, res['joined']))} (joined for the comparison)")
    layout = [h for h in res["hunks"] if h["kind"] in LAYOUT]
    for h in res["hunks"]:
        if h["kind"] in LAYOUT and not verbose:
            continue
        print(f"  {'=' if h['android_too'] else ' '}{h['kind']:5} {h['text']}")
    real = [h for h in res["hunks"] if h["kind"] not in LAYOUT]
    n = sum(not h["android_too"] for h in real)
    print(f"  {n} hunk(s) of ours alone, {len(real) - n} Android's text has too (=), {len(layout)} of layout only"
          + ("" if verbose else " (-v shows them)"))


LAYOUT = ("kw", "wrap")


def one(job):
    src, fn, text, line, tmp, prelude = job
    if tmp:
        os.makedirs(tmp, exist_ok=True)
    try:
        return analyse(src, fn, text, line, tmp, prelude)
    except Exception as e:  # keep going over a batch
        return {"function": fn, "name": fn, "source": src, "error": f"{type(e).__name__}: {e}"}


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("source", nargs="?")
    ap.add_argument("function", nargs="?", help="an address the matching link places from src/, or a decorated name")
    ap.add_argument("--text", help="a file with another text of the function to compile instead of SOURCE's")
    ap.add_argument("--prelude", help="declarations to put ahead of our definition, for names Android's file lacks")
    ap.add_argument("--line", type=int, help="the definition containing this line of SOURCE (overloads)")
    ap.add_argument("--android", action="store_true", help="show the diff of Android's own text instead")
    ap.add_argument("--fakematch", action="store_true", help="every matched game function with a FAKEMATCH tag")
    ap.add_argument("--json", help="write the results here")
    ap.add_argument("--keep", help="a directory to keep the compiled files in")
    ap.add_argument("-v", action="store_true", help="also the line pairing, with each pair's columns")
    ap.add_argument("-j", type=int, default=4, help="functions compared at once (default 4)")
    args = ap.parse_args()
    jobs = []
    if args.fakematch:
        jobs = fakematch_jobs(matched_rows())
    else:
        if args.source and not args.function and re.fullmatch(r"[0-9a-f]{6}", args.source):
            args.source, args.function = None, args.source   # an address alone: its source from the link's map
        if not args.function:
            ap.error("SOURCE and FUNCTION, or --fakematch")
        jobs = [(args.source, args.function)]
    import concurrent.futures
    work = [(src, fn, args.text, args.line, os.path.join(args.keep, fn) if args.keep else None, args.prelude)
            for src, fn in jobs]
    results = []
    with concurrent.futures.ProcessPoolExecutor(max_workers=max(1, min(args.j, len(work)))) as pool:
        for res in pool.map(one, work):
            show(res, args.v, args.android)
            results.append(res)
            sys.stdout.flush()
    if args.json:
        with open(args.json, "w") as f:
            json.dump(results, f, indent=1)


def fakematch_jobs(rows):
    """(source, address) for each matched game function whose body has a FAKEMATCH tag."""
    by_src = collections.defaultdict(list)
    for addr, r in rows.items():
        if r["source"].startswith("src/Game/"):
            by_src[r["source"]].append((addr, r))
    jobs = []
    for src, items in sorted(by_src.items()):
        path = os.path.join(PC, src)
        if not os.path.exists(path):
            continue
        with open(path, errors="replace") as f:
            text = f.read()
        if "FAKEMATCH" not in text:
            continue
        lines = text.split("\n")
        tagged = [i + 1 for i, l in enumerate(lines) if "FAKEMATCH" in l]
        for addr, r in items:
            qual = msvc_name(r["symbol"])
            if qual.split("::")[-1] not in text:
                continue
            for lo, hi, _, _ in find_definitions(text, qual):
                # a tag inside the body, or in the comment block right above it
                above = lo - 1
                while above > 0 and lines[above - 1].strip().startswith("//"):
                    above -= 1
                if any(above <= t <= hi for t in tagged):
                    jobs.append((src, addr))
                    break
    return jobs


if __name__ == "__main__":
    main()
