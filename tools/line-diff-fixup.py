#!/usr/bin/env python3
"""Make our text of a function compile in Android's file, so tools/line-diff.py can compare it.

    tools/line-diff-fixup.py ADDRESS [ADDRESS...] [--out DIR] [-j N] [--decl-only]
    tools/line-diff-fixup.py --failing JSON [--out DIR] [-j N]     the ones a `line-diff.py --json` run couldn't compile

line-diff.py compiles our definition in Android's copy of the unit, where PC-only names (unk_* globals, file statics,
SCREEN_SCALE_X, CReplay, PC's CPad and CCamera members) and PC's spellings (char * for GxtChar *, an int for an enum, a missing
bCheckWidget) don't compile. This loops over clang's errors, up to ITER rounds, and
  - declares an undeclared name in a prelude (line-diff's --prelude): its declaration from our own source file (file
    scope, or an extern "C"/namespace block), an enumerator of our headers as its value, an extern or #define of our
    headers, a member function of ours as a free function (lookup from a member body finds it), a stub (STUBS), clang's
    suggestion when it is the same name in another spelling or scope, Android's header for a class, or clang's other
    suggestion last;
  - renames a member Android's class lacks to clang's same-name suggestion, else to an Android member of the same type
    and staticness (a load stays a load, a call a call, so the rows stay on the line);
  - and in the text (line-diff's --text) adds a cast where a pointer or enum meets another type (casts make no code) at
    the start of the expression, placeholder arguments where Android's function takes more (b... -> false, else 0),
    drops extra ones, `->` for `.` on a pointer, and RwRGBA's `= {...}` as `PC_RGBA(...)`.
The text is a copy of our file with the function's multi-line statements folded the way line-diff.py folds them
(continuation lines left blank, so every line keeps its number), as clang's columns are the folded text's. A line this
edits has columns of its own: read its hunks with that in mind (each function's .edits file lists them). Folding first
also means line-diff can't tell a wrapped statement of ours from a `merge`, so a merge on a line that was folded is
layout. With --decl-only only the prelude is made (27 of the 69 that didn't compile on 2026-11-14 compile so; 55 with
the edits).

DIR (default: a temporary directory) gets ADDRESS.prelude, ADDRESS.cpp, ADDRESS.json (line-diff's result) and
ADDRESS.edits, so one function can be compared again by hand:
    tools/line-diff.py ADDRESS --text DIR/ADDRESS.cpp --prelude DIR/ADDRESS.prelude -v
It reads only, like line-diff.py. The general part of the prelude is tools/line-diff-prelude.h.
"""
import importlib.util, json, os, re, sys, glob, concurrent.futures

PC = os.getcwd()
spec = importlib.util.spec_from_file_location("ld", os.path.join(PC, "tools", "line-diff.py"))
ld = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ld)
HERE = os.path.dirname(os.path.abspath(__file__))
GENERIC = os.path.join(HERE, "line-diff-prelude.h")
ITER = 14
# declarations for a PC-only name, put in the prelude only when the name is undeclared (Android's own file can declare it)
STUBS = {
    "CReplay": """// PC's CReplay (src/Game/Control/replay.h), the members game code outside replay.cpp reads
class CReplay
{
public:
    static unsigned char Mode;
    static bool bReplayEnabled;
    static bool bAllowLookAroundCam;
    static bool bPlayingBackFromFile;
    static void Display();
    static void Update();
};""",
}

_CACHE = {}


def read_tree(root, pattern):
    key = (root, pattern)
    if key not in _CACHE:
        d = {}
        for h in glob.glob(os.path.join(root, "**", pattern), recursive=True):
            with open(h, errors="replace") as f:
                d[h] = f.read().split("\n")
        _CACHE[key] = d
    return _CACHE[key]


def our_headers():
    return read_tree(os.path.join(PC, "src"), "*.h")


def android_headers():
    return read_tree(os.path.join(ld.ANDROID, "src"), "*.h")


def file_scope(lines):
    """[bool] per line: whether the line starts outside any function or class body (extern "C" and namespace
    blocks count as file scope)."""
    out = []
    stack = []
    prev = ""
    for l in lines:
        out.append(all(stack))
        s = ld.strip_comment(l)
        s = re.sub(r'"(?:[^"\\]|\\.)*"', '""', s) if not s.lstrip().startswith("extern") else s
        for i, c in enumerate(s):
            if c == "{":
                head = (prev + " " + s[:i]).strip()
                stack.append(bool(re.search(r'(extern\s+"C"|namespace(\s+\w+)?)\s*$', head)))
            elif c == "}" and stack:
                stack.pop()
        if s.strip():
            prev = s.strip()
    return out


