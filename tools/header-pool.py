#!/usr/bin/env python3
"""The backed pool for count payments: per header the count-fragile units read, the declarations Android's header or
libGTASA's DWARF has and ours lacks, and the ones ours has and neither has (docs/decompiling.md#count-fragile-functions).

usage: header-pool.py                         every header a count-fragile unit reads (the precompiled header's too)
       header-pool.py Core/Pad.h Core/Stats.h  only these headers (a path's end, case-insensitive)
       header-pool.py --mobile                 also list what the mobile filter left out, marked `mobile`
       header-pool.py --tsv                    one row per declaration instead of the report

A count payment is a real declaration (the original's) added, or one of ours removed, so it moves the fragile
functions' keys without a pad (#3296, docs/symptoms/2026-11-19-2311-*). The two sides:
- `add`: in Android's src/ header (A), in libGTASA's DWARF header (D, ../gtasa-android/build/dwarf-headers, made by its
  tools/dwarf2h.py), or both (AD), and not in ours. A D-only member function no libGTASA unit defines costs no code
  (Android's tools/defsites.py --all says which). Mobile-only names (touch, widgets, accelerometer, mobile settings,
  the PostEffects mobile filters, network messages) are filtered out: the PC original didn't have them.
- `drop`: in ours and in neither of the others. Check each is really ours alone before removing it: a PC-only
  declaration (mouse, PC settings) is the original's too, and a placeholder name (field_*, nullsub_*, unk*) may be a
  member Android names otherwise, so those are marked `placeholder`.

Each row has its cost in symbols (docs/symptoms/2026-11-19-1947-*): a function with no body 1 plus 1 per parameter, a
data member or extern 1, a static data member 2, an enumerator 1, a typedef 1, a class 7, an in-class body 3 more. The
cost reaches only the units that read the header, and only their keys after the header's place
(docs/symptoms/2026-11-19-1828-*): `units` lists the fragile units that read it, `all` when the precompiled header does
(it reaches every cl 13 unit). Measure every payment with count-windows.py and a full build: a declaration's place
decides which keys it moves.

The declarations are read from the three texts by one scanner (no compiler), so overloads count by name and arity and a
declaration under `#if` counts whichever branch it's in. It's a list to choose from, not a proof.
"""
import argparse
import collections
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
windows = importlib.import_module("count-windows")

# names the PC original didn't have (docs/symptoms/2026-11-19-1947-*: cnt found most of the gap is these)
MOBILE = re.compile(
    r"Touch|Mobile|^widget_|Widget|Accel(?!erat)|m_fAccel[XYZ]|Gyro|Rhythm|HID|Swipe|Tap(?:To|Meter)|^bSetTouch|"
    r"ForServer|ForClient|ServerMachine|Network|Message_|GunShotMessage|DMA|Dma|SeamRemover|Smokey|smokey|[Hh]ilight|"
    r"MobileRender|RainDropFilter|OutofFocus|HeatHaze|FlashBang|HighlightGlow|MotionBlur|DepthOfField|SpeedFXUserFlag|"
    r"SetUpVideoModeForEngine|SavePhotoInGallery|TakePhoto|Gallery|RenderQueue|RQ[A-Z]|OS_|Android|ANDROID|Xbox|xbox|XBOX|"
    r"^CreateTask$|^Gett?Pool(?:Ped|Obj|Vehicle)(?:Ref)?$|Analytics|Social|Cloud|Achievement|Arch64|Serialize|CheatMenu|DebugCam|Debug(?:Free|Player)|bUsingDebug|"
    r"^m_fLast(?:Car|Mission)?(?:Cheat|MissionSkip)Scroll$|ShowMappings|CheckPointSave|SteeringMode|bLaneCorrection|"
    r"LaneCorrection|CinemaCamera|UpdatePadsTillStable|currentPadId|bRegainControl|bSavedForTrain|ToggleShowTarget|"
    r"ShowTapToTarget|ShowTargeting|ScreenRecord|Joypad|Gamepad|Controller(?:Type|Connected)|Haptic|Vibrat|OSW_")
MOBILE_TYPES = {"CTouchInterface", "MobileSettings", "RenderQueue", "HID", "RQVector", "CHID", "CWidget",
                "CHIDJoystick", "CHIDKeyboard", "CHIDMouse", "CHIDManager", "CWidgetButton"}
