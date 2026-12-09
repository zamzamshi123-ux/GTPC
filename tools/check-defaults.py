#!/usr/bin/env python3
"""Checks that src/'s default arguments are Android's, are declared once, and aren't passed explicitly (#3358).

usage: check-defaults.py [--android DIR] [--check android,definitions,calls] [--path PREFIX] [--function NAME]
                         [--summary]

A lint for a person or an agent to act on: it changes nothing, isn't part of the build and always exits 0. It reports:

- android: a function declared in src/ that Android's sources (../gtasa-android/src, from GTASA_ANDROID
  if set, or DIR) also declare, where
  Android gives a parameter a default value and our declaration doesn't, or gives another value. Functions match by
  their class (the innermost one, or none for a free function), name and parameter count; where Android has two
  overloads of that shape, by the parameters' types too (compared loosely: names, const, & and * spacing and the
  integer aliases are dropped). A declaration without the default isn't reported where another declaration its file
  sees (through its includes) gives it. Our extra defaults, those Android lacks, aren't reported.
- definitions: a default argument on an out-of-line definition (C++ lets only one declaration give a parameter its
  default, and the definition repeating it is an error once a declaration has it), and two declarations of one
  function (class, name and parameter types) giving a parameter different defaults, or one giving it and one not.
  Partial copies of a class kept local to a .cpp (the brief's "keep new declarations local") show up here when they
  differ from the header's.
- calls: a call passing exactly the default value for its trailing parameters, which could be left out. A call is
  resolved within its own translation unit: the declarations of its file and of what it includes (quoted includes,
  from its folder and then src/), as cl sees them. A qualified call (CFoo::Bar) looks in that class, an unqualified one
  in the enclosing function's class, then the free functions, then every class; a call through . or -> in every class.
  It's reported only if every declaration it could be agrees that those arguments are defaults, and listed apart (as
  "check by hand") if another overload of the shortened call's length is visible. Values are compared as text, with
  numbers by value (1.0f is 1.0) and NULL, nullptr, nil and 0 as one value; true is not 1.

It's a tokenizer, not a C++ parser: preprocessor lines are skipped (so a macro's body isn't seen, and every branch of
an #if is read but #if 0's), templates aren't instantiated, and a function returning a function pointer isn't seen.
What it reports is a lead: the build and the four gates say whether a change is right. Default arguments don't change
the code cl generates (the caller still pushes the value) and add no symbols.

--path limits what's reported to files under PREFIX (relative to the repository, e.g. src/Game/Peds), --function to
one function's name, and --summary prints only the counts.
"""
import argparse
import collections
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "src")


def default_android():
    """GTASA_ANDROID's src, or that of a gtasa-android next to this checkout or to a folder it's in (a worktree's
    main checkout)"""
    if os.environ.get("GTASA_ANDROID"):
        return os.path.join(os.environ["GTASA_ANDROID"], "src")
    folder = ROOT
    while True:
        candidate = os.path.join(os.path.dirname(folder), "gtasa-android", "src")
        if os.path.isdir(candidate) or os.path.dirname(folder) == folder:
            return candidate
        folder = os.path.dirname(folder)


EXTENSIONS = (".h", ".hpp", ".cpp", ".c", ".inl")
CHECKS = ("android", "definitions", "calls")