def grab(lines, i):
    """The declaration starting at lines[i]: one line, or up to the ';' at brace depth 0 (#define: continuations).
    A function definition gives its head with a ';'."""
    out = []
    depth = 0
    first = lines[i].lstrip()
    for j in range(i, min(i + 80, len(lines))):
        raw = lines[j]
        if first.startswith("#"):
            out.append(raw)
            if not raw.rstrip().endswith("\\"):
                return out
            continue
        l = ld.strip_comment(raw)
        if depth == 0 and "{" in l and "=" not in l and ")" in "".join(out) + l.split("{")[0]:
            # a function definition: its head
            out.append(l.split("{")[0].rstrip() + ";")
            return out
        out.append(l)
        depth += l.count("{") - l.count("}")
        if depth <= 0 and l.rstrip().endswith(";"):
            return out
    return None


TYPEY = r"(?:[\w:]+(?:\s*<[^>]*>)?[\s\*&]+)+"


def enumerator(name):
    """`#define NAME value` from an enum of our headers."""
    for h, hl in our_headers().items():
        for i, l in enumerate(hl):
            if re.match(r"\s+%s\s*(=|,|$)" % re.escape(name), ld.strip_comment(l)):
                # walk back to the enum's opening brace
                j = i
                while j > 0 and "{" not in hl[j]:
                    j -= 1
                if not re.search(r"\benum\b", hl[j] + (hl[j - 1] if j else "")):
                    continue
                val = -1
                base = None
                for k in range(j + 1, i + 1):
                    m = re.match(r"\s*(\w+)\s*(?:=\s*([^,]+))?,?\s*$", ld.strip_comment(hl[k]))
                    if not m:
                        continue
                    if m.group(2):
                        try:
                            val, base = int(m.group(2).strip(), 0), None
                        except ValueError:
                            val, base = 0, m.group(2).strip()
                    else:
                        val += 1
                    if m.group(1) == name:
                        v = f"({base} + {val})" if base else str(val)
                        return [f"#define {name} {v}"]
    return None


def find_decl(name, ourlines, lo, hi):
    pat = re.compile(r"\b%s\b" % re.escape(name))
    scope = file_scope(ourlines)
    decl = re.compile(r"^\s*(?:static\s+|extern\s+(?:\"C\"\s+)?|const\s+|volatile\s+)*%s\b%s\s*(?:\[[^\]]*\]\s*)*(=|;|\(|\[)"
                      % (TYPEY, re.escape(name)))
    deflike = re.compile(r"^\s*#\s*define\s+%s\b" % re.escape(name))
    for i, l in enumerate(ourlines):
        if lo - 1 <= i < hi or not scope[i] or not pat.search(l):
            continue
        s = ld.strip_comment(l)
        if deflike.match(s) or decl.match(s):
            g = grab(ourlines, i)
            if g:
                return [x.strip() for x in g]
    # a member function of ours, declared as a free function (lookup from a member body finds it)
    mf = re.compile(r"^(%s)(\w+)::%s\s*\((.*)$" % (TYPEY, re.escape(name)))
    for i, l in enumerate(ourlines):
        if lo - 1 <= i < hi or not scope[i]:
            continue
        m = mf.match(l)
        if m:
            g = grab(ourlines, i)
            if g:
                text = " ".join(x.strip() for x in g)
                text = re.sub(r"\b\w+::(?=%s\s*\()" % re.escape(name), "", text)
                return [text]
    e = enumerator(name)
    if e:
        return e
    for h, hl in our_headers().items():
        for i, l in enumerate(hl):
            s = ld.strip_comment(l).strip()
            if deflike.match(s):
                return grab(hl, i)
            if s.startswith("extern") and pat.search(s) and s.endswith(";"):
                return [s]
            if l[:1].isalpha() and re.match(r"^(?:static\s+|inline\s+)*%s\b%s\s*\(" % (TYPEY, re.escape(name)), s) and s.endswith(";"):
                return [s]
    return None