PLACEHOLDER = re.compile(r"^(field_|_pad|pad|nullsub_|unk|sub_|byte_|dword_|word_|flt_|m_byte|m_dword|m_unk|gap)",
                         re.I)

KEYWORDS = {"public", "private", "protected", "virtual", "static", "inline", "__inline", "__forceinline", "extern",
            "const", "volatile", "unsigned", "signed", "struct", "class", "union", "enum", "typedef", "friend",
            "explicit", "mutable", "register", "operator", "template", "typename", "__cdecl", "__stdcall",
            "__fastcall", "__thiscall", "__declspec", "char", "short", "int", "long", "float", "double", "void",
            "bool", "return", "if", "else", "for", "while", "do", "switch", "case", "default", "break", "continue",
            "sizeof", "new", "delete", "this", "true", "false", "using", "namespace", "goto", "ALIGNED", "__attribute__"}
TOKEN = re.compile(r"[A-Za-z_]\w*|::|->|\d[\w.]*|\"(?:\\.|[^\"\\])*\"|'(?:\\.|[^'\\])*'|\S")


def android_root():
    """../gtasa-android next to this checkout (or next to the main checkout, from a worktree)."""
    if os.environ.get("GTASA_ANDROID"):
        return os.environ["GTASA_ANDROID"]
    roots = [ROOT]
    common = subprocess.run(["git", "-C", ROOT, "rev-parse", "--git-common-dir"], capture_output=True,
                            text=True).stdout.strip()
    if common:
        roots.append(os.path.dirname(os.path.abspath(os.path.join(ROOT, common))))
    for r in roots:
        p = os.path.normpath(os.path.join(r, "..", "gtasa-android"))
        if os.path.isdir(p):
            return p
    sys.exit("no ../gtasa-android: set GTASA_ANDROID")


def tokens(text):
    text = re.sub(r"/\*.*?\*/", " ", text, flags=re.S)
    text = re.sub(r"//[^\n]*", "", text)
    text = re.sub(r"\\\n", " ", text)
    text = "\n".join("" if line.lstrip().startswith("#") else line for line in text.split("\n"))
    return TOKEN.findall(text)


def skip_balanced(toks, i, open_, close):
    """The index after the bracket that closes toks[i]."""
    depth = 0
    while i < len(toks):
        if toks[i] == open_:
            depth += 1
        elif toks[i] == close:
            depth -= 1
            if not depth:
                return i + 1
        i += 1
    return i


def params(toks):
    """How many parameters a parenthesised list holds (toks without the outer brackets)."""
    if not toks or toks == ["void"]:
        return 0
    depth, n = 0, 1
    for t in toks:
        if t in "(<[{":
            depth += 1
        elif t in ")>]}":
            depth -= 1
        elif t == "," and depth == 0:
            n += 1
    return n


def split_top(toks, sep=","):
    out, cur, depth = [], [], 0
    for t in toks:
        if t in "([{":
            depth += 1
        elif t in ")]}":
            depth -= 1
        if t == sep and depth == 0:
            out.append(cur)
            cur = []
        else:
            cur.append(t)
    out.append(cur)
    return out


def ident_before(toks, end):
    """The declared name ending just before toks[end] (operator, destructor and qualified names whole)."""
    j = end - 1
    while j >= 0 and toks[j] in ("const", "volatile"):
        j -= 1
    if j < 0:
        return None, j
    if j >= 1 and toks[j - 1] == "operator":
        return "operator" + toks[j], j - 1
    if j >= 2 and toks[j - 2] == "operator":
        return "operator" + toks[j - 1] + toks[j], j - 2
    if not re.match(r"[A-Za-z_]", toks[j]):
        return None, j
    name = toks[j]
    if j >= 1 and toks[j - 1] == "~":
        name, j = "~" + name, j - 1
    return name, j