TOKEN = re.compile(r"""
    (?P<space>[ \t\r\f\v]+)
  | (?P<newline>\n)
  | (?P<comment>//[^\n]*|/\*.*?\*/)
  | (?P<number>(?:\d+\.\d*|\.\d+|\d+)(?:[eE][+-]?\d+)?[fFlLuU]*|0[xX][0-9a-fA-F]+[uUlL]*)
  | (?P<ident>[A-Za-z_]\w*)
  | (?P<string>L?"(?:\\.|[^"\\\n])*")
  | (?P<char>L?'(?:\\.|[^'\\\n])*')
  | (?P<punct>::|->\*?|\.\.\.|<<=|>>=|[-+*/%&|^!=<>]=|&&|\|\||\+\+|--|<<|>>|[^\s])
""", re.S | re.X)
DIRECTIVE = re.compile(r"^[ \t]*#")
INCLUDE = re.compile(r'^[ \t]*#[ \t]*include[ \t]*"([^"]+)"')
IF_ZERO = re.compile(r"^[ \t]*#[ \t]*if[ \t]+0\b")
CONDITIONAL_START = re.compile(r"^[ \t]*#[ \t]*if")
CONDITIONAL_ELSE = re.compile(r"^[ \t]*#[ \t]*(else|elif)\b")
CONDITIONAL_END = re.compile(r"^[ \t]*#[ \t]*endif\b")

# what can come before a ( and isn't a call or a function's name
NOT_CALLS = {
    "if", "while", "for", "switch", "return", "sizeof", "catch", "defined", "__declspec", "throw", "__attribute__",
    "alignof", "__alignof", "decltype", "typeid", "static_cast", "dynamic_cast", "reinterpret_cast", "const_cast",
    "__asm", "_asm", "asm", "operator", "case", "do", "else", "new", "delete", "void", "int", "char", "short", "long",
    "float", "double", "unsigned", "signed", "bool", "__forceinline", "__inline", "inline", "__cdecl", "__stdcall",
    "__fastcall", "__thiscall", "WINAPI", "CALLBACK", "__try", "__except", "__finally", "_Pragma", "__pragma",
    "static_assert", "noexcept", "alignas",
}
# what may follow a function's ) up to its ; { or ctor initializers
SUFFIXES = {"const", "volatile", "override", "final", "noexcept"}
NULLS = {"NULL", "nullptr", "nil", "0"}
# integer aliases, for comparing parameter types loosely
ALIASES = {
    "int32": "int", "int32_t": "int", "sint32": "int", "uint32": "unsigned", "uint32_t": "unsigned",
    "unsignedint": "unsigned", "int16": "short", "int16_t": "short", "uint16": "unsignedshort",
    "uint16_t": "unsignedshort", "int8": "char", "int8_t": "char", "uint8": "unsignedchar", "uint8_t": "unsignedchar",
    "signedchar": "char", "bool8": "bool", "rwbool": "int", "rwint32": "int", "rwuint32": "unsigned", "float32": "float",
    "rwreal": "float", "long": "int", "unsignedlong": "unsigned",
}

Token = collections.namedtuple("Token", "kind text line")
Param = collections.namedtuple("Param", "type name default")


class Decl:
    """A function's declaration or definition: where it is, its class (innermost), name and parameters."""

    def __init__(self, path, line, klass, name, params, variadic, definition, out_of_line):
        self.path, self.line, self.klass, self.name = path, line, klass, name
        self.params, self.variadic = params, variadic
        self.definition, self.out_of_line = definition, out_of_line

    @property
    def full(self):
        return f"{self.klass}::{self.name}" if self.klass else self.name

    @property
    def minimum(self):
        count = len(self.params)
        while count and self.params[count - 1].default is not None:
            count -= 1
        return count

    def accepts(self, count):
        return self.minimum <= count and (self.variadic or count <= len(self.params))

    def signature(self):
        return tuple(loose_type(param.type) for param in self.params)


class Call:
    def __init__(self, path, line, name, qualifier, member, args, scope):
        self.path, self.line, self.name, self.qualifier = path, line, name, qualifier
        self.member, self.args, self.scope = member, args, scope


def text_of(tokens):
    """Tokens as text, spaced only where two words would run together"""
    out = []
    for token in tokens:
        if out and (out[-1][-1:].isalnum() or out[-1][-1:] == "_") and (token.text[:1].isalnum() or token.text[:1] == "_"):
            out.append(" ")
        out.append(token.text)
    return "".join(out)