def class_body(lines, name):
    """(first, last) line indexes of `class NAME {...}` in lines, or None."""
    for i, l in enumerate(lines):
        if re.match(r"^\s*(class|struct)\s+%s\b(?!.*;\s*$)" % re.escape(name), l):
            depth, started = 0, False
            for j in range(i, len(lines)):
                s = ld.strip_comment(lines[j])
                depth += s.count("{") - s.count("}")
                if "{" in s:
                    started = True
                if started and depth <= 0:
                    return i, j
    return None


def find_class(name, tree):
    for h, hl in tree.items():
        b = class_body(hl, name)
        if b:
            return h, hl[b[0]:b[1] + 1]
    return None, None


def android_class_header(name):
    h, _ = find_class(name, android_headers())
    return h


NORM = [(r"\b(unsigned char|UInt8|uint8|Bool8|bool8|uint8_t|RwUInt8)\b", "u8"),
        (r"\b(signed char|Int8|int8|int8_t|RwInt8)\b", "s8"),
        (r"\b(unsigned short|UInt16|uint16|uint16_t|RwUInt16)\b", "u16"),
        (r"\b(short|Int16|int16|int16_t|RwInt16)\b", "s16"),
        (r"\b(unsigned int|unsigned long|UInt32|uint32|uint32_t|RwUInt32|unsigned)\b", "u32"),
        (r"\b(int|long|Int32|int32|int32_t|RwInt32)\b", "s32"),
        (r"\b(Float|float|RwReal)\b", "f32"),
        (r"\b(Bool|RwBool)\b", "s32"),
        (r"\b(Char)\b", "char")]


def norm(t):
    t = re.sub(r"\b(static|virtual|inline|const|mutable|volatile)\b", "", t)
    for p, r in NORM:
        t = re.sub(p, r, t)
    return re.sub(r"\s+", "", t)


MEMBER = re.compile(r"^\s*(static\s+)?((?:[\w:]+(?:<[^>]*>)?[\s\*&]+)+?)(\w+)\s*((?:\[[^\]]*\])*)\s*;")
METHOD = re.compile(r"^\s*((?:static|virtual|inline)\s+)*((?:[\w:]+(?:<[^>]*>)?[\s\*&]+)+?)(\w+)\s*\(([^)]*)\)")


KEYWORDS = {"return", "delete", "goto", "case", "else", "friend", "typedef", "using", "throw", "new"}


def members(body):
    fields, methods = {}, {}
    depth = 0
    for l in body:
        s = ld.strip_comment(l)
        d0 = depth
        depth += s.count("{") - s.count("}")
        if d0 < 1:
            continue
        m = METHOD.match(s)
        if d0 > 1:
            m2 = MEMBER.match(s)
            if m2 and "(" not in s and m2.group(2).split()[0] not in KEYWORDS:
                fields.setdefault(m2.group(3), (norm(m2.group(2)) + ("[]" if m2.group(4) else ""), bool(m2.group(1))))
            continue
        if m and m.group(3) not in ("if", "while", "for", "return", "switch"):
            params = m.group(4).strip()
            n = 0 if params in ("", "void") else params.count(",") + 1
            methods.setdefault(m.group(3), (norm(m.group(2)), n, bool(m.group(1) and "static" in m.group(1))))
            continue
        m = MEMBER.match(s)
        if m and "(" not in s and m.group(2).split()[0] not in KEYWORDS:
            fields.setdefault(m.group(3), (norm(m.group(2)) + ("[]" if m.group(4) else ""), bool(m.group(1))))
    return fields, methods


def map_member(name, cls):
    """An Android member of `cls` shaped like our `name`, or None."""
    _, ours = find_class(cls, our_headers())
    _, theirs = find_class(cls, android_headers())
    if not ours or not theirs:
        return None
    of, om = members(ours)
    af, am = members(theirs)
    if name in of:
        t, st = of[name]
        for n, (t2, st2) in af.items():
            if t2 == t and st2 == st:
                return n
        for n, (t2, st2) in af.items():
            if st2 == st and {t2, t} <= {"u8", "bool", "s8", "char"}:
                return n
        for n, (t2, st2) in af.items():
            if st2 == st and "[" not in t2 and "*" not in t2 and t2 in ("u8", "bool", "s8", "s16", "u16", "s32", "u32", "f32"):
                return n
    if name in om:
        t, cnt, st = om[name]
        for n, (t2, c2, st2) in am.items():
            if t2 == t and c2 == cnt and st2 == st:
                return n
        for n, (t2, c2, st2) in am.items():
            if c2 == cnt and st2 == st:
                return n
    return None