def declaration(stmt, scope, out, body):
    """Record what one statement (tokens up to its `;` or body) declares in scope."""
    while stmt and stmt[0] in ("public", "private", "protected") and len(stmt) > 1 and stmt[1] == ":":
        stmt = stmt[2:]
    if not stmt or stmt[0] in ("friend", "using", "namespace", "return", "template") or stmt[0] == "}":
        return
    if len(stmt) == 2 and stmt[0] in ("class", "struct", "union"):
        return  # a forward declaration: 1 if the class is new, 0 if it's declared already
    static = "static" in stmt[:3]
    typedef = stmt[0] == "typedef"
    # a function (or a function-pointer variable or typedef)
    depth, first = 0, None
    for k, t in enumerate(stmt):
        if t == "(" and depth == 0 and first is None:
            first = k
        if t in "([":
            depth += 1
        elif t in ")]":
            depth -= 1
        elif t == "=" and depth == 0 and first is None:
            break
    if first is not None and not (first >= 1 and stmt[first - 1] in ("__declspec", "__attribute__", "ALIGNED")):
        if first + 1 < len(stmt) and stmt[first + 1] in ("*", "&") or \
                first + 2 < len(stmt) and stmt[first + 2] == "::":
            # (*name)(...) or (Class::*name)(...)
            close = skip_balanced(stmt, first, "(", ")")
            name, _ = ident_before(stmt, close - 1)
            if name:
                out.append((scope, name, "t" if typedef else ("s" if static else "m"), 2 if static else 1))
            return
        name, j = ident_before(stmt, first)
        if not name or name in KEYWORDS:
            return
        if j >= 2 and stmt[j - 1] == "::":
            return  # a qualified definition of something declared in its class
        if name == scope.split("::")[-1] and not body and False:
            pass
        close = skip_balanced(stmt, first, "(", ")")
        n = params(stmt[first + 1:close - 1])
        if typedef:
            out.append((scope, name, "t", 1))
            return
        # an all-caps call with no return type is a macro use, not a declaration
        if j == 0 and re.fullmatch(r"[A-Z0-9_]+", name):
            return
        out.append((scope, name, "f", 1 + n + (3 if body and scope else 0), n))
        return
    for part in split_top(stmt):
        cut = len(part)
        for k, t in enumerate(part):
            if t in ("=", "[", ":") and not (t == ":" and k + 1 < len(part) and part[k + 1] == ":"):
                cut = k
                break
        name, j = ident_before(part, cut)
        if not name or name in KEYWORDS or name.startswith("operator"):
            continue
        if j >= 1 and part[j - 1] == "::":
            continue
        if j == 0 and part is split_top(stmt)[0] and len(split_top(stmt)) == 1 and not typedef:
            continue  # a lone word: a macro, a label
        kind = "t" if typedef else ("s" if static else "m")
        out.append((scope, name, kind, 2 if static else 1))


def scan(toks, i, end, scope, out):
    """Declarations of toks[i:end] in scope, appended to out."""
    stmt = []
    while i < end:
        t = toks[i]
        if t == ";":
            declaration(stmt, scope, out, False)
            stmt = []
            i += 1
        elif t == "{":
            close = skip_balanced(toks, i, "{", "}")
            head = [x for x in stmt if x not in ("public", "private", "protected")]
            kinds = [x for x in stmt if x in ("class", "struct", "union", "enum", "namespace")]
            paren = "(" in stmt
            if stmt and stmt[0] == "extern" and len(stmt) == 2 and stmt[1].startswith('"'):
                scan(toks, i + 1, close - 1, scope, out)
                i, stmt = close, []
                continue
            if kinds and not paren and "=" not in stmt:
                kind = kinds[0]
                name = None
                after = close
                k = stmt.index(kind) + 1
                while k < len(stmt) and stmt[k] in ("__declspec", "ALIGNED") or k < len(stmt) and stmt[k] == "(":
                    k = skip_balanced(stmt, k + 1, "(", ")") if stmt[k] != "(" else skip_balanced(stmt, k, "(", ")")
                if k < len(stmt) and re.match(r"[A-Za-z_]", stmt[k]):
                    name = stmt[k]
                # typedef struct {...} Name; / enum {...} var;
                tail_end = after
                while tail_end < end and toks[tail_end] != ";":
                    tail_end += 1
                tail = [x for x in toks[after:tail_end] if re.match(r"[A-Za-z_]", x)]
                if stmt[0] == "typedef" and tail:
                    name = name or tail[-1]
                if kind == "namespace":
                    scan(toks, i + 1, close - 1, (scope + "::" if scope else "") + (name or ""), out)
                    i, stmt = close, []
                    continue
                # an anonymous struct or union's members are its enclosing scope's
                inner = (scope + "::" if scope else "") + name if name else scope
                if kind == "enum":
                    # enumerators are their enclosing scope's names, so they're keyed without the enum's name, and an
                    # anonymous enum's 1 isn't keyed at all (its counterpart can be named)
                    if name:
                        out.append((scope, name, "c", 1))
                    for item in split_top(toks[i + 1:close - 1]):
                        if item and re.match(r"[A-Za-z_]", item[0]):
                            out.append((scope, item[0], "e", 1))
                else:
                    out.append((scope, name or "<anon>", "c", 7))
                    scan(toks, i + 1, close - 1, inner, out)
                if stmt[0] == "typedef" and tail and tail[-1] != name:
                    out.append((scope, tail[-1], "t", 1))
                elif stmt[0] != "typedef" and tail:
                    for var in tail:
                        out.append((scope, var, "m", 1))
                i = tail_end + 1
                stmt = []
                continue
            # a body (function, initialiser): the statement declares what's before it
            if paren and "=" not in stmt[:stmt.index("(")]:
                declaration(stmt, scope, out, True)
            elif "=" in stmt:
                declaration(stmt[:stmt.index("=")], scope, out, False)
            i, stmt = close, []
            if i < end and toks[i] == ";":
                i += 1
        elif t == "}":
            i += 1
            stmt = []
        else:
            if t == ":" and stmt and stmt[-1] in ("public", "private", "protected"):
                stmt = []
            else:
                stmt.append(t)
            i += 1
    if stmt:
        declaration(stmt, scope, out, False)