def loose_type(text):
    text = re.sub(r"\b(const|volatile|struct|class|enum|union|register)\b", "", text)
    text = re.sub(r"\s+", "", text).lower()
    return ALIASES.get(text, text) if text.rstrip("*&") == text else \
        ALIASES.get(text.rstrip("*&"), text.rstrip("*&")) + text[len(text.rstrip("*&")):]


def number(text):
    text = text.lstrip("+")
    negative = text.startswith("-")
    text = text.lstrip("-")
    try:
        if text[:2].lower() == "0x":
            value = int(text.rstrip("uUlL"), 16)
        elif re.fullmatch(r"\d+[uUlL]*", text):
            value = int(text.rstrip("uUlL"))
        else:
            value = float(text.rstrip("fFlL"))
    except ValueError:
        return None
    return -value if negative else value


def same_value(a, b):
    if a == b:
        return True
    if a in NULLS and b in NULLS:
        return True
    x, y = number(a), number(b)
    return x is not None and y is not None and x == y


def tokenize(text):
    """The file's tokens, with preprocessor lines left out (and #if 0's blocks), and its quoted includes"""
    lines = text.split("\n")
    kept = []
    includes = []
    skipping = []  # one entry per open #if: True while inside an #if 0's first branch
    i = 0
    while i < len(lines):
        line = lines[i]
        if DIRECTIVE.match(line):
            directive = line
            start = i
            while directive.endswith("\\") and i + 1 < len(lines):
                i += 1
                directive = directive[:-1] + lines[i]
            if CONDITIONAL_START.match(directive):
                skipping.append(bool(IF_ZERO.match(directive)))
            elif CONDITIONAL_ELSE.match(directive) and skipping:
                skipping[-1] = False
            elif CONDITIONAL_END.match(directive) and skipping:
                skipping.pop()
            elif not any(skipping):
                match = INCLUDE.match(directive)
                if match:
                    includes.append(match.group(1))
            kept.extend([""] * (i - start + 1))
        else:
            kept.append("" if any(skipping) else line)
        i += 1
    text = "\n".join(kept)
    tokens = []
    line = 1
    for match in TOKEN.finditer(text):
        kind = match.lastgroup
        value = match.group()
        if kind == "newline":
            line += 1
        elif kind == "comment":
            line += value.count("\n")
        elif kind != "space":
            tokens.append(Token(kind, value, line))
    return tokens, includes


def matching(tokens, i):
    """The index of the bracket closing the one at i"""
    pairs = {"(": ")", "[": "]", "{": "}"}
    stack = [pairs[tokens[i].text]]
    j = i + 1
    while j < len(tokens):
        text = tokens[j].text
        if text in pairs:
            stack.append(pairs[text])
        elif stack and text == stack[-1]:
            stack.pop()
            if not stack:
                return j
        elif text in (")", "]", "}"):
            return j  # unbalanced: give up at the first closer
        j += 1
    return len(tokens) - 1


def split_commas(tokens):
    """Tokens split at the commas outside brackets (and outside a template's <>, where a name precedes the <)"""
    parts = [[]]
    depth = 0
    angle = 0
    for k, token in enumerate(tokens):
        text = token.text
        if text in "([{":
            depth += 1
        elif text in ")]}":
            depth -= 1
        elif text == "<" and depth == 0 and k and tokens[k - 1].kind == "ident" and is_template_name(tokens[k - 1].text):
            angle += 1
        elif text == ">" and angle:
            angle -= 1
        elif text == "," and depth == 0 and not angle:
            parts.append([])
            continue
        parts[-1].append(token)
    return parts if parts != [[]] else []


def is_template_name(text):
    return text in ("template", "vector", "list", "map", "pair") or text.startswith("T") and text[1:2].isupper()