def fold_map(lines, lo, hi):
    """Fold lines lo..hi (1-based) as line-diff does; {line: text} for that range, continuation lines blank."""
    clean = [ld.strip_comment(l) for l in lines]
    out = {}
    cur = curno = None
    depth = 0
    for no in range(lo, hi + 1):
        l = clean[no - 1]
        s = l.strip()
        if s.startswith("#") or (cur is None and not s):
            if cur is not None:
                out[curno] = cur
                cur = None
            out[no] = l
            continue
        if cur is not None and s:
            prev = cur.rstrip()
            last = prev[-1:] if prev else ""
            cont = depth > 0 or (last not in (";", "{", "}") and (
                re.search(r"(&&|\|\||[-+*/%=,?|&^<>(\[])$", prev) or
                (ld.BINARY_START.match(s) and not ld.CONTROL.match(cur) and last != ":")))
            if cont:
                cur = prev + " " + s
                out[no] = ""
                depth += l.count("(") + l.count("[") - l.count(")") - l.count("]")
                continue
            out[curno] = cur
            cur = None
        if not s:
            out[no] = l
            continue
        cur, curno = l, no
        depth = l.count("(") + l.count("[") - l.count(")") - l.count("]")
    if cur is not None:
        out[curno] = cur
    return out


ERR = re.compile(r"^([^:]+):(\d+):(\d+): error: (.*)$")


def match_paren_close(s, i):
    depth = 0
    for j in range(i, len(s)):
        c = s[j]
        if c in "([":
            depth += 1
        elif c in ")]":
            if depth == 0:
                return j
            depth -= 1
    return None


def expr_start(s, i):
    """The start of the postfix expression whose last part is at i (an identifier or a call)."""
    j = i
    # to the end of the identifier at i, then back over the whole postfix chain
    while True:
        while j > 0 and (s[j - 1].isalnum() or s[j - 1] == "_"):
            j -= 1
        if j >= 2 and s[j - 2:j] in ("->", "::"):
            j -= 2
        elif j >= 1 and s[j - 1] == "." :
            j -= 1
        elif j >= 1 and s[j - 1] in ")]":
            close, open_ = s[j - 1], "(" if s[j - 1] == ")" else "["
            depth = 0
            k = j - 1
            while k >= 0:
                if s[k] == close:
                    depth += 1
                elif s[k] == open_:
                    depth -= 1
                    if depth == 0:
                        break
                k -= 1
            j = k
            continue
        else:
            return j
        # after '.', '->' or '::' an identifier, ']' or ')' must come before
        if j > 0 and (s[j - 1].isalnum() or s[j - 1] in "_)]"):
            continue
        return j


def charlike(t):
    return bool(re.search(r"\b(char|Char|GxtChar|unsigned short)\b", t))


def same_name(a, b):
    b = b.split("::")[-1]
    return a.replace("_", "").lower() == b.replace("_", "").lower()