def decls(path):
    """Counter of (scope, name, kind, params) -> how many, and {key: cost}."""
    toks = tokens(open(path, errors="replace").read())
    out = []
    scan(toks, 0, len(toks), "", out)
    count, cost = collections.Counter(), {}
    for row in out:
        scope, name, kind, c = row[:4]
        key = (scope, name, "f" if kind == "f" else kind, row[4] if len(row) > 4 else None)
        count[key] += 1
        cost[key] = c
    return count, cost


def index(folder):
    """{lowercased basename: [paths]} of the headers under folder."""
    found = collections.defaultdict(list)
    for base, _, names in os.walk(folder):
        for name in names:
            if name.lower().endswith((".h", ".hpp")) and not name.endswith(".cpp.h"):
                found[name.lower()].append(os.path.join(base, name))
    return found


def pick(candidates, ours):
    """The candidate whose folder names best match ours (Core/Pad.h against Code/Core/Pad.h)."""
    if not candidates:
        return None
    parts = [p.lower() for p in ours.replace("\\", "/").split("/")[:-1]]
    return max(candidates, key=lambda c: (sum(p in c.lower().replace("\\", "/").split("/") for p in parts), -len(c)))


def pc_symbols():
    """{(scope, name)} the PC exe defines: every symbol of the matching link's map (build/link7/gta_sa.map, when a build
    has made it) and of tools/report/functions.csv and tools/libraries/ (CPad__GetHorn and ?GetHorn@CPad@@... forms),
    so a declaration ours alone has but PC's code or data names isn't removable. (config/'s rows, config/matched/ and
    config/data/ among them, until #4886.)"""
    found = set()
    mangled = re.compile(r"\?(\?[0-9]?)?(\w+)@(\w+)@@")
    plain = re.compile(r"\b(C\w+?)__(\w+)\b")
    texts = []
    for folder in (os.path.join(ROOT, "tools", "report"), os.path.join(ROOT, "tools", "libraries")):
        for base, _, names in os.walk(folder):
            texts += [open(os.path.join(base, name), errors="replace").read() for name in names if name.endswith(".csv")]
    link_map = os.path.join(ROOT, "build", "link7", "gta_sa.map")
    if os.path.exists(link_map):
        # one row a symbol, its name between commas, as the csvs have them
        texts.append("\n".join(f",{line.split()[1]}," for line in open(link_map, errors="replace")
                               if line.startswith(" 000") and len(line.split()) > 2))
    for text in texts:
        for m in mangled.finditer(text):
            special, ident, scope = m.groups()
            if special == "?0":
                ident = scope
            elif special == "?1":
                ident = "~" + scope
            found.add((scope, ident))
        for m in re.finditer(r"\?(\w+)@@[0-9A-Z]", text):
            found.add(("", m[1]))
        for m in re.finditer(r"(?:^|,)_?([A-Za-z]\w+)(?=,)", text, re.M):
            found.add(("", m[1]))
        for m in plain.finditer(text):
            found.add((m[1], m[2]))
    return found