def parse_params(tokens):
    """Parameters from what's between a declaration's parentheses: their type, name and default as text"""
    params = []
    variadic = False
    parts = split_commas(tokens)
    if len(parts) == 1 and text_of(parts[0]) == "void":
        return [], False
    for part in parts:
        if not part:
            continue
        if part[-1].text == "...":
            variadic = True
            continue
        equals = None
        depth = 0
        for k, token in enumerate(part):
            if token.text in "([{":
                depth += 1
            elif token.text in ")]}":
                depth -= 1
            elif token.text == "=" and depth == 0:
                equals = k
                break
        head = part if equals is None else part[:equals]
        default = None if equals is None else text_of(part[equals + 1:])
        name = None
        type_tokens = head
        if len(head) >= 2 and head[-1].kind == "ident" and head[-2].text not in ("::",):
            name = head[-1].text
            type_tokens = head[:-1]
        elif len(head) >= 2 and head[-1].text == "]":
            # an array parameter: its name is before the [
            k = len(head) - 1
            while k > 0 and head[k].text != "[":
                k -= 1
            if k and head[k - 1].kind == "ident":
                name = head[k - 1].text
                type_tokens = head[:k - 1] + [Token("punct", "*", head[k].line)]
        params.append(Param(text_of(type_tokens), name, default))
    return params, variadic