def run(job):
    outdir, addr, decl_only = job
    rows = ld.matched_rows()
    src = rows[addr]["source"]
    with open(os.path.join(PC, src), errors="replace") as f:
        ourlines = f.read().split("\n")
    qual, _ = ld.undecorate(rows[addr]["symbol"])
    defs = ld.find_definitions("\n".join(ourlines), qual, params=True)
    if not defs:
        return addr, {"error": "no definition"}, []
    lo, hi = ld.pick_definition(defs, rows[addr]["symbol"])[:2]
    text = list(ourlines)
    for no, l in fold_map(ourlines, lo, hi).items():
        text[no - 1] = l
    with open(GENERIC) as f:
        prelude = f.read().split("\n")
    added = set()
    moves = 0
    edited = set()
    log = []
    res = None
    for it in range(ITER):
        tp = os.path.join(outdir, addr + ".cpp")
        pp = os.path.join(outdir, addr + ".prelude")
        with open(tp, "w") as f:
            f.write("\n".join(text))
        with open(pp, "w") as f:
            f.write("\n".join(prelude) + "\n")
        td = os.path.join(outdir, addr + ".tmp")
        os.makedirs(td, exist_ok=True)
        try:
            res = ld.analyse(src, addr, text=tp, prelude=pp, tmpdir=td)
        except Exception as ex:
            res = {"name": qual, "error": f"{type(ex).__name__}: {ex}"}
            break
        e = res.get("error", "")
        if not e.startswith("ours doesn't compile"):
            break
        progress = False
        edits = []
        for line in e.splitlines():
            m = ERR.match(line)
            if not m:
                continue
            fname, no, col, msg = m.group(1), int(m.group(2)), int(m.group(3)), m.group(4)
            if fname == "prelude":
                mm = re.match(r"(?:use of undeclared identifier|unknown type name) '(\w+)'", msg)
                if mm and mm.group(1) in added and moves < 60 and 0 < no <= len(prelude):
                    moves += 1
                    prelude.append(prelude.pop(no - 1))
                    progress = True
                    break
                if mm and mm.group(1) not in added:
                    added.add(mm.group(1))
                    d = find_decl(mm.group(1), ourlines, lo, hi)
                    if d:
                        prelude[no - 1:no - 1] = d
                        log.append(f"{mm.group(1)}: ours, for the prelude: {d[0][:100]}")
                        progress = True
                        break
                if 0 < no <= len(prelude) and prelude[no - 1].strip() and not prelude[no - 1].startswith("//"):
                    log.append(f"prelude line dropped: {prelude[no - 1][:100]} :: {msg[:80]}")
                    prelude[no - 1] = "// " + prelude[no - 1]
                    progress = True
                continue
            if not fname.startswith("ours-"):
                continue
            mm = re.match(r"(?:use of undeclared identifier|unknown type name) '(\w+)'(?:; did you mean '([\w:]+)'\?)?", msg)
            if mm:
                name, sugg = mm.group(1), mm.group(2)
                if name in added:
                    continue
                added.add(name)
                d = find_decl(name, ourlines, lo, hi)
                if name in STUBS:
                    prelude += STUBS[name].split("\n")
                    log.append(f"{name}: stub")
                elif d:
                    prelude += d
                    log.append(f"{name}: ours: {d[0][:100]}")
                elif sugg and same_name(name, sugg):
                    prelude.append(f"#define {name} {sugg}")
                    log.append(f"{name}: clang's suggestion {sugg}")
                elif android_class_header(name):
                    h = android_class_header(name)
                    prelude.append(f'#include "{h}"')
                    log.append(f"{name}: Android's {os.path.relpath(h, ld.ANDROID)}")
                elif "::" in qual and map_member(name, qual.split("::")[-2]):
                    to = map_member(name, qual.split("::")[-2])
                    edits.append((no, col, "rename", (name, to)))
                    log.append(f"this->{name} -> {to}")
                    added.discard(name)
                    continue
                elif sugg:
                    prelude.append(f"#define {name} {sugg}")
                    log.append(f"{name}: clang's other suggestion {sugg}")
                else:
                    log.append(f"{name}: not found")
                    continue
                progress = True
                continue
            mm = re.match(r"no member named '(\w+)' in '([^']+)'(?:; did you mean (?:simply )?'([\w:]+)'\?)?", msg)
            if mm:
                name, cls, sugg = mm.groups()
                cls = re.sub(r"<.*", "", cls).split("::")[-1]
                to = sugg.split("::")[-1] if sugg and same_name(name, sugg) else map_member(name, cls)
                if to:
                    edits.append((no, col, "rename", (name, to)))
                    log.append(f"{cls}::{name} -> {to}")
                else:
                    log.append(f"{cls}::{name}: no match")
                continue
            mm = re.match(r"(?:assigning to|cannot initialize a (?:variable|parameter) of type) '([^']*)'(?: \(aka '[^']*'\))? "
                          r"(?:from|with an? (?:l|r)value of type) (?:incompatible type )?'([^']*)'", msg)
            if mm and ("*" in mm.group(1) or re.match(r"(e[A-Z]\w*|\w*int\w*|\w*Int\w*|float|bool|char)$", mm.group(1))):
                t = mm.group(1).replace("const ", "")
                edits.append((no, col, "castvar" if "variable" in msg else "cast", f"({t})"))
                continue
            mm = re.match(r"reference to type '(?:const )?([\w:]+)' could not bind to an [lr]value of type '[^']*\*'", msg)
            if mm:
                edits.append((no, col, "cast", f"*({mm.group(1)} *)"))
                continue
            if msg.startswith("no matching constructor for initialization of"):
                edits.append((no, col, "brace", None))
                continue
            if msg.startswith("member reference type") and "did you mean to use '->'" in msg:
                edits.append((no, col, "arrow", None))
                continue
            mm = re.match(r"too few arguments to function call, (?:expected (?:at least )?(\d+), have (\d+)|single argument '(\w+)' was not specified)", msg)
            if mm:
                if mm.group(3):
                    args = ["false" if re.match(r"b[A-Z]", mm.group(3)) else "0"]
                else:
                    args = ["0"] * (int(mm.group(1)) - int(mm.group(2)))
                edits.append((no, col, "args", args))
                continue
            if msg.startswith("too many arguments to function call"):
                edits.append((no, col, "drop", None))
                continue
        if decl_only:
            edits = []
        for no, col, kind, arg in sorted(edits, key=lambda x: (x[0], -x[1])):
            s = text[no - 1]
            i = col - 1
            if kind == "castvar":
                eq = s.find("=", i)
                if eq < 0:
                    continue
                j = eq + 1
                while j < len(s) and s[j] == " ":
                    j += 1
                text[no - 1] = s[:j] + arg + s[j:]
            elif kind == "brace":
                m = re.compile(r"\s*=\s*\{([^{}]*)\}").match(s, s.find(" ", i) if s.find(" ", i) >= 0 else i)
                if not m:
                    m = re.compile(r"\w+\s*=\s*\{([^{}]*)\}").search(s, i)
                if not m:
                    continue
                k = s.find("=", m.start())
                text[no - 1] = s[:k].rstrip() + " = PC_RGBA(" + m.group(1).strip() + ")" + s[m.end():]
            elif kind == "arrow":
                if s[i:i + 1] != ".":
                    continue
                text[no - 1] = s[:i] + "->" + s[i + 1:]
            elif kind == "cast":
                j = expr_start(s, i) if i < len(s) and (s[i].isalnum() or s[i] == "_") else i
                text[no - 1] = s[:j] + arg + s[j:]
            elif kind == "rename":
                old, new = arg
                if s[i:i + len(old)] != old:
                    continue
                text[no - 1] = s[:i] + new + s[i + len(old):]
            elif kind == "args":
                if i >= len(s) or s[i] != ")":
                    continue
                before = s[:i].rstrip()
                ins = ", ".join(arg) if before.endswith("(") else ", " + ", ".join(arg)
                text[no - 1] = s[:i] + ins + s[i:]
            elif kind == "drop":
                close = match_paren_close(s, i)
                comma = s.rfind(",", 0, i)
                if close is None or comma < 0:
                    continue
                text[no - 1] = s[:comma] + s[close:]
            edited.add(no)
            log.append(f"edit {kind} at {no}:{col} {arg}")
            progress = True
        if not progress:
            break
    with open(os.path.join(outdir, addr + ".json"), "w") as f:
        json.dump(res, f, indent=1)
    with open(os.path.join(outdir, addr + ".edits"), "w") as f:
        f.write("\n".join(log) + "\n" + "edited lines: " + " ".join(map(str, sorted(edited))) + "\n")
    return addr, res, sorted(edited)