def defined(android):
    """{(scope, name): True if some libGTASA unit defines a function of that name, False if only declared}, from
    Android's tools/defsites.py --all (run in build/header-pool, where it keeps its cache)."""
    folder = os.path.join(ROOT, "build", "header-pool")
    os.makedirs(folder, exist_ok=True)
    out = os.path.join(folder, "defsites.txt")
    lib = os.path.join(android, "lib", "armeabi-v7a", "libGTASA.so")
    if not os.path.exists(out) or os.path.getmtime(out) < os.path.getmtime(lib):
        text = subprocess.run([sys.executable, os.path.join(android, "tools", "defsites.py"), lib, "Code/", "--all"],
                              cwd=folder, capture_output=True, text=True).stdout
        with open(out, "w") as f:
            f.write(text)
    rows = [line.split("\t") for line in open(out) if line.count("\t") >= 2]
    names = subprocess.run(["llvm-cxxfilt"], input="\n".join(r[2] for r in rows), capture_output=True,
                           text=True).stdout.splitlines() if rows else []
    found = {}
    for row, name in zip(rows, names):
        name = re.sub(r"\(.*$", "", name).replace("::~", "::~")
        scope, _, ident = name.rpartition("::")
        key = (scope.split("::")[-1] if scope else "", ident)
        found[key] = found.get(key, False) or row[1] != "undefined"
    return found


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("headers", nargs="*")
    parser.add_argument("--mobile", action="store_true")
    parser.add_argument("--tsv", action="store_true")
    parser.add_argument("--all", action="store_true", help="also list ours-only declarations PC's code or data defines")
    options = parser.parse_args()
    android = android_root()
    a_index = index(os.path.join(android, "src"))
    dwarf = os.path.join(android, "build", "dwarf-headers")
    if not os.path.isdir(dwarf):
        sys.exit(f"no {dwarf}: run ../gtasa-android's tools/dwarf2h.py lib/armeabi-v7a/libGTASA.so first")
    d_index = index(dwarf)
    src = os.path.join(ROOT, "src")
    pch = {p for p in windows.includes(os.path.join("src", "Game", "precompiled.h"))}
    readers = collections.defaultdict(set)
    for unit in windows.fragile_rows():
        for path in windows.includes(unit):
            readers[path].add(os.path.basename(unit))
    wanted = [os.path.normpath(h).lower() for h in options.headers]
    headers = sorted(p for p in readers if p.endswith((".h", ".hpp")) and "/renderware/" not in p
                     and (not wanted or any(p.endswith(w) for w in wanted)))
    pc = pc_symbols()
    # every name libGTASA's DWARF has is one of its strings: dwarf2h's headers leave some out (an anonymous enum's
    # enumerators, a class's implicit members), so a name found there isn't ours alone
    with open(os.path.join(android, "lib", "armeabi-v7a", "libGTASA.so"), "rb") as f:
        strings = f.read()
    try:
        sites = defined(android)
    except OSError:
        sites = {}  # no llvm-cxxfilt: the column stays empty
    names = {path.lower(): path for path in (os.path.join(b, n) for b, _, ns in os.walk(src) for n in ns)}
    total = collections.Counter()
    # where each (scope, name) is declared in each tree, so a declaration in another header is a move, not an add
    homes = []
    for files in ([p for b, _, ns in os.walk(src) for p in (os.path.join(b, n) for n in ns)
                   if p.endswith((".h", ".hpp")) and "RenderWare" not in p],
                  [p for ps in a_index.values() for p in ps], [p for ps in d_index.values() for p in ps]):
        home = collections.defaultdict(set)
        for f in files:
            for scope, name, _, _ in decls(f)[0]:
                home[(scope, name)].add(os.path.basename(f))
        homes.append(home)
    for low in headers:
        path = names.get(low, low)
        rel = os.path.relpath(path, src).replace("\\", "/")
        base = os.path.basename(path).lower()
        a_path, d_path = pick(a_index.get(base), rel), pick(d_index.get(base), rel)
        if not a_path and not d_path:
            continue
        a_base = os.path.basename(a_path) if a_path else None
        d_base = os.path.basename(d_path) if d_path else None
        ours, ours_cost = decls(path)
        a, a_cost = decls(a_path) if a_path else (collections.Counter(), {})
        d, d_cost = decls(d_path) if d_path else (collections.Counter(), {})
        units = "all" if low in pch else ",".join(sorted(readers[low]))
        rows = []
        for key in sorted(set(a) | set(d)):
            if ours[key] >= max(a[key], d[key]):
                continue
            scope, name, kind, n = key
            side = ("A" if a[key] > ours[key] else "") + ("D" if d[key] > ours[key] else "")
            mobile = bool(MOBILE.search(name) or MOBILE.search(scope) or scope.split("::")[0] in MOBILE_TYPES
                          or name in MOBILE_TYPES)
            if mobile and not options.mobile:
                continue
            cost = min(c for c in (a_cost.get(key), d_cost.get(key)) if c)
            elsewhere = homes[0].get((scope, name), set()) - {os.path.basename(path)}
            if elsewhere and not ours[key] and not any(k[:2] == (scope, name) for k in ours):
                if not options.all:
                    continue
                note = "ours has it in " + ",".join(sorted(elsewhere))
            elif kind != "f" and any(k[1] == name and k[2] == kind and k[0] != scope for k in ours):
                # the same name in another scope of the same header: a scope difference (an enum in its class or
                # not), which costs nothing
                if not options.all:
                    continue
                note = "ours has it in another scope"
            else:
                note = "mobile" if mobile else ""
            if kind == "f" and name.lstrip("~") == scope.split("::")[-1]:
                note = (note + "; " if note else "") + "constructor: changes code"
            elif kind == "f" and (scope.split("::")[-1], name) in sites:
                undefined = not sites[(scope.split("::")[-1], name)]
                note = (note + "; " if note else "") + ("no unit defines it" if undefined else "libGTASA defines it")
            rows.append(("add", side, scope, name, kind, n, cost, note))
        for key in sorted(ours):
            if a[key] or d[key]:
                continue
            scope, name, kind, n = key
            # an overload of a name the others have, or a member of a type they lack, is less sure
            similar = any(k[0] == scope and k[1] == name for k in list(a) + list(d))
            last = scope.split("::")[-1]
            if (last, name) in pc:
                note = "PC defines it"
            elif (homes[1].get((scope, name), set()) | homes[2].get((scope, name), set())) - {a_base, d_base}:
                note = "elsewhere in A/D: " + ",".join(sorted(homes[1].get((scope, name), set())
                                                               | homes[2].get((scope, name), set())))
                if not options.all:
                    continue
            elif kind != "f" and any(k[1] == name and k[2] == kind for k in list(a) + list(d)):
                note = "another scope in A/D"
                if not options.all:
                    continue
            elif name.lstrip("~") != last and b"\0" + name.encode() + b"\0" in strings:
                note = "libGTASA's DWARF names it"
                if not options.all:
                    continue
            elif PLACEHOLDER.search(name):
                note = "placeholder"
            else:
                note = "signature differs" if similar else ""
            if note == "PC defines it" and not options.all:
                continue
            rows.append(("drop", "", scope, name, kind, n, ours_cost[key], note))
        if not rows:
            continue
        if options.tsv:
            for r in rows:
                print("\t".join([rel, units] + ["" if x is None else str(x) for x in r]))
            continue
        print(f"{rel}  (A {os.path.relpath(a_path, android) if a_path else '-'}, "
              f"D {'yes' if d_path else '-'})  units: {units}")
        for r in rows:
            what, side, scope, name, kind, n, cost, note = r
            full = f"{scope}::{name}" if scope else name
            arity = f"/{n}" if n is not None else ""
            print(f"  {what:4} {side:2} {kind} {full}{arity}  cost {cost}" + (f"  [{note}]" if note else ""))
            total[what] += 1
    if not options.tsv:
        print(f"\n{total['add']} to add, {total['drop']} only ours")


if __name__ == "__main__":
    main()