class Parser:
    """Walks one file's tokens: declarations at namespace and class scope, calls in function bodies"""

    def __init__(self, path, tokens, want_calls):
        self.path, self.tokens, self.want_calls = path, tokens, want_calls
        self.decls = []
        self.calls = []
        self.classes = set()

    def run(self):
        self.scope(0, len(self.tokens), None)
        return self

    def scope(self, start, end, klass):
        """Declarations from start to end, at a namespace's (klass None) or a class's scope"""
        tokens = self.tokens
        i = start
        head = []
        while i < end:
            token = tokens[i]
            text = token.text
            if text in ("public", "private", "protected") and i + 1 < end and tokens[i + 1].text == ":" and not head:
                i += 2
                continue
            if text == ";":
                self.statement(head, klass, None)
                head = []
                i += 1
                continue
            if text == "(" or text == "[":
                close = matching(tokens, i)
                head.extend(tokens[i:close + 1])
                i = close + 1
                continue
            if text == "{":
                close = matching(tokens, i)
                kind = self.block_kind(head)
                if kind == "class":
                    name = self.class_name(head)
                    if name:
                        self.classes.add(name)
                    self.scope(i + 1, close, name or klass)
                    # what follows a class's } up to its ; declares variables
                    j = close + 1
                    while j < end and tokens[j].text != ";":
                        j += 1
                    head = []
                    i = j + 1
                    continue
                if kind == "namespace":
                    self.scope(i + 1, close, klass)
                    head = []
                    i = close + 1
                    continue
                if kind == "function":
                    self.statement(head, klass, (i, close))
                    head = []
                    i = close + 1
                    # a ; after an inline body is allowed
                    if i < end and tokens[i].text == ";":
                        i += 1
                    continue
                # an initializer, an enum's body or something not understood: skipped, up to its ;
                head.extend(tokens[i:close + 1])
                i = close + 1
                if kind == "enum" or kind == "other" and not self.has_top_level(head, "="):
                    if i < end and tokens[i].text == ";":
                        i += 1
                    head = []
                continue
            if text == "}":
                i += 1
                continue
            head.append(token)
            i += 1

    @staticmethod
    def has_top_level(head, text):
        return any(token.text == text for token in head)

    def block_kind(self, head):
        texts = [token.text for token in head]
        if not texts:
            return "other"
        if texts[0] == "namespace" or texts[:2] == ["extern", '"C"'] or texts[:2] == ["extern", '"C++"']:
            return "namespace"
        if self.function_head(head) is not None:
            return "function"
        if "enum" in texts:
            return "enum"
        if "=" in texts:
            return "other"
        if any(word in texts for word in ("class", "struct", "union")):
            return "class"
        return "other"

    @staticmethod
    def class_name(head):
        texts = [token.text for token in head]
        for k, text in enumerate(texts):
            if text in ("class", "struct", "union"):
                # the last name before a : or the end, past __declspec(...) and the like
                names = []
                j = k + 1
                while j < len(texts) and texts[j] != ":":
                    if texts[j] == "(":
                        j = matching(head, j) + 1
                        continue
                    if head[j].kind == "ident":
                        names.append(texts[j])
                    j += 1
                return names[-1] if names else None
        return None

    def function_head(self, head):
        """(name start, open paren, close paren) of the function head declares, or None"""
        tokens = head
        k = 0
        while k < len(tokens):
            if tokens[k].text == "(" and not (k and tokens[k - 1].text == "operator"):
                close = matching(tokens, k)
                name_end = k - 1
                if name_end >= 0 and self.is_name(tokens, name_end) and self.suffix_ok(tokens, close + 1):
                    return self.name_start(tokens, name_end), k, close
                k = close + 1
                continue
            if tokens[k].text == "=" and not (k and tokens[k - 1].text == "operator") or tokens[k].text == "typedef":
                return None
            k += 1
        return None

    @staticmethod
    def is_name(tokens, k):
        token = tokens[k]
        if token.kind == "ident":
            return token.text not in NOT_CALLS
        # operator==, operator[] and so on
        if k >= 1 and tokens[k - 1].text == "operator":
            return True
        if token.text in ("]", ")") and k >= 2 and tokens[k - 1].text in ("[", "(") and tokens[k - 2].text == "operator":
            return True
        return False

    @staticmethod
    def name_start(tokens, k):
        if tokens[k].kind != "ident":
            while tokens[k].text != "operator":
                k -= 1
        if k >= 1 and tokens[k - 1].text == "~":
            k -= 1
        while k >= 2 and tokens[k - 1].text == "::" and tokens[k - 2].kind == "ident":
            k -= 2
        return k

    @staticmethod
    def suffix_ok(tokens, k):
        while k < len(tokens):
            text = tokens[k].text
            if text in SUFFIXES:
                k += 1
            elif text in ("throw", "__attribute__", "__declspec") and k + 1 < len(tokens) and tokens[k + 1].text == "(":
                k = matching(tokens, k + 1) + 1
            elif text == "=":
                return k + 1 < len(tokens) and tokens[k + 1].text in ("0", "default", "delete")
            elif text == ":":
                return True
            else:
                return False
        return True

    def statement(self, head, klass, body):
        """A declaration ending in ; (body None) or a function's definition with its body's span"""
        if not head or head[0].text in ("typedef", "using", "friend", "template") and head[0].text != "template":
            return
        if head[0].text == "template":
            # template <...>: drop the parameter list
            if len(head) > 1 and head[1].text == "<":
                depth = 0
                for k in range(1, len(head)):
                    if head[k].text == "<":
                        depth += 1
                    elif head[k].text == ">":
                        depth -= 1
                        if depth == 0:
                            head = head[k + 1:]
                            break
                    elif head[k].text == ">>":
                        depth -= 2
                        if depth <= 0:
                            head = head[k + 1:]
                            break
        found = self.function_head(head)
        if found is None:
            return
        start, open_paren, close = found
        names = [token.text for token in head[start:open_paren] if token.text != "::"]
        qualifiers = [token.text for token in head[start:open_paren - 1] if token.kind == "ident"]
        name = "".join(names[len(qualifiers):]) if names else None
        if not name:
            return
        if name.startswith("~"):
            name = "~" + name.lstrip("~")
        out_of_line = bool(qualifiers)
        owner = qualifiers[-1] if qualifiers else klass
        params, variadic = parse_params(head[open_paren + 1:close])
        self.decls.append(Decl(self.path, head[start].line, owner, name, params, variadic, body is not None,
                               out_of_line or (body is not None and klass is None)))
        if body is not None and self.want_calls:
            # a constructor's initializers, then its body
            self.body(head[close + 1:], owner)
            self.body(self.tokens[body[0] + 1:body[1]], owner)

    def body(self, tokens, klass):
        for i in range(len(tokens)):
            token = tokens[i]
            if token.text != "(" or i == 0:
                continue
            prev = tokens[i - 1]
            if prev.kind != "ident" or prev.text in NOT_CALLS:
                continue
            before = tokens[i - 2] if i >= 2 else None
            qualifier = None
            member = False
            local_type = None
            if before is not None and before.text == "::" and i >= 3 and tokens[i - 3].kind == "ident":
                qualifier = tokens[i - 3].text
            elif before is not None and before.text in (".", "->"):
                member = True
            elif before is not None and before.kind == "ident" and before.text not in NOT_CALLS | {"return", "else"}:
                local_type = before.text  # CFoo foo(...): foo is a local, built by CFoo's constructor
            close = matching(tokens, i)
            args = [text_of(part) for part in split_commas(tokens[i + 1:close])]
            if local_type is not None:
                self.calls.append(Call(self.path, prev.line, local_type, local_type, False, args, klass))
                self.calls[-1].local = prev.text
            else:
                self.calls.append(Call(self.path, prev.line, prev.text, qualifier, member, args, klass))
                self.calls[-1].local = None