def main():
    import argparse
    import tempfile
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("address", nargs="*", help="functions, by their address (the matching link places them from src/)")
    ap.add_argument("--failing", help="a line-diff.py --json output: the functions whose text didn't compile")
    ap.add_argument("--out", help="the directory for the texts, preludes and results (default: a temporary one)")
    ap.add_argument("-j", type=int, default=4, help="functions at once (default 4)")
    ap.add_argument("--decl-only", action="store_true", help="only declare names, without editing the text")
    args = ap.parse_args()
    addrs = list(args.address)
    if args.failing:
        with open(args.failing) as f:
            addrs += [r["function"] for r in json.load(f)
                      if "error" in r and r["error"].startswith("ours doesn't compile")]
    if not addrs:
        ap.error("an address, or --failing")
    outdir = args.out or tempfile.mkdtemp(prefix="line-diff-fixup.")
    os.makedirs(outdir, exist_ok=True)
    ok = 0
    with concurrent.futures.ProcessPoolExecutor(max_workers=max(1, min(args.j, len(addrs)))) as pool:
        for addr, res, edited in pool.map(run, [(outdir, a, args.decl_only) for a in addrs]):
            if "error" in res:
                print(f"FAIL {addr} {res.get('name', '')}: {res['error'].splitlines()[0][:80]}")
                for l in res["error"].splitlines()[1:7]:
                    print("      " + l[-200:])
            else:
                ok += 1
                ld.show(res)
                if edited:
                    print(f"  (text edited on {', '.join(map(str, edited))})")
            sys.stdout.flush()
    print(f"{ok} of {len(addrs)} compiled; texts and preludes in {outdir}")


if __name__ == "__main__":
    main()
