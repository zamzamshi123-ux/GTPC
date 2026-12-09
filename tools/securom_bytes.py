"""SecuROM's own bytes in the slots of the functions the SecuROM pass links from src/ (securom.py): asm/securom/.

A dual or equivalent function's slot in the compact exe is cl's code re-encoded by SecuROM's rules (securom.layout and
rewrite_patched), but for what no rule gives:
- the tail: where SecuROM's re-assembled code is shorter than cl's, the bytes after it, to where cl's code ends, are the
  cracked exe's there (SecuROM's stubs, decoys and junk in the moved function's old slot) and not nops;
- SecuROM's inline sequences, which our base's maker collapsed or left in: a long push, a pad put in.
Those are the only bytes of these slots that aren't made from src/, and they're kept here, one file per function that
has any, asm/securom/<address>.asm, with the offsets from the slot's start that tools/securom/securom.csv's tail and sequences
columns give. They're data only, `org` and `db` lines: SecuROM's stubs and its forms of single instructions (a long
push, 470510's folded cmp), never a function's code. securom.py reads them as text (parse takes no other line), and
nothing assembles or links them. securom.py writes them from the compact exe, the one place they're read from, and
the build needs no game exe.

    ; SecuROM's bytes in the slot of <symbol> (<address>), by offset from its start (tools/securom_bytes.py)
    ; tail 90-91
    org 090h
    db 0e9h, 012h, ...
    end
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FOLDER = os.path.join(ROOT, "asm", "securom")
# the whole grammar: a comment, an offset, bytes, the end
COMMENT = re.compile(r";[ -~]*")
ORG = re.compile(r"org 0([0-9a-f]+)h")
DB = re.compile(r"db 0[0-9a-f]{2}h(, 0[0-9a-f]{2}h)*")
END = "end"
PER_LINE = 16


class Malformed(Exception):
    pass


def path_of(address):
    return os.path.join(FOLDER, f"{address:08x}.asm")


def parse(text, name="asm/securom"):
    """{offset: bytes} of a file's text, each org's bytes as one piece. Anything but the grammar's lines is refused."""
    pieces = {}
    at = None
    ended = False
    for number, line in enumerate(text.split("\n"), 1):
        line = line.rstrip("\r")
        if not line or COMMENT.fullmatch(line):
            continue
        if ended:
            raise Malformed(f"{name} line {number}: something after the end")
        if line == END:
            ended = True
            continue
        m = ORG.fullmatch(line)
        if m:
            at = int(m[1], 16)
            if at in pieces:
                raise Malformed(f"{name} line {number}: offset {at:x} twice")
            pieces[at] = bytearray()
            continue
        if DB.fullmatch(line) and at is not None:
            pieces[at] += bytes(int(b.strip()[1:3], 16) for b in line[3:].split(","))
            continue
        raise Malformed(f"{name} line {number}: not an org, db, comment or end line")
    if not ended:
        raise Malformed(f"{name} has no end line")
    starts = sorted(pieces)
    for a, b in zip(starts, starts[1:]):
        if a + len(pieces[a]) > b:
            raise Malformed(f"{name}: the bytes at {a:x} run into those at {b:x}")
    return {at: bytes(data) for at, data in pieces.items()}


def read(address):
    """{offset: bytes} of a function's file, or {} where it has none."""
    path = path_of(address)
    if not os.path.exists(path):
        return {}
    with open(path) as f:
        return parse(f.read(), os.path.relpath(path, ROOT).replace(os.sep, "/"))


def text(address, symbol, pieces, notes):
    """A file's text: notes has a comment for each offset, what tools/securom/securom.csv's row calls it."""
    lines = [f"; SecuROM's bytes in the slot of {symbol} ({address:x}), by offset from its start (tools/securom_bytes.py)",
             "; data only: the SecuROM pass writes them over the slot, next to cl's code re-encoded"]
    for at in sorted(pieces):
        lines.append(f"; {notes[at]}")
        lines.append(f"org 0{at:x}h")
        data = pieces[at]
        for i in range(0, len(data), PER_LINE):
            lines.append("db " + ", ".join(f"0{b:02x}h" for b in data[i : i + PER_LINE]))
    lines.append(END)
    return "\n".join(lines) + "\n"


def write_all(found):
    """Writes asm/securom/ as found has it, {address: (symbol, pieces, notes)}, removing the files of the others."""
    os.makedirs(FOLDER, exist_ok=True)
    wanted = {os.path.basename(path_of(address)) for address in found}
    for name in os.listdir(FOLDER):
        if name.endswith(".asm") and name not in wanted:
            os.remove(os.path.join(FOLDER, name))
    for address, (symbol, pieces, notes) in found.items():
        content = text(address, symbol, pieces, notes)
        path = path_of(address)
        if os.path.exists(path):
            with open(path) as f:
                if f.read() == content:
                    continue
        with open(path, "w", newline="\n") as f:
            f.write(content)