def source_files(top):
    for folder, dirs, files in os.walk(top):
        dirs.sort()
        for name in sorted(files):
            if name.endswith(EXTENSIONS):
                yield os.path.join(folder, name)


def read(path):
    with open(path, encoding="utf-8", errors="replace") as handle:
        return handle.read()


def rel(path):
    return os.path.relpath(path, ROOT).replace(os.sep, "/")


class Tree:
    """Every file's declarations, calls and includes"""

    def __init__(self, top, want_calls):
        self.top = top
        self.files = {}
        for path in source_files(top):
            tokens, includes = tokenize(read(path))
            parser = Parser(path, tokens, want_calls).run()
            self.files[path] = (parser, includes)

    def resolve(self, path, name):
        for folder in (os.path.dirname(path), self.top):
            candidate = os.path.normpath(os.path.join(folder, name))
            if candidate in self.files:
                return candidate
        return None

    def unit(self, path):
        """The files a translation unit reads: path and everything it includes, in order"""
        seen = []
        stack = [path]
        while stack:
            current = stack.pop()
            if current in seen:
                continue
            seen.append(current)
            for name in reversed(self.files[current][1]):
                found = self.resolve(current, name)
                if found and found not in seen:
                    stack.append(found)
        return seen

    def decls(self):
        for parser, _ in self.files.values():
            yield from parser.decls


def merged_defaults(decls):
    """The defaults a group of one function's declarations give, parameter by parameter"""
    count = len(decls[0].params)
    defaults = [None] * count
    for decl in decls:
        for k, param in enumerate(decl.params):
            if param.default is not None and defaults[k] is None:
                defaults[k] = param.default
    return defaults


def check_android(ours, android, report):
    android_index = collections.defaultdict(list)
    android_shapes = collections.Counter()
    for decl in android.decls():
        if not decl.out_of_line:
            android_shapes[(decl.klass, decl.name, len(decl.params))] += 1
    android_shapes = collections.defaultdict(list, {key: [None] * count for key, count in android_shapes.items()})
    for decl in android.decls():
        if not decl.out_of_line and any(param.default is not None for param in decl.params):
            android_index[(decl.klass, decl.name, len(decl.params))].append(decl)
    for decl in ours.decls():
        if decl.out_of_line:
            continue
        theirs = android_index.get((decl.klass, decl.name, len(decl.params)))
        if not theirs:
            continue
        if len(theirs) > 1 or len(android_shapes[(decl.klass, decl.name, len(decl.params))]) > 1:
            # an overload of the same shape: the types have to say which
            same = [other for other in theirs if other.signature() == decl.signature()]
            if len(same) != 1:
                continue
            theirs = same
        their = theirs[0]
        # the defaults the declarations its file sees give (a .cpp's local copy of a header's declaration has them)
        visible = [other for name in ours.unit(decl.path) for other in ours.files[name][0].decls
                   if not other.out_of_line and (other.klass, other.name, other.signature()) ==
                   (decl.klass, decl.name, decl.signature())]
        defaults = merged_defaults(visible or [decl])
        for k, (mine, other) in enumerate(zip(decl.params, their.params)):
            if other.default is None:
                continue
            if mine.default is None and defaults[k] is not None and same_value(defaults[k], other.default):
                continue
            if mine.default is not None and same_value(mine.default, other.default):
                continue
            ours_text = "none" if mine.default is None else mine.default
            report("android", decl.path, decl.line,
                   f"{decl.full}: parameter {k + 1} '{mine.name or other.name or '?'}': ours {ours_text}, "
                   f"Android {other.default} ({os.path.relpath(their.path, os.path.dirname(android.top))}:{their.line})")


def check_definitions(ours, report):
    groups = collections.defaultdict(list)
    for decl in ours.decls():
        groups[(decl.klass, decl.name, decl.signature())].append(decl)
    for (klass, name, _), decls in sorted(groups.items(), key=lambda item: (item[1][0].path, item[1][0].line)):
        declarations = [decl for decl in decls if not decl.out_of_line]
        for decl in decls:
            if decl.out_of_line and decl.definition:
                given = [(k, param) for k, param in enumerate(decl.params) if param.default is not None]
                if given and (declarations or decl.klass):
                    for k, param in given:
                        report("definitions", decl.path, decl.line,
                               f"{decl.full}: parameter {k + 1} '{param.name or '?'}': default {param.default} on its "
                               f"out-of-line definition")
        for k in range(len(declarations[0].params) if declarations else 0):
            values = {}
            for decl in declarations:
                values.setdefault(decl.params[k].default, decl)
            if len(values) <= 1:
                continue
            if all(value is not None for value in values) and \
                    all(same_value(value, next(iter(values))) for value in values):
                continue
            first = declarations[0]
            for value, decl in values.items():
                if decl is first:
                    continue
                report("definitions", decl.path, decl.line,
                       f"{decl.full}: parameter {k + 1} '{decl.params[k].name or first.params[k].name or '?'}': "
                       f"default {value if value is not None else 'none'} here, "
                       f"{first.params[k].default if first.params[k].default is not None else 'none'} at "
                       f"{rel(first.path)}:{first.line}")


def check_calls(ours, report, paths):
    units = {}
    for path in ours.files:
        if not path.endswith((".cpp", ".c")):
            continue
        if paths and not any(rel(path).startswith(prefix) for prefix in paths):
            continue
        units[path] = ours.unit(path)
    for path, files in sorted(units.items()):
        by_name = collections.defaultdict(list)
        free = collections.defaultdict(list)
        by_class = collections.defaultdict(list)
        for name in files:
            for decl in ours.files[name][0].decls:
                by_name[decl.name].append(decl)
                if decl.klass is None:
                    free[decl.name].append(decl)
                else:
                    by_class[(decl.klass, decl.name)].append(decl)
        for call in ours.files[path][0].calls:
            if call.local is not None:
                pool = by_class.get((call.qualifier, call.qualifier), [])
            elif call.qualifier is not None:
                pool = by_class.get((call.qualifier, call.name), []) or free.get(call.name, [])
            elif call.member:
                pool = [decl for decl in by_name.get(call.name, []) if decl.klass is not None]
            else:
                pool = by_class.get((call.scope, call.name), []) or free.get(call.name, []) or by_name.get(call.name, [])
            if not pool:
                continue
            count = len(call.args)
            # one function's declarations, grouped, so a default given once counts for all of them
            functions = collections.defaultdict(list)
            for decl in pool:
                functions[(decl.klass, decl.name, decl.signature())].append(decl)
            candidates = []
            for decls in functions.values():
                defaults = merged_defaults(decls)
                minimum = len(defaults)
                while minimum and defaults[minimum - 1] is not None:
                    minimum -= 1
                if minimum <= count and (count <= len(defaults) or any(decl.variadic for decl in decls)):
                    candidates.append((decls[0], defaults, minimum))
            if not candidates:
                continue
            keep = 0
            for decl, defaults, minimum in candidates:
                k = count
                while k > minimum and k <= len(defaults) and defaults[k - 1] is not None and \
                        same_value(call.args[k - 1], defaults[k - 1]):
                    k -= 1
                keep = max(keep, k)
            if keep == count:
                continue
            # another overload taking the shortened call
            others = [decls[0] for decls in functions.values()
                      if decls[0] not in [candidate[0] for candidate in candidates]
                      and any(decl.minimum <= keep and (decl.variadic or keep <= len(decl.params)) for decl in decls)]
            decl = candidates[0][0]
            dropped = ", ".join(call.args[keep:])
            what = f"{decl.full}" + (f" (local {call.local})" if call.local else "")
            message = f"{what}: passes {dropped} for parameter{'s' if count - keep > 1 else ''} " \
                      f"{keep + 1}{'-' + str(count) if count - keep > 1 else ''}, the default" + \
                      ("s" if count - keep > 1 else "") + f" (declared {rel(decl.path)}:{decl.line})"
            if len(candidates) > 1:
                message += f"; {len(candidates)} declarations agree"
            if others:
                message += f"; check by hand: {others[0].full} ({rel(others[0].path)}:{others[0].line}) " \
                           f"also takes {keep} argument{'s' if keep != 1 else ''}"
                report("calls-check", call.path, call.line, message, decl.full)
            else:
                report("calls", call.path, call.line, message, decl.full)


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--android", default=default_android(), help="Android's src folder")
    parser.add_argument("--check", default=",".join(CHECKS), help="which checks, comma separated: " + ", ".join(CHECKS))
    parser.add_argument("--path", action="append", default=[], help="only report files under this prefix")
    parser.add_argument("--function", help="only report this function's name (or Class::Name)")
    parser.add_argument("--summary", action="store_true", help="print only the counts")
    args = parser.parse_args()
    checks = set(args.check.split(","))
    unknown = checks - set(CHECKS)
    if unknown:
        sys.exit(f"unknown check: {', '.join(sorted(unknown))}")
    prefixes = [prefix.replace("\\", "/").rstrip("/") for prefix in args.path]

    found = collections.defaultdict(list)

    def report(section, path, line, message, function=None):
        name = rel(path)
        if prefixes and not any(name == prefix or name.startswith(prefix + "/") for prefix in prefixes):
            return
        subject = function or message.split(": ")[0]
        if args.function and args.function not in (subject, subject.split("::")[-1]):
            return
        found[section].append((name, line, message, subject))

    ours = Tree(SRC, "calls" in checks)
    if "android" in checks:
        if not os.path.isdir(args.android):
            sys.exit(f"{args.android}: not found (--android)")
        check_android(ours, Tree(args.android, False), report)
    if "definitions" in checks:
        check_definitions(ours, report)
    if "calls" in checks:
        check_calls(ours, report, [prefix for prefix in prefixes])

    titles = {
        "android": "Defaults Android's declarations give and ours don't",
        "definitions": "Defaults on definitions, or differing between declarations",
        "calls": "Calls passing a default explicitly",
        "calls-check": "Calls passing a default explicitly, where another overload would take the shorter call",
    }
    for section in ("android", "definitions", "calls", "calls-check"):
        rows = sorted(found[section])  # two calls on one line are two rows
        found[section] = rows
        if args.summary or not rows:
            continue
        print(f"## {titles[section]} ({len(rows)})")
        for name, line, message, _ in rows:
            print(f"{name}:{line}: {message}")
        print()
    print("summary: " + ", ".join(f"{section} {len(found[section])}"
                                  for section in ("android", "definitions", "calls", "calls-check")))
    if found["calls"] or found["calls-check"]:
        functions = collections.Counter(row[3] for row in found["calls"] + found["calls-check"])
        print("calls by function: " + ", ".join(f"{name} {count}" for name, count in functions.most_common(15)))


if __name__ == "__main__":
    main()
