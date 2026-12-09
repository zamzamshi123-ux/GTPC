#!/usr/bin/env python3
"""Makes a logging copy of VC7 C2.DLL (13.00.9466) or VC6's: usage patch-c2.py <clean C2.DLL> <output C2.DLL>

C2 has a log behind its option -Fg<file> (cl: /d2Fg<file>), but only opens it for profile-guided modes, which need
pogodb70.dll, and its messages are behind PGO-only paths. This opens that file in a normal compile, flushes after each
message, lets the compiler's own eight inline legality reasons print ("ERR: Pogo wants to inline..."), and adds one line of
our own, marked C2LOG, for each verdict of the non-PGO inline heuristic, which has no message, and after it a "site"
line with the frequency of the call's block that its weight is worked out from. Without /d2Fg no log is written.

It also logs the table behind the "symbol number mod 64" symptoms (docs/decompiling.md#symbol-numbers): before the
register allocator, each constant and each global's address or memory operand that a function uses gets a temporary, kept
in 64 buckets by the constant's value, or the global's symbol number, mod 64. The temporaries no code ended up using are
then let go bucket by bucket, from 0 to 63, and that order is what changes the function's registers and stack slots. A
"constants" line names the function and a "constant" line follows for each temporary, in that order: refs=0 is one let go.

And the register allocator's choices (docs/decompiling.md#the-register-allocator): a "colour" line names the function,
a "node" line gives each live range as it's taken off the list sorted by priority, with its free registers, and a "pick"
line the score of each, and the one chosen, or a "memory", "none" or "later" line says why it got none here. A
"dropped" line gives each range taken out of the list without a "node" line, its free registers all taken by ranges
coloured since, when a pick hands back ranges to spill.

In a section of its own (.c2x87), the x87 stack's allocator (docs/decompiling.md#the-x87-stack): an "x87 colour" line names
the function, an "x87 memory" line gives each floating-point live range left in memory and an "x87 node" line each one
taken off the sorted list, kept on the stack or spilled. And the scheduler (docs/decompiling.md#the-scheduler): a "sched"
line names the function, a "sched region" line starts each region it schedules, a "sched node" line gives each instruction
with its priority, what that's made of and the instructions that depend on it, and a "sched cycle" line each cycle's ready
list and what it issued.

In another section of its own (.c2blk), the block layout's decisions (docs/decompiling.md#the-block-layout): a "blocks"
line for each merge of two copies of the same instructions (cross-jumping), each jump sent to another label and the rule
that did it, each block moved after a jump, each jcc inverted and each block considered for copying in place of a jump to
it, and the order of the labels before the optimiser, after register allocation and before the function is written out.

In a third section of its own (.c2ord), the order of a commutative operation's operands
(docs/decompiling.md#operand-order): a "commute" line each time the optimiser sorts the operands of an add, a multiply,
an and, an or or an xor, with each operand's rank, which decides it, and a "commute ... lower" line each time the float
lowering puts a first operand reached through a pointer last.

In a fourth (.c2frm), how the stack frame is packed (docs/decompiling.md#the-stack-frame): a "frame" line names the
function, a "frame var" line gives each local, argument and temporary left in memory, in the order they're packed, with
its size, its references, the numbers of those live at the same time and the slots it was turned down by, a "frame
args" line what the first packing came to, a "frame again" line when it starts again without the arguments' slots, a
"frame packed" line each slot as packed when the slots are sorted afterwards, and a "frame slot" line each slot with
its offset and the variables sharing it. Before the "frame" line, with exception handling, a "frame alias" line for
each alias symbol of a call whose own list has __$EHRec$, with how many calls have it and its variables, a group's in
brackets, each with its id (docs/symptoms/2026-11-14-0515: the one on most calls keeps its locals live throughout).

In a fifth (.c2frq), the blocks' frequencies the inliner weighs a call by (docs/decompiling.md#cl-13s-inliner-weights):
a "freq" line names each function the inliner looks for calls in (an expanded callee's copy too), and a "freq block"
line gives each of its blocks with its first source line, how many times it runs per call of the function, its loop
and its edges out, each with its frequency, and in.

It takes VC6's C2.DLL (13.00.9044, RenderWare's) too, told apart by its hash: that copy logs the same constants and register
allocator lines, behind /d2db<file> as it has no -Fg, and before the "node" lines a "block" line for each block's weight
with a "uses" or "live" line for each priority it changes. And its own inliner's decisions, which is another than cl 13's
(docs/decompiling.md#vc6s-inliner): an "inline" line for each function with its size and its budget, a "caller" line for
the verdict on each call with the sizes it compares, and a "call" line for what became of it. In a section of its own
(.c2ord), its operand order's "commute" and "commute ... lower" lines, as cl 13's, in another (.c2blk) its block
layout's "blocks" lines, as cl 13's, and in another (.c2sch) its scheduler's "sched" lines, as cl 13's, with the
pseudo-ops the IL leaves among the instructions (a bracket's paren) named. It has no x87 or frame lines.
"""
import hashlib
import struct
import sys

SHA256 = "3755d22dd896ca0045b22b0478d6ad56185d0c98845e2aa2e1d2300460289ad0"
BASE = 0x10700000           # this DLL's sections have file offset == RVA
CAVE = 0x14b820             # zeroes at the end of .text
TEXT_END = 0x14c000         # where .rdata starts
SCORES = 0x10896ff0         # zeroes at the end of .data's last page: three dwords
FILE = 0x10895f54           # FILE* of the log
PATH = 0x108642a4           # -Fg option value
MODE_A = 0x10861934         # "a"
FOPEN = 0x1084c150          # IAT
FFLUSH = 0x1084c0e4         # IAT
INL_S = 0x1086f5a8          # -inlS value
INL_T = 0x1086f5a4          # -inlT value
SYM_NAME = 0x10770d48       # eax = symbol, one stack argument (0), callee cleans
NAME_TEXT = 0x1077c653      # esi = a name, returns its text, as the listing shows it
LOG = 0x1082d14b            # printf-like, caller cleans, does nothing without a log
# the constant and address temporaries: the call that lets the unused ones go, esi = the function, and its loop, ebp = one
CONSTANTS_CALL = 0x1071c9bc
CONSTANTS_RELEASE = 0x10721e55
CONSTANT_LOOP = 0x10721eb5
# the register allocator (P2\color.c), 1072311b: for each register class it sorts the live ranges by priority and
# gives each in turn the free register with the lowest score, the class's order breaking ties
COLOUR_START = 0x10723145   # ebp = the function, once there's something to colour
COLOUR_NODE = 0x10723016    # ebp = the live range just taken off the sorted list, [esp+1ch] = its class
COLOUR_PICK = 0x10727f90    # ebx = the register chosen, [esp+20h] = the live range
COLOUR_MEMORY = 0x1072346c  # ebp = a live range left in memory, its weight not being positive
COLOUR_NONE = 0x107234a2    # ebp = a live range with no register free
COLOUR_LATER = 0x10722eff   # ebp = a live range put back in the list
NO_FREE = 0x107ad61d        # what COLOUR_NONE calls
CLASS = 0x10896ffc          # the class being coloured, after SCORES
CLASS_ORDER = 0x10853194    # per class, the registers it can have, zero-ended, in the order ties go
REG_SCORE = 0x1086e28c      # the score of each register for the live range being given one
REG_NAME = 0x1085e920       # the name of each register
COLOUR_DROPPED = 0x10722f3d # ecx = a live range still in the list, once a pick has handed back ranges to spill: it's
                            # unlinked and spilled with no other line if its byte +5 has 2, its free registers all taken
FREQUENCY_ONE = 100000000   # a block's frequency, a qword, for once per call of the function
# the eight legality reasons' "if (mode == 2)" guards, all 2-byte jne
REASON_GUARDS = [0x107ca499, 0x107ca4dc, 0x107ca55d, 0x107ca59b, 0x107ca5bb, 0x107ca63f, 0x107ca667, 0x107ca684]


class Code:
    def __init__(self, va):
        self.va, self.b, self.fix, self.labels, self.short = va, bytearray(), [], {}, []

    def here(self):
        return self.va + len(self.b)

    def raw(self, *v):
        self.b += bytes(v)

    def abs(self, v):
        """a 32-bit absolute operand, which needs a relocation"""
        self.fix.append(self.here())
        self.b += struct.pack("<I", v)

    def rel(self, target):
        self.b += struct.pack("<i", target - self.here() - 4)

    def jmp(self, target):
        self.raw(0xe9); self.rel(target)

    def call(self, target):
        self.raw(0xe8); self.rel(target)

    def je(self, target):
        self.raw(0x0f, 0x84); self.rel(target)

    def short_jump(self, op, label):
        self.raw(op, 0)
        self.short.append((len(self.b), label))

    def label(self, name):
        if name in self.labels:     # the later one would take the earlier one's jumps
            sys.exit(f"label {name} is defined twice")
        self.labels[name] = len(self.b)

    def string(self, text):
        va = self.here()
        self.b += text.encode() + b"\0"
        return va

    def finish(self):
        for at, label in self.short:
            self.b[at - 1] = struct.pack("<b", self.labels[label] - at)[0]


def build(cave):
    c = Code(cave)
    site = {}

    fmt_caller = c.string("C2LOG:\tcaller %s")
    fmt_verdict = c.string(" callee %s go=%d cost78=%d size68=%d flags64=%x final=%d early=%d weighted=%d inlS=%d inlT=%d\n")
    fmt_constants = c.string("C2LOG:\tconstants %s\n")
    fmt_constant = c.string("C2LOG:\tconstant bucket=%d id=%d refs=%d kind=%d key=%d %s\n")
    fmt_site = c.string("C2LOG:\tsite freq=")
    fmt_frequency = c.string("%I64u.%08u")
    empty = c.string("")
    end = c.string("\n")
    while c.here() & 3:
        c.raw(0)

    # open the log, if one was asked for and PGO hasn't
    site["open"] = c.here()
    c.raw(0xa1); c.abs(FILE)                    # mov eax, [file]
    c.raw(0x85, 0xc0)                           # test eax, eax
    c.short_jump(0x75, "opened")                # jne opened
    c.raw(0xa1); c.abs(PATH)                    # mov eax, [path]
    c.raw(0x85, 0xc0)                           # test eax, eax
    c.short_jump(0x74, "opened")                # je opened
    c.raw(0x68); c.abs(MODE_A)                  # push "a"
    c.raw(0x50)                                 # push eax
    c.raw(0xff, 0x15); c.abs(FOPEN)             # call [fopen]
    c.raw(0x83, 0xc4, 0x08)                     # add esp, 8
    c.raw(0xa3); c.abs(FILE)                    # mov [file], eax
    c.raw(0xb8, 0xff, 0xff, 0xff, 0xff)         # mov eax, -1
    c.raw(0xa3); c.abs(SCORES)                  # no scores yet
    c.raw(0xa3); c.abs(SCORES + 4)
    c.raw(0xa3); c.abs(SCORES + 8)
    c.label("opened")
    c.jmp(0x107ba654)                           # what was called here

    # flush after each print: the tail of the log function, whose result is in eax
    site["flush"] = c.here()
    c.raw(0x83, 0xc4, 0x0c)                     # add esp, 0Ch
    c.raw(0x50)                                 # push eax
    c.raw(0xff, 0x35); c.abs(FILE)              # push [file]
    c.raw(0xff, 0x15); c.abs(FFLUSH)            # call [fflush]
    c.raw(0x59)                                 # pop ecx
    c.raw(0x58)                                 # pop eax
    c.raw(0x5e)                                 # pop esi
    c.raw(0xc3)                                 # ret

    # the score, as each comparison sees it
    site["early"] = c.here()
    c.raw(0x89, 0x15); c.abs(SCORES + 4)        # mov [early], edx
    c.raw(0xa1); c.abs(INL_S)                   # mov eax, [inlS]
    c.jmp(0x1077178f)

    site["weighted"] = c.here()
    c.raw(0xa3); c.abs(SCORES + 8)              # mov [weighted], eax
    c.raw(0x3b, 0x05); c.abs(INL_T)             # cmp eax, [inlT]
    c.jmp(0x10771822)

    site["final"] = c.here()
    c.raw(0x89, 0x35); c.abs(SCORES)            # mov [final], esi
    c.raw(0x8b, 0x0d); c.abs(INL_S)             # mov ecx, [inlS]
    c.jmp(0x10771a3f)

    # ecx = a frequency, a qword in FREQUENCY_ONEs: prints it as a number of times per call, to eight places
    site["frequency"] = c.here()
    c.raw(0x56)                                 # push esi
    c.raw(0xbe, *struct.pack("<I", FREQUENCY_ONE))  # mov esi, FREQUENCY_ONE
    c.raw(0x8b, 0x41, 0x04)                     # mov eax, [ecx+4]
    c.raw(0x33, 0xd2)                           # xor edx, edx
    c.raw(0xf7, 0xf6)                           # div esi
    c.raw(0x50)                                 # push eax              ; the whole part's high dword
    c.raw(0x8b, 0x01)                           # mov eax, [ecx]
    c.raw(0xf7, 0xf6)                           # div esi
    c.raw(0x59)                                 # pop ecx
    c.raw(0x52)                                 # push edx              ; the fraction
    c.raw(0x51)                                 # push ecx
    c.raw(0x50)                                 # push eax
    c.raw(0x68); c.abs(fmt_frequency)           # push fmt
    c.call(LOG)
    c.raw(0x83, 0xc4, 0x10)                     # add esp, 10h
    c.raw(0x5e)                                 # pop esi
    c.raw(0xc3)                                 # ret

    # ecx = a call site (inl_collect_sites' record: +4 the call, +10h its block's frequency): a "site" line
    site["site"] = c.here()
    c.raw(0x51)                                 # push ecx
    c.raw(0x68); c.abs(fmt_site)                # push fmt
    c.call(LOG)
    c.raw(0x83, 0xc4, 0x04)                     # add esp, 4
    c.raw(0x59)                                 # pop ecx
    c.raw(0x83, 0xc1, 0x10)                     # add ecx, 10h
    c.call(site["frequency"])
    c.raw(0x68); c.abs(end)                     # push "\n"
    c.call(LOG)
    c.raw(0x83, 0xc4, 0x04)                     # add esp, 4
    c.raw(0xc3)                                 # ret

    # the verdict on a call: eax = verdict, esi = call, ebp = caller, edi = the site
    site["verdict"] = c.here()
    c.raw(0x60)                                 # pushad
    c.raw(0x8b, 0x0d); c.abs(FILE)              # mov ecx, [file]
    c.raw(0x85, 0xc9)                           # test ecx, ecx
    c.je(0)                                     # je skip, placed below
    no_log = len(c.b)
    c.raw(0x8b, 0x46, 0x28)                     # mov eax, [esi+28h]
    c.raw(0x80, 0x78, 0x08, 0x04)               # cmp byte ptr [eax+8], 4
    c.short_jump(0x75, "skip")                  # jne skip
    c.raw(0x8b, 0x58, 0x18)                     # mov ebx, [eax+18h]    ; callee
    c.raw(0x6a, 0x00)                           # push 0
    c.raw(0x8b, 0x45, 0x00)                     # mov eax, [ebp]        ; caller's symbol
    c.call(SYM_NAME)
    c.raw(0x50)                                 # push eax
    c.raw(0x68); c.abs(fmt_caller)              # push fmt
    c.call(LOG)
    c.raw(0x83, 0xc4, 0x08)                     # add esp, 8
    c.raw(0xff, 0x35); c.abs(INL_T)             # push [inlT]
    c.raw(0xff, 0x35); c.abs(INL_S)             # push [inlS]
    c.raw(0xff, 0x35); c.abs(SCORES + 8)        # push [weighted]
    c.raw(0xff, 0x35); c.abs(SCORES + 4)        # push [early]
    c.raw(0xff, 0x35); c.abs(SCORES)            # push [final]
    c.raw(0xff, 0x73, 0x64)                     # push [ebx+64h]
    c.raw(0x0f, 0xb7, 0x43, 0x68)               # movzx eax, word ptr [ebx+68h]
    c.raw(0x50)                                 # push eax
    c.raw(0xff, 0x73, 0x78)                     # push [ebx+78h]
    c.raw(0xff, 0x74, 0x24, 0x3c)               # push saved eax: pushad's slot 1Ch, past eight pushes
    c.raw(0x6a, 0x00)                           # push 0
    c.raw(0x8b, 0xc3)                           # mov eax, ebx
    c.call(SYM_NAME)
    c.raw(0x50)                                 # push eax
    c.raw(0x68); c.abs(fmt_verdict)             # push fmt
    c.call(LOG)
    c.raw(0x83, 0xc4, 0x2c)                     # add esp, 2Ch
    c.raw(0x8b, 0x0c, 0x24)                     # mov ecx, [esp]        ; pushad's edi, the site
    c.call(site["site"])
    c.raw(0xb8, 0xff, 0xff, 0xff, 0xff)         # mov eax, -1
    c.raw(0xa3); c.abs(SCORES)
    c.raw(0xa3); c.abs(SCORES + 4)
    c.raw(0xa3); c.abs(SCORES + 8)
    c.label("skip")
    struct.pack_into("<i", c.b, no_log - 4, len(c.b) - no_log)
    c.raw(0x61)                                 # popad
    c.raw(0x85, 0xc0)                           # test eax, eax
    c.je(0x107714e7)
    c.raw(0x56)                                 # push esi
    c.jmp(0x10771555)

    # the function whose temporaries follow
    site["constants"] = c.here()
    c.raw(0x60)                                 # pushad
    c.raw(0x83, 0x3d); c.abs(FILE); c.raw(0x00) # cmp [file], 0
    c.short_jump(0x74, "no_constants")          # je
    c.raw(0x6a, 0x00)                           # push 0
    c.raw(0x8b, 0x06)                           # mov eax, [esi]        ; the function's symbol
    c.call(SYM_NAME)
    c.raw(0x50)                                 # push eax
    c.raw(0x68); c.abs(fmt_constants)           # push fmt
    c.call(LOG)
    c.raw(0x83, 0xc4, 0x08)                     # add esp, 8
    c.label("no_constants")
    c.raw(0x61)                                 # popad
    c.jmp(CONSTANTS_RELEASE)                    # what was called here, which returns past the call

    # one temporary: ebp = it, [ebp+28h] = the operand it stands for, [ebp+34h] = its id and use count
    site["constant"] = c.here()
    c.raw(0x60)                                 # pushad
    c.raw(0x83, 0x3d); c.abs(FILE); c.raw(0x00) # cmp [file], 0
    c.short_jump(0x74, "no_constant")           # je
    c.raw(0x8b, 0x4d, 0x28)                     # mov ecx, [ebp+28h]    ; the operand
    c.raw(0x8b, 0x41, 0x18)                     # mov eax, [ecx+18h]    ; a constant's value, or a symbol
    c.raw(0x0f, 0xb6, 0x51, 0x08)               # movzx edx, byte ptr [ecx+8]   ; its kind
    c.raw(0x83, 0xfa, 0x07)                     # cmp edx, 7
    c.short_jump(0x75, "symbol")                # jne symbol
    c.raw(0x68); c.abs(empty)                   # push ""
    c.raw(0x50)                                 # push eax              ; the key is the value
    c.short_jump(0xeb, "print")                 # jmp print
    c.label("symbol")
    c.raw(0x83, 0xfa, 0x03)                     # cmp edx, 3
    c.short_jump(0x75, "named")                 # jne named
    c.raw(0x8b, 0x40, 0x08)                     # mov eax, [eax+8]
    c.raw(0x8b, 0x00)                           # mov eax, [eax]
    c.label("named")
    c.raw(0x8b, 0xd8)                           # mov ebx, eax          ; which the name call keeps
    c.raw(0x52)                                 # push edx
    c.raw(0x6a, 0x00)                           # push 0
    c.call(SYM_NAME)
    c.raw(0x5a)                                 # pop edx
    c.raw(0x50)                                 # push eax              ; the name
    c.raw(0xff, 0x73, 0x28)                     # push [ebx+28h]        ; the key is its symbol number
    c.label("print")
    c.raw(0x52)                                 # push edx              ; kind
    c.raw(0x8b, 0x45, 0x34)                     # mov eax, [ebp+34h]
    c.raw(0xff, 0x70, 0x14)                     # push [eax+14h]        ; uses
    c.raw(0xff, 0x30)                           # push [eax]            ; id
    c.raw(0x8b, 0x44, 0x24, 0x44)               # mov eax, [esp+44h]    ; the bucket's offset: its slot 10h, past pushad and four
    c.raw(0xc1, 0xe8, 0x02)                     # shr eax, 2
    c.raw(0x50)                                 # push eax
    c.raw(0x68); c.abs(fmt_constant)            # push fmt
    c.call(LOG)
    c.raw(0x83, 0xc4, 0x1c)                     # add esp, 1Ch
    c.label("no_constant")
    c.raw(0x61)                                 # popad
    c.raw(0x8b, 0x45, 0x34)                     # mov eax, [ebp+34h]    ; what was here
    c.raw(0x83, 0x78, 0x14, 0x01)               # cmp dword ptr [eax+14h], 1
    c.jmp(CONSTANT_LOOP + 7)

    colour(c, site)
    c.finish()
    return c, site


def colour(c, site):
    """The register allocator's choices: a "colour" line names the function, a "node" line follows for each live range
    as it's taken off the list sorted by priority, and a "pick" line with the score of each free register, or a line
    saying why it got none. A "dropped" line gives each range taken out of the list, without a node of its own, as its
    free registers have all gone to ranges coloured since."""
    fmt_colour = c.string("C2LOG:\tcolour %s\n")
    fmt_node = c.string("C2LOG:\tnode class=%d id=%d")
    fmt_name = c.string(" %s")
    fmt_tv = c.string(" tv%d")
    fmt_numbers = c.string(" prio=%d order=%d weight=%d free:")
    fmt_prefer = c.string(" prefer:")
    fmt_preference = c.string(" %s:%d")
    fmt_score = c.string(" %s=%d")
    fmt_pick = c.string("C2LOG:\tpick id=%d")
    fmt_chosen = c.string(" -> %s\n")
    fmt_memory = c.string("C2LOG:\tmemory id=%d\n")
    fmt_none = c.string("C2LOG:\tnone id=%d\n")
    fmt_later = c.string("C2LOG:\tlater id=%d\n")
    fmt_dropped = c.string("C2LOG:\tdropped id=%d")
    fmt_dropped_numbers = c.string(" prio=%d order=%d weight=%d\n")
    newline = c.string("\n")
    while c.here() & 3:
        c.raw(0)

    def log(fmt, arguments):
        c.raw(0x68); c.abs(fmt)                 # push fmt
        c.call(LOG)
        c.raw(0x83, 0xc4, 4 * arguments + 4)    # add esp, ...

    # eax = a live range: prints its symbol's name, as the listing does, or tv<n> for one of C2's own temporaries
    site["name"] = c.here()
    c.raw(0x8b, 0x00)                           # mov eax, [eax]        ; its symbol
    c.raw(0x8b, 0x48, 0x08)                     # mov ecx, [eax+8]
    c.raw(0x85, 0xc9)                           # test ecx, ecx
    c.short_jump(0x74, "own")                   # je own
    c.raw(0x8b, 0xc1)                           # mov eax, ecx
    c.label("own")
    c.raw(0x8b, 0x08)                           # mov ecx, [eax]
    c.raw(0x85, 0xc9)                           # test ecx, ecx
    c.short_jump(0x74, "temporary")             # je temporary
    c.raw(0x56)                                 # push esi
    c.raw(0x8b, 0xf1)                           # mov esi, ecx
    c.call(NAME_TEXT)
    c.raw(0x5e)                                 # pop esi
    c.raw(0x50)                                 # push eax
    log(fmt_name, 1)
    c.raw(0xc3)                                 # ret
    c.label("temporary")
    c.raw(0xff, 0x70, 0x1c)                     # push [eax+1Ch]
    log(fmt_tv, 1)
    c.raw(0xc3)                                 # ret

    # esi = a live range, ebx = 0 for the names of its free registers, 1 for their scores, in the class's order
    site["registers"] = c.here()
    c.raw(0xa1); c.abs(CLASS)                   # mov eax, [class]
    c.raw(0x8b, 0x3c, 0x85); c.abs(CLASS_ORDER) # mov edi, [order + eax*4]
    c.raw(0x85, 0xff)                           # test edi, edi
    c.short_jump(0x74, "registers_end")         # je
    c.label("register")
    c.raw(0x8b, 0x17)                           # mov edx, [edi]
    c.raw(0x85, 0xd2)                           # test edx, edx
    c.short_jump(0x74, "registers_end")         # je
    c.raw(0x8b, 0x46, 0x20)                     # mov eax, [esi+20h]    ; the free set, a sorted list of 32-bit words
    c.raw(0x8b, 0x00)                           # mov eax, [eax]
    c.raw(0x8b, 0xca)                           # mov ecx, edx
    c.raw(0x83, 0xe1, 0xe0)                     # and ecx, -32
    c.label("word")
    c.raw(0x85, 0xc0)                           # test eax, eax
    c.short_jump(0x74, "next_register")         # je
    c.raw(0x39, 0x08)                           # cmp [eax], ecx
    c.short_jump(0x74, "found")                 # je
    c.short_jump(0x77, "next_register")         # ja
    c.raw(0x8b, 0x40, 0x04)                     # mov eax, [eax+4]
    c.short_jump(0xeb, "word")                  # jmp
    c.label("found")
    c.raw(0x8b, 0x40, 0x08)                     # mov eax, [eax+8]
    c.raw(0x8b, 0xca)                           # mov ecx, edx
    c.raw(0x83, 0xe1, 0x1f)                     # and ecx, 31
    c.raw(0x0f, 0xa3, 0xc8)                     # bt eax, ecx
    c.short_jump(0x73, "next_register")         # jnc
    c.raw(0x85, 0xdb)                           # test ebx, ebx
    c.short_jump(0x74, "plain")                 # je
    c.raw(0xff, 0x34, 0x95); c.abs(REG_SCORE)   # push [score + edx*4]
    c.raw(0xff, 0x34, 0x95); c.abs(REG_NAME)    # push [name + edx*4]
    log(fmt_score, 2)
    c.short_jump(0xeb, "next_register")
    c.label("plain")
    c.raw(0xff, 0x34, 0x95); c.abs(REG_NAME)    # push [name + edx*4]
    log(fmt_name, 1)
    c.label("next_register")
    c.raw(0x83, 0xc7, 0x04)                     # add edi, 4
    c.short_jump(0xeb, "register")
    c.label("registers_end")
    c.raw(0xc3)                                 # ret

    site["colour"] = c.here()
    c.raw(0x60)                                 # pushad
    c.raw(0x83, 0x3d); c.abs(FILE); c.raw(0x00) # cmp [file], 0
    c.short_jump(0x74, "no_colour")             # je
    c.raw(0x6a, 0x00)                           # push 0
    c.raw(0x8b, 0x45, 0x00)                     # mov eax, [ebp]        ; the function's symbol
    c.call(SYM_NAME)
    c.raw(0x50)                                 # push eax
    log(fmt_colour, 1)
    c.label("no_colour")
    c.raw(0x61)                                 # popad
    c.raw(0xa1); c.abs(0x1086cb68)              # what was here: mov eax, [1086cb68h]
    c.jmp(COLOUR_START + 5)

    site["node"] = c.here()
    c.raw(0x60)                                 # pushad
    c.raw(0x83, 0x3d); c.abs(FILE); c.raw(0x00) # cmp [file], 0
    c.je(0)                                     # je no_node, placed below
    no_node = len(c.b)
    c.raw(0x8b, 0x44, 0x24, 0x3c)               # mov eax, [esp+3Ch]    ; the class: its slot 1Ch, past pushad
    c.raw(0xa3); c.abs(CLASS)                   # mov [class], eax
    c.raw(0xff, 0x75, 0x1c)                     # push [ebp+1Ch]        ; the live range's number
    c.raw(0x50)                                 # push eax
    log(fmt_node, 2)
    c.raw(0x8b, 0xc5)                           # mov eax, ebp
    c.call(site["name"])
    c.raw(0x8b, 0x6c, 0x24, 0x08)               # mov ebp, [esp+8]      ; pushad's, in case that changed it
    c.raw(0xff, 0x75, 0x40)                     # push [ebp+40h]        ; weight
    c.raw(0xff, 0x75, 0x44)                     # push [ebp+44h]        ; order, which breaks a tie in priority
    c.raw(0xff, 0x75, 0x0c)                     # push [ebp+0Ch]        ; priority
    log(fmt_numbers, 3)
    c.raw(0x8b, 0xf5)                           # mov esi, ebp
    c.raw(0x33, 0xdb)                           # xor ebx, ebx
    c.call(site["registers"])
    c.raw(0x8b, 0x75, 0x38)                     # mov esi, [ebp+38h]    ; the registers it would like, and how much
    c.raw(0x85, 0xf6)                           # test esi, esi
    c.short_jump(0x74, "no_preference")         # je
    log(fmt_prefer, 0)
    c.label("preference")
    c.raw(0xff, 0x76, 0x08)                     # push [esi+8]
    c.raw(0x8b, 0x46, 0x04)                     # mov eax, [esi+4]      ; a register symbol
    c.raw(0x8b, 0x40, 0x1c)                     # mov eax, [eax+1Ch]    ; its number
    c.raw(0xff, 0x34, 0x85); c.abs(REG_NAME)    # push [name + eax*4]
    log(fmt_preference, 2)
    c.raw(0x8b, 0x36)                           # mov esi, [esi]
    c.raw(0x85, 0xf6)                           # test esi, esi
    c.short_jump(0x75, "preference")            # jne
    c.label("no_preference")
    log(newline, 0)
    struct.pack_into("<i", c.b, no_node - 4, len(c.b) - no_node)
    c.raw(0x61)                                 # popad
    c.raw(0x8b, 0x45, 0x40)                     # what was here: mov eax, [ebp+40h]
    c.raw(0x3b, 0xc7)                           # cmp eax, edi
    c.jmp(COLOUR_NODE + 5)

    site["pick"] = c.here()
    c.raw(0x60)                                 # pushad
    c.raw(0x83, 0x3d); c.abs(FILE); c.raw(0x00) # cmp [file], 0
    c.short_jump(0x74, "no_pick")               # je
    c.raw(0x8b, 0x74, 0x24, 0x40)               # mov esi, [esp+40h]    ; the live range: its slot 20h, past pushad
    c.raw(0xff, 0x76, 0x1c)                     # push [esi+1Ch]
    log(fmt_pick, 1)
    c.raw(0xbb, 1, 0, 0, 0)                     # mov ebx, 1
    c.call(site["registers"])
    c.raw(0x8b, 0x44, 0x24, 0x10)               # mov eax, [esp+10h]    ; the register chosen, pushad's ebx
    c.raw(0xff, 0x34, 0x85); c.abs(REG_NAME)    # push [name + eax*4]
    log(fmt_chosen, 1)
    c.label("no_pick")
    c.raw(0x61)                                 # popad
    c.raw(0x8b, 0x44, 0x24, 0x20)               # what was here: mov eax, [esp+20h]
    c.raw(0x8b, 0x50, 0x20)                     # mov edx, [eax+20h]
    c.jmp(COLOUR_PICK + 7)

    def outcome(name, fmt):
        site[name] = c.here()
        c.raw(0x60)                             # pushad
        c.raw(0x83, 0x3d); c.abs(FILE); c.raw(0x00)
        c.short_jump(0x74, "no_" + name)        # je
        c.raw(0xff, 0x75, 0x1c)                 # push [ebp+1Ch]
        log(fmt, 1)
        c.label("no_" + name)
        c.raw(0x61)                             # popad

    outcome("memory", fmt_memory)
    c.raw(0x8b, 0x44, 0x24, 0x24)               # what was here: mov eax, [esp+24h]
    c.raw(0x53)                                 # push ebx
    c.jmp(COLOUR_MEMORY + 5)
    outcome("none", fmt_none)
    c.raw(0x8b, 0xc3)                           # what was here: mov eax, ebx
    c.raw(0x8b, 0xcd)                           # mov ecx, ebp
    c.call(NO_FREE)
    c.jmp(COLOUR_NONE + 9)
    outcome("later", fmt_later)
    c.raw(0x8b, 0x3d); c.abs(0x1086e3c0)        # what was here: mov edi, [1086e3c0h]
    c.jmp(COLOUR_LATER + 6)

    # ecx = a live range still in the list, after a pick handed back ranges to spill: if its free registers have all
    # been taken (2 in its byte +5), C2 unlinks it and spills it, a constant going back to immediates
    site["dropped"] = c.here()
    c.raw(0x60)                                 # pushad
    c.raw(0xf6, 0x41, 0x05, 0x02)               # test byte ptr [ecx+5], 2
    c.short_jump(0x74, "no_dropped")            # je
    c.raw(0x83, 0x3d); c.abs(FILE); c.raw(0x00) # cmp [file], 0
    c.short_jump(0x74, "no_dropped")            # je
    c.raw(0xff, 0x71, 0x1c)                     # push [ecx+1Ch]        ; the live range's number
    log(fmt_dropped, 1)
    c.raw(0x8b, 0x44, 0x24, 0x18)               # mov eax, [esp+18h]    ; pushad's ecx
    c.call(site["name"])
    c.raw(0x8b, 0x4c, 0x24, 0x18)               # mov ecx, [esp+18h]
    c.raw(0xff, 0x71, 0x40)                     # push [ecx+40h]        ; weight
    c.raw(0xff, 0x71, 0x44)                     # push [ecx+44h]        ; order
    c.raw(0xff, 0x71, 0x0c)                     # push [ecx+0Ch]        ; priority
    log(fmt_dropped_numbers, 3)
    c.label("no_dropped")
    c.raw(0x61)                                 # popad
    c.raw(0xf6, 0x41, 0x05, 0x02)               # what was here: test byte ptr [ecx+5], 2
    c.raw(0x8b, 0x41, 0x14)                     # mov eax, [ecx+14h]    ; the next, and the jne after it reads the test
    c.jmp(COLOUR_DROPPED + 7)


# ---- the x87 stack and the scheduler (lgx87) ----------------------------------------------------------------------------
# These hooks have a section of their own, .c2x87, added after the image's last, so they don't need room in the .text cave.
# Each prints with the cave's LOG, and does nothing without a log.
OPCODES = 584               # machine opcodes, which the listing can print; above them are the IL's
LIST_FILE = 0x108707dc      # the listing's FILE*, which its printf (107fba7d) writes to
LIST_SEGMENT = 0x108707e0   # the segment it last wrote: unless it's SEGMENT, the listing starts another
SEGMENT = 0x10870cfc
LIST_COLUMN = 0x1086c674    # the listing's column, for its tabs
LIST_INSTRUCTION = 0x10814955   # eax = a machine instruction, one stack argument: prints it as the listing does
# the x87 stack's allocator (107a4e49, in P2\color.c), which the register allocator calls for the floating-point live
# ranges: they're sorted by priority as the integer ones are (107a4c62), those whose weight isn't positive are left in
# memory (107a425e), and the rest are taken off one at a time and kept on the x87 stack if 107a6041 says they can be,
# or else spilled, and the allocator starts again
X87_CALL = 0x107234e9       # the call, ebp = the function
X87 = 0x107a4e49
X87_MEMORY = 0x107a4296     # esi = a live range left in memory, its weight not being positive
X87_MEMORY_SAME = 0x107a4251    # where the cmp/je there goes
X87_MEMORY_NEXT = 0x107a429c
X87_STACK = 0x107a4ef2      # eax = 107a6041's verdict on the live range edi, nonzero to keep it on the stack
X87_SPILL = 0x107a51bf      # where a zero verdict goes
X87_KEEP = 0x107a4efa


class NearCode(Code):
    """Code whose jumps to labels are all near ones: short_jump's jmp and jcc become their rel32 forms"""

    def __init__(self, va):
        super().__init__(va)
        self.near = []

    def short_jump(self, op, label):
        self.near_jump(0xe9 if op == 0xeb else op + 0x10, label)

    def near_jump(self, op, label):
        self.raw(*((op,) if op == 0xe9 else (0x0f, op)), 0, 0, 0, 0)
        self.near.append((len(self.b), label))

    def finish(self):
        super().finish()
        for at, label in self.near:
            struct.pack_into("<i", self.b, at - 4, self.labels[label] - at)


def x87_sched(c, site, name):
    """The x87 stack's allocator and the scheduler: name is the cave's, which prints a live range's name"""
    newline = c.string("\n")
    while c.here() & 15:
        c.raw(0)

    def log(fmt, arguments):
        c.raw(0x68); c.abs(fmt)                 # push fmt
        c.call(LOG)
        c.raw(0x83, 0xc4, 4 * arguments + 4)    # add esp, ...

    def start(skip):
        c.raw(0x60)                             # pushad
        c.raw(0x83, 0x3d); c.abs(FILE); c.raw(0x00) # cmp [file], 0
        c.short_jump(0x74, skip)                # je skip

    # edi = a machine instruction: prints it as the listing would, and a newline, by lending the listing the log's FILE
    site["print"] = c.here()
    c.raw(0xff, 0x35); c.abs(LIST_FILE)         # push [list file]
    c.raw(0xff, 0x35); c.abs(LIST_SEGMENT)      # push [its segment]
    c.raw(0xff, 0x35); c.abs(LIST_COLUMN)       # push [its column]
    c.raw(0xa1); c.abs(FILE)                    # mov eax, [file]
    c.raw(0xa3); c.abs(LIST_FILE)               # mov [list file], eax
    c.raw(0xa1); c.abs(SEGMENT)                 # mov eax, [segment]
    c.raw(0xa3); c.abs(LIST_SEGMENT)            # mov [its segment], eax
    c.raw(0xc7, 0x05); c.abs(LIST_COLUMN); c.raw(0, 0, 0, 0)    # mov [column], 0
    c.raw(0x8b, 0xc7)                           # mov eax, edi
    c.raw(0x6a, 0x00)                           # push 0
    c.call(LIST_INSTRUCTION)
    log(newline, 0)
    c.raw(0x8f, 0x05); c.abs(LIST_COLUMN)       # pop [column]
    c.raw(0x8f, 0x05); c.abs(LIST_SEGMENT)      # pop [segment]
    c.raw(0x8f, 0x05); c.abs(LIST_FILE)         # pop [list file]
    c.raw(0xc3)                                 # ret

    x87(c, site, name, log, start, newline)
    sched(c, site, log, start, newline)


def x87(c, site, name, log, start, newline):
    fmt_colour = c.string("C2LOG:\tx87 colour %s\n")
    fmt_memory = c.string("C2LOG:\tx87 memory id=%d")
    fmt_weight = c.string(" weight=%d\n")
    fmt_node = c.string("C2LOG:\tx87 node id=%d")
    fmt_numbers = c.string(" prio=%d order=%d weight=%d")
    fmt_stack = c.string(" -> stack\n")
    fmt_spill = c.string(" -> spill\n")

    site["x87"] = c.here()
    start("no_x87")
    c.raw(0x6a, 0x00)                           # push 0
    c.raw(0x8b, 0x45, 0x00)                     # mov eax, [ebp]        ; the function's symbol
    c.call(SYM_NAME)
    c.raw(0x50)                                 # push eax
    log(fmt_colour, 1)
    c.label("no_x87")
    c.raw(0x61)                                 # popad
    c.jmp(X87)

    site["x87_memory"] = c.here()
    start("no_x87_memory")
    c.raw(0xff, 0x76, 0x1c)                     # push [esi+1Ch]        ; the live range's number
    log(fmt_memory, 1)
    c.raw(0x8b, 0xc6)                           # mov eax, esi
    c.call(name)
    c.raw(0x8b, 0x74, 0x24, 0x04)               # mov esi, [esp+4]      ; pushad's, in case that changed it
    c.raw(0xff, 0x76, 0x40)                     # push [esi+40h]        ; weight
    log(fmt_weight, 1)
    c.label("no_x87_memory")
    c.raw(0x61)                                 # popad
    c.raw(0x3b, 0x74, 0x24, 0x30)               # what was here: cmp esi, [esp+30h]
    c.raw(0x0f, 0x84); c.rel(X87_MEMORY_SAME)   # je
    c.jmp(X87_MEMORY_NEXT)

    site["x87_stack"] = c.here()
    start("no_x87_stack")
    c.raw(0xff, 0x77, 0x1c)                     # push [edi+1Ch]
    log(fmt_node, 1)
    c.raw(0x8b, 0xc7)                           # mov eax, edi
    c.call(name)
    c.raw(0x8b, 0x3c, 0x24)                     # mov edi, [esp]        ; pushad's
    c.raw(0xff, 0x77, 0x40)                     # push [edi+40h]        ; weight
    c.raw(0xff, 0x77, 0x44)                     # push [edi+44h]        ; order
    c.raw(0xff, 0x77, 0x0c)                     # push [edi+0Ch]        ; priority
    log(fmt_numbers, 3)
    c.raw(0x83, 0x7c, 0x24, 0x1c, 0x00)         # cmp dword ptr [esp+1Ch], 0   ; pushad's eax, the verdict
    c.short_jump(0x74, "x87_spill")
    log(fmt_stack, 0)
    c.short_jump(0xeb, "no_x87_stack")
    c.label("x87_spill")
    log(fmt_spill, 0)
    c.label("no_x87_stack")
    c.raw(0x61)                                 # popad
    c.raw(0x85, 0xc0)                           # what was here: test eax, eax
    c.raw(0x0f, 0x84); c.rel(X87_SPILL)         # je
    c.jmp(X87_KEEP)


# the scheduler (10760964): per region of a block (1075f2df), 10750f38 builds a dependence graph, 1075f8e0 gives each node
# a priority from its features and a weight table chosen by the target CPU, and 1075f614 issues the nodes cycle by cycle,
# 1075f7be taking them off a ready list sorted by priority, a tie going to the one first in the block
SCHED_CALL = 0x10761317     # the scheduler's call, edi = the function
SCHED = 0x10760964
SCHED_REGION_CALL = 0x1076091a  # the call that issues a region's nodes, eax = the region: its first node and its end
SCHED_ISSUE = 0x1075f614
SCHED_PICK_CALL = 0x1075f6be    # the call that picks the nodes issued in a cycle, one stack argument, the cycle
SCHED_PICK = 0x1075f7be
SCHED_PICKED = 0x108957e0   # the nodes it picked, as many as it returns
SCHED_READY = 0x108957f8    # the ready list, linked through a node's +10h, sorted by priority
SCHED_END = 0x108957d8      # the region's end, which ends the ready list too
SCHED_CYCLE = 0x108957cc
SCHED_WEIGHTS = 0x10895660  # the shifts for each feature of the priority, seven signed words
SCHED_WIDTH = 0x1089566c    # how many it issues in a cycle, a word
# a node: +0 the next, +0Ch its successors (an edge: +0 the next, +0Ch the node, word +14h the latency), +1Ch the
# instruction, word +22h its successors' count, +28h the priority, +2Ch the priority now, +30h the cycle it's ready in,
# word +34h its height (the longest path to the region's end), word +36h its place in the block, byte +3Ch flags


def sched(c, site, log, start, newline):
    fmt_function = c.string("C2LOG:\tsched %s\n")
    fmt_region = c.string("C2LOG:\tsched region weights=%d,%d,%d,%d,%d,%d,%d width=%d\n")
    fmt_node = c.string("C2LOG:\tsched node n=%d prio=%d height=%d succs=%d flags=%x")
    fmt_succ_head = c.string(" succ:")
    fmt_pair = c.string(" %d/%d")
    fmt_number = c.string(" #%d\n")
    fmt_cycle = c.string("C2LOG:\tsched cycle=%d ready:")
    fmt_ready = c.string(" %d/%d@%d")
    fmt_picked_head = c.string(" ->")
    fmt_picked = c.string(" %d")

    # the function being scheduled
    site["sched"] = c.here()
    c.raw(0x60)                                 # pushad
    c.raw(0x83, 0x3d); c.abs(FILE); c.raw(0x00) # cmp [file], 0
    c.short_jump(0x74, "no_sched")
    c.raw(0x6a, 0x00)                           # push 0
    c.raw(0x8b, 0x07)                           # mov eax, [edi]        ; the function's symbol
    c.call(SYM_NAME)
    c.raw(0x50)                                 # push eax
    log(fmt_function, 1)
    c.label("no_sched")
    c.raw(0x61)                                 # popad
    c.jmp(SCHED)

    # a region's nodes, with their priorities, before they're issued
    site["sched_region"] = c.here()
    c.raw(0x60)                                 # pushad
    c.raw(0x83, 0x3d); c.abs(FILE); c.raw(0x00) # cmp [file], 0
    c.short_jump(0x74, "no_region")
    c.raw(0x8b, 0xd8)                           # mov ebx, eax          ; the region
    c.raw(0x0f, 0xbf, 0x05); c.abs(SCHED_WIDTH) # movsx eax, word ptr [width]
    c.raw(0x50)                                 # push eax
    c.raw(0x8b, 0x0d); c.abs(SCHED_WEIGHTS)     # mov ecx, [weights]
    for i in reversed(range(7)):
        c.raw(0x0f, 0xbf, 0x41, 2 * i)          # movsx eax, word ptr [ecx+2*i]
        c.raw(0x50)                             # push eax
    log(fmt_region, 8)
    c.raw(0x8b, 0x33)                           # mov esi, [ebx]        ; the first node
    c.label("node")
    c.raw(0x85, 0xf6)                           # test esi, esi
    c.short_jump(0x74, "no_region")
    c.raw(0x3b, 0x73, 0x04)                     # cmp esi, [ebx+4]
    c.short_jump(0x74, "no_region")
    c.raw(0x0f, 0xb6, 0x46, 0x3c)               # movzx eax, byte ptr [esi+3Ch]   ; flags
    c.raw(0x50)                                 # push eax
    c.raw(0x0f, 0xb7, 0x46, 0x22)               # movzx eax, word ptr [esi+22h]   ; successors
    c.raw(0x50)                                 # push eax
    c.raw(0x0f, 0xb7, 0x46, 0x34)               # movzx eax, word ptr [esi+34h]   ; height
    c.raw(0x50)                                 # push eax
    c.raw(0xff, 0x76, 0x28)                     # push [esi+28h]                  ; priority
    c.raw(0x0f, 0xb7, 0x46, 0x36)               # movzx eax, word ptr [esi+36h]   ; place
    c.raw(0x50)                                 # push eax
    log(fmt_node, 5)
    c.raw(0x8b, 0x7e, 0x0c)                     # mov edi, [esi+0Ch]    ; its successors
    c.raw(0x85, 0xff)                           # test edi, edi
    c.short_jump(0x74, "no_successor")
    log(fmt_succ_head, 0)
    c.label("successor")
    c.raw(0x0f, 0xb7, 0x47, 0x14)               # movzx eax, word ptr [edi+14h]   ; latency
    c.raw(0x50)                                 # push eax
    c.raw(0x8b, 0x47, 0x0c)                     # mov eax, [edi+0Ch]
    c.raw(0x0f, 0xb7, 0x40, 0x36)               # movzx eax, word ptr [eax+36h]   ; its place
    c.raw(0x50)                                 # push eax
    log(fmt_pair, 2)
    c.raw(0x8b, 0x3f)                           # mov edi, [edi]
    c.raw(0x85, 0xff)                           # test edi, edi
    c.short_jump(0x75, "successor")
    c.label("no_successor")
    c.raw(0x8b, 0x7e, 0x1c)                     # mov edi, [esi+1Ch]    ; the instruction
    c.raw(0x85, 0xff)                           # test edi, edi
    c.short_jump(0x74, "no_instruction")
    c.raw(0x8b, 0x47, 0x04)                     # mov eax, [edi+4]
    c.raw(0x3d); c.raw(*struct.pack("<I", OPCODES))  # cmp eax, OPCODES
    c.short_jump(0x73, "opcode")
    c.call(site["print"])
    c.short_jump(0xeb, "next_node")
    c.label("opcode")
    c.raw(0x50)                                 # push eax
    log(fmt_number, 1)
    c.short_jump(0xeb, "next_node")
    c.label("no_instruction")
    log(newline, 0)
    c.label("next_node")
    c.raw(0x8b, 0x36)                           # mov esi, [esi]
    c.short_jump(0xeb, "node")
    c.label("no_region")
    c.raw(0x61)                                 # popad
    c.jmp(SCHED_ISSUE)

    # a cycle: the ready list, by priority, and the nodes picked from it
    site["sched_pick"] = c.here()
    c.raw(0x60)                                 # pushad
    c.raw(0x83, 0x3d); c.abs(FILE); c.raw(0x00) # cmp [file], 0
    c.short_jump(0x74, "no_ready")
    c.raw(0xff, 0x35); c.abs(SCHED_CYCLE)       # push [cycle]
    log(fmt_cycle, 1)
    c.raw(0x8b, 0x35); c.abs(SCHED_READY)       # mov esi, [ready]
    c.label("ready")
    c.raw(0x85, 0xf6)                           # test esi, esi
    c.short_jump(0x74, "no_ready")
    c.raw(0x3b, 0x35); c.abs(SCHED_END)         # cmp esi, [end]
    c.short_jump(0x74, "no_ready")
    c.raw(0xff, 0x76, 0x30)                     # push [esi+30h]        ; the cycle it's ready in
    c.raw(0xff, 0x76, 0x2c)                     # push [esi+2Ch]        ; its priority now
    c.raw(0x0f, 0xb7, 0x46, 0x36)               # movzx eax, word ptr [esi+36h]
    c.raw(0x50)                                 # push eax
    log(fmt_ready, 3)
    c.raw(0x8b, 0x76, 0x10)                     # mov esi, [esi+10h]
    c.short_jump(0xeb, "ready")
    c.label("no_ready")
    c.raw(0x61)                                 # popad
    c.raw(0xff, 0x74, 0x24, 0x04)               # push [esp+4]          ; the cycle
    c.call(SCHED_PICK)
    c.raw(0x60)                                 # pushad
    c.raw(0x83, 0x3d); c.abs(FILE); c.raw(0x00) # cmp [file], 0
    c.short_jump(0x74, "no_picked")
    c.raw(0x8b, 0xd8)                           # mov ebx, eax          ; how many
    log(fmt_picked_head, 0)
    c.raw(0x33, 0xf6)                           # xor esi, esi
    c.label("picked")
    c.raw(0x3b, 0xf3)                           # cmp esi, ebx
    c.short_jump(0x7d, "picked_end")            # jge
    c.raw(0x8b, 0x04, 0xb5); c.abs(SCHED_PICKED)    # mov eax, [picked + esi*4]
    c.raw(0x0f, 0xb7, 0x40, 0x36)               # movzx eax, word ptr [eax+36h]
    c.raw(0x50)                                 # push eax
    log(fmt_picked, 1)
    c.raw(0x46)                                 # inc esi
    c.short_jump(0xeb, "picked")
    c.label("picked_end")
    log(newline, 0)
    c.label("no_picked")
    c.raw(0x61)                                 # popad
    c.raw(0xc2, 0x04, 0x00)                     # ret 4


def patch_x87_sched(image, cave_site):
    """adds the x87 stack's and the scheduler's hooks, in a section of their own: returns their relocations"""
    size = 0x1000
    va = add_section(image, b".c2x87", size)
    c = NearCode(va)
    site = {}
    x87_sched(c, site, cave_site["name"])
    c.finish()
    if len(c.b) > size:
        sys.exit("the x87 and scheduler hooks don't fit")
    o = image.offset(va)
    image.data[o:o + len(c.b)] = c.b
    for at, target, name in ((X87_CALL, X87, "x87"), (SCHED_CALL, SCHED, "sched"),
                             (SCHED_REGION_CALL, SCHED_ISSUE, "sched_region"), (SCHED_PICK_CALL, SCHED_PICK, "sched_pick")):
        image.jump(at, 0xe8, site[name], b"\xe8" + struct.pack("<i", target - at - 5))
    image.jump(X87_MEMORY, 0xe9, site["x87_memory"], b"\x3b\x74\x24\x30\x74" + bytes([X87_MEMORY_SAME - X87_MEMORY - 6 & 0xff]))
    image.jump(X87_STACK, 0xe9, site["x87_stack"], b"\x85\xc0\x0f\x84" + struct.pack("<i", X87_SPILL - X87_STACK - 8))
    return c.fix, f"x87 and scheduler hooks {len(c.b):x} bytes at {va:x}"


def add_section(image, name, size):
    """a section for code and data after the image's last, as big as size; returns its address"""
    data = image.data
    headers = image.sections()
    new = headers[-1] + 40
    if any(data[new:new + 40]) or new + 40 > struct.unpack_from("<I", data, image.optional + 60)[0]:
        sys.exit("no room for a section header")
    image_size = struct.unpack_from("<I", data, image.optional + 56)[0]
    file_align = struct.unpack_from("<I", data, image.optional + 36)[0]
    raw = -(-len(data) // file_align) * file_align
    data.extend(bytes(raw + size - len(data)))
    data[new:new + 40] = struct.pack("<8sIIIIIIHHI", name, size, image_size, size, raw, 0, 0, 0, 0, 0xe0000020)
    struct.pack_into("<H", data, image.pe + 6, len(headers) + 1)
    struct.pack_into("<I", data, image.optional + 56, image_size + size)
    return image.base + image_size


# VC6's C2.DLL (13.00.9044, which says 12.00.9044 in its banner), RenderWare's: the same back end two years earlier, with
# the same live range and temporary layouts, at other addresses. It has no -Fg and no PGO log, so the log's path comes in
# its -db option (cl: /d2db<file>), which it parses and never reads, and the hooks print with a vfprintf of their own.
# Its .text has no room, so they go in a section added at the end.
VC6_SHA256 = "6c8e3988a5ccd69a9f9829b5c7512848d71c018b8d24be3928d7b00b5f79f231"
VC6_SECTION = 0x107d6000     # the added section, at the old end of the image
VC6_SECTION_SIZE = 0x2000
VC6_FILE = VC6_SECTION + VC6_SECTION_SIZE - 0x10    # FILE* of the log
VC6_CLASS = VC6_FILE + 4     # the class being coloured
VC6_PATH = 0x107c4824        # -db option value
VC6_FOPEN = 0x107b2068       # IAT
VC6_FFLUSH = 0x107b2094      # IAT
VC6_VFPRINTF = 0x107b20d0    # IAT
VC6_SYM_NAME = 0x1071add9    # ecx = a front end symbol, returns its name, undecorated
VC6_NAME_TEXT = 0x1071af13   # ecx = a front end symbol, returns its text as the listing shows it
VC6_IN_SET = 0x10703306      # ecx = a bit set, edx = a bit: eax nonzero if it's in it
# the constant and address temporaries (P2's 1072e93b makes them, 64 buckets at 107ad868): the call that lets the unused
# ones go, esi = the function, and its loop, esi = one, ebp = its bucket times 4
VC6_CONSTANTS_CALL = 0x1071bf48
VC6_CONSTANTS_RELEASE = 0x1073053e
VC6_CONSTANT_LOOP = 0x10730586
# the register allocator, 1073122d, for each of four classes 3 down to 0; its list sorted by priority is at 107ac5b4
# (10708a6e inserts), and 10709937 gives a live range the register with the lowest score
VC6_COLOUR_START = 0x10731257   # ebp = the function, once there's something to colour
VC6_COLOUR_NODE = 0x107314f7    # esi = the live range just taken off the sorted list, edi = its class
VC6_COLOUR_PICK = 0x10709a8e    # edi = the register chosen, ebp = the live range, ebx = its class
VC6_COLOUR_MEMORY = 0x107314c0  # esi = a live range left in memory
VC6_COLOUR_NONE = 0x107739e9    # esi = a live range with no register free
VC6_COLOUR_LATER = 0x107739d2   # esi = a live range put back in the list
VC6_NO_FREE = 0x107739f7        # what VC6_COLOUR_NONE calls
VC6_NEXT_NODE = 0x107314ca      # where it returns to
VC6_LIST = 0x107ac5b4           # the sorted list
VC6_CLASS_ORDER = 0x107b690c    # per class, the registers it can have, zero-ended, in the order ties go
VC6_REG_SCORE = 0x107ac480      # the score of each register for the live range being given one
VC6_REG_NAME = 0x107bbce8       # the name of each register
# where 10707a0b works out the priorities, block by block: a block's weight is 2 to the power of its loop depth times
# the number of live ranges it refers to, and each live range gains its references there times that, or loses it
VC6_BLOCK = 0x10707b6e          # esi = the number of live ranges, [esp+24h] = 2 to the power of the loop depth
VC6_USES = 0x10708374           # eax = a live range referred to in the block, [eax+18h] = how many times
VC6_USES_AGAIN = 0x10708393     # the same, in the loop over all of them
VC6_LIVE = 0x107083bd           # eax = a live range live through the block, unreferred to
VC6_LIVE_NEXT = 0x107083aa      # the loop it goes back to
# the inliner (P2\inline.c). 10740f87 gives each function a budget, twice its size (the word at +62h of its symbol, which
# the front end worked out and C2 reads from the IL), at least 1000 and at most 35000, and 107388f3 walks its calls in
# order: 107389ac lists the ones that can be expanded at all, 1075cc65 takes each, 1075cdd1 is the verdict and 1075ceda
# charges the budget and walks the callee's copy with what's left divided by the calls still to come
VC6_INLINE_START = 0x10740fba   # mov ecx, esi; call VC6_INLINE_PREPARE: esi = the function, edi = its budget
VC6_INLINE_PREPARE = 0x10741057
VC6_INLINE_VERDICT = 0x1075ccb7 # eax = the verdict, edi = the call, esi = the function it's in, ebp = where the budget is
VC6_INLINE_REFUSED = 0x1075cd30 # where a zero verdict goes
VC6_INLINE_DONE = 0x1073899c    # eax = whether the call was expanded, ebx = the callee, [esp+1Ch] = the budget left
VC6_INLINE_NOT = 0x1073895b     # where it goes if not
VC6_INLINE_TOTAL = 0x107ae364   # the function's size with what's been expanded into it so far
VC6_CALLEE = 0x107413c2         # ecx = a call: returns the symbol it calls


def build_vc6(cave):
    c = Code(cave)
    site = {}

    mode_a = c.string("a")
    fmt_constants = c.string("C2LOG:\tconstants %s\n")
    fmt_constant = c.string("C2LOG:\tconstant bucket=%d id=%d refs=%d kind=%d key=%d %s\n")
    fmt_colour = c.string("C2LOG:\tcolour %s\n")
    fmt_node = c.string("C2LOG:\tnode class=%d id=%d")
    fmt_name = c.string(" %s")
    fmt_tv = c.string(" tv%d")
    fmt_numbers = c.string(" prio=%d order=%d weight=%d free:")
    fmt_prefer = c.string(" prefer:")
    fmt_preference = c.string(" %s:%d")
    fmt_score = c.string(" %s=%d")
    fmt_pick = c.string("C2LOG:\tpick id=%d")
    fmt_chosen = c.string(" -> %s\n")
    fmt_memory = c.string("C2LOG:\tmemory id=%d\n")
    fmt_none = c.string("C2LOG:\tnone id=%d\n")
    fmt_later = c.string("C2LOG:\tlater id=%d\n")
    fmt_block = c.string("C2LOG:\tblock ranges=%d loop=%d weight=%d\n")
    fmt_uses = c.string("C2LOG:\tuses id=%d")
    fmt_refs = c.string(" refs=%d\n")
    fmt_live = c.string("C2LOG:\tlive id=%d")
    fmt_inline = c.string("C2LOG:\tinline %s size=%d budget=%d\n")
    fmt_caller = c.string("C2LOG:\tcaller %s")
    fmt_verdict = c.string(" callee %s go=%d size=%d budget=%d depth=%d maxdepth=%d left=%d total=%d flags68=%x\n")
    fmt_inlined = c.string("C2LOG:\tcall %s inlined=%d budget=%d total=%d\n")
    empty = c.string("")
    newline = c.string("\n")
    while c.here() & 15:
        c.raw(0)

    # eax = the log, opened on first use if -db gave one, or 0
    site["opened"] = c.here()
    c.raw(0xa1); c.abs(VC6_FILE)                # mov eax, [file]
    c.raw(0x85, 0xc0)                           # test eax, eax
    c.short_jump(0x75, "opened")                # jne opened
    c.raw(0xa1); c.abs(VC6_PATH)                # mov eax, [path]
    c.raw(0x85, 0xc0)                           # test eax, eax
    c.short_jump(0x74, "opened")                # je opened
    c.raw(0x68); c.abs(mode_a)                  # push "a"
    c.raw(0x50)                                 # push eax
    c.raw(0xff, 0x15); c.abs(VC6_FOPEN)         # call [fopen]
    c.raw(0x83, 0xc4, 0x08)                     # add esp, 8
    c.raw(0xa3); c.abs(VC6_FILE)                # mov [file], eax
    c.raw(0x85, 0xc0)                           # test eax, eax
    c.short_jump(0x75, "opened")                # jne opened
    c.raw(0xa3); c.abs(VC6_PATH)                # mov [path], eax    ; don't try again
    c.label("opened")
    c.raw(0xc3)                                 # ret

    # printf to the log, then flush it: cdecl, does nothing without a log
    site["log"] = c.here()
    c.call(site["opened"])
    c.raw(0x85, 0xc0)                           # test eax, eax
    c.short_jump(0x74, "no_log")                # je
    c.raw(0x8d, 0x4c, 0x24, 0x08)               # lea ecx, [esp+8]      ; the arguments
    c.raw(0x51)                                 # push ecx
    c.raw(0xff, 0x74, 0x24, 0x08)               # push [esp+8]          ; the format
    c.raw(0x50)                                 # push eax
    c.raw(0xff, 0x15); c.abs(VC6_VFPRINTF)      # call [vfprintf]
    c.raw(0x83, 0xc4, 0x0c)                     # add esp, 0Ch
    c.raw(0xff, 0x35); c.abs(VC6_FILE)          # push [file]
    c.raw(0xff, 0x15); c.abs(VC6_FFLUSH)        # call [fflush]
    c.raw(0x59)                                 # pop ecx
    c.label("no_log")
    c.raw(0xc3)                                 # ret

    def log(fmt, arguments):
        c.raw(0x68); c.abs(fmt)                 # push fmt
        c.call(site["log"])
        c.raw(0x83, 0xc4, 4 * arguments + 4)    # add esp, ...

    def start(skip):
        c.raw(0x60)                             # pushad
        c.call(site["opened"])
        c.raw(0x85, 0xc0)                       # test eax, eax
        c.short_jump(0x74, skip)                # je skip

    # the function whose temporaries follow, in place of the call that lets them go
    site["constants"] = c.here()
    start("no_constants")
    c.raw(0x8b, 0x0e)                           # mov ecx, [esi]        ; the function's symbol
    c.call(VC6_SYM_NAME)
    c.raw(0x50)                                 # push eax
    log(fmt_constants, 1)
    c.label("no_constants")
    c.raw(0x61)                                 # popad
    c.jmp(VC6_CONSTANTS_RELEASE)                # which returns past the call

    # one temporary: esi = it, [esi+28h] = the operand it stands for, [esi+30h] = its id and use count
    site["constant"] = c.here()
    start("no_constant")
    c.raw(0x8b, 0x4e, 0x28)                     # mov ecx, [esi+28h]    ; the operand
    c.raw(0x0f, 0xb6, 0x51, 0x08)               # movzx edx, byte ptr [ecx+8]   ; its kind
    c.raw(0x83, 0xfa, 0x07)                     # cmp edx, 7
    c.short_jump(0x75, "symbol")                # jne symbol
    c.raw(0x68); c.abs(empty)                   # push ""
    c.raw(0xff, 0x71, 0x18)                     # push [ecx+18h]        ; the key is the value
    c.short_jump(0xeb, "print")                 # jmp print
    c.label("symbol")
    c.raw(0x8b, 0x41, 0x14)                     # mov eax, [ecx+14h]
    c.raw(0x83, 0xfa, 0x03)                     # cmp edx, 3
    c.short_jump(0x75, "named")                 # jne named
    c.raw(0x8b, 0x40, 0x08)                     # mov eax, [eax+8]
    c.raw(0x8b, 0x00)                           # mov eax, [eax]
    c.label("named")
    c.raw(0x8b, 0xd8)                           # mov ebx, eax          ; which the name call keeps
    c.raw(0x52)                                 # push edx
    c.raw(0x8b, 0xc8)                           # mov ecx, eax
    c.call(VC6_SYM_NAME)
    c.raw(0x5a)                                 # pop edx
    c.raw(0x50)                                 # push eax              ; the name
    c.raw(0xff, 0x73, 0x28)                     # push [ebx+28h]        ; the key is its symbol number
    c.label("print")
    c.raw(0x52)                                 # push edx              ; kind
    c.raw(0x8b, 0x46, 0x30)                     # mov eax, [esi+30h]
    c.raw(0xff, 0x70, 0x14)                     # push [eax+14h]        ; uses
    c.raw(0xff, 0x30)                           # push [eax]            ; id
    c.raw(0x8b, 0xc5)                           # mov eax, ebp
    c.raw(0xc1, 0xe8, 0x02)                     # shr eax, 2
    c.raw(0x50)                                 # push eax              ; the bucket
    log(fmt_constant, 6)
    c.label("no_constant")
    c.raw(0x61)                                 # popad
    c.raw(0x8b, 0x46, 0x30)                     # what was here: mov eax, [esi+30h]
    c.raw(0x39, 0x58, 0x14)                     # cmp [eax+14h], ebx
    c.jmp(VC6_CONSTANT_LOOP + 6)

    # eax = a live range: prints its symbol's name, as the listing does, or tv<n> for one of C2's own temporaries
    site["name"] = c.here()
    c.raw(0x8b, 0x00)                           # mov eax, [eax]        ; its symbol
    c.raw(0x8b, 0x48, 0x08)                     # mov ecx, [eax+8]
    c.raw(0x85, 0xc9)                           # test ecx, ecx
    c.short_jump(0x74, "own")                   # je own
    c.raw(0x8b, 0xc1)                           # mov eax, ecx
    c.label("own")
    c.raw(0x8b, 0x08)                           # mov ecx, [eax]        ; the front end's
    c.raw(0x85, 0xc9)                           # test ecx, ecx
    c.short_jump(0x74, "temporary")             # je temporary
    c.call(VC6_NAME_TEXT)
    c.raw(0x50)                                 # push eax
    log(fmt_name, 1)
    c.raw(0xc3)                                 # ret
    c.label("temporary")
    c.raw(0xff, 0x70, 0x1c)                     # push [eax+1Ch]
    log(fmt_tv, 1)
    c.raw(0xc3)                                 # ret

    # esi = a live range, ebx = 0 for the names of its free registers, 1 for their scores, in the class's order
    site["registers"] = c.here()
    c.raw(0xa1); c.abs(VC6_CLASS)               # mov eax, [class]
    c.raw(0x8b, 0x3c, 0x85); c.abs(VC6_CLASS_ORDER)  # mov edi, [order + eax*4]
    c.raw(0x85, 0xff)                           # test edi, edi
    c.short_jump(0x74, "registers_end")         # je
    c.label("register")
    c.raw(0x8b, 0x17)                           # mov edx, [edi]
    c.raw(0x85, 0xd2)                           # test edx, edx
    c.short_jump(0x74, "registers_end")         # je
    c.raw(0x8b, 0x4e, 0x20)                     # mov ecx, [esi+20h]    ; the free set
    c.call(VC6_IN_SET)
    c.raw(0x85, 0xc0)                           # test eax, eax
    c.short_jump(0x74, "next_register")         # je
    c.raw(0x8b, 0x17)                           # mov edx, [edi]
    c.raw(0x85, 0xdb)                           # test ebx, ebx
    c.short_jump(0x74, "plain")                 # je
    c.raw(0xff, 0x34, 0x95); c.abs(VC6_REG_SCORE)    # push [score + edx*4]
    c.raw(0xff, 0x34, 0x95); c.abs(VC6_REG_NAME)     # push [name + edx*4]
    log(fmt_score, 2)
    c.short_jump(0xeb, "next_register")
    c.label("plain")
    c.raw(0xff, 0x34, 0x95); c.abs(VC6_REG_NAME)     # push [name + edx*4]
    log(fmt_name, 1)
    c.label("next_register")
    c.raw(0x83, 0xc7, 0x04)                     # add edi, 4
    c.short_jump(0xeb, "register")
    c.label("registers_end")
    c.raw(0xc3)                                 # ret

    site["colour"] = c.here()
    start("no_colour")
    c.raw(0x8b, 0x4d, 0x00)                     # mov ecx, [ebp]        ; the function's symbol
    c.call(VC6_SYM_NAME)
    c.raw(0x50)                                 # push eax
    log(fmt_colour, 1)
    c.label("no_colour")
    c.raw(0x61)                                 # popad
    c.raw(0xb9, 0x09, 0x00, 0x00, 0x00)         # what was here: mov ecx, 9
    c.jmp(VC6_COLOUR_START + 5)

    site["node"] = c.here()
    c.raw(0x60)                                 # pushad
    c.call(site["opened"])
    c.raw(0x85, 0xc0)                           # test eax, eax
    c.je(0)                                     # je no_node, placed below
    no_node = len(c.b)
    c.raw(0x89, 0x3d); c.abs(VC6_CLASS)         # mov [class], edi
    c.raw(0xff, 0x76, 0x1c)                     # push [esi+1Ch]        ; the live range's number
    c.raw(0x57)                                 # push edi
    log(fmt_node, 2)
    c.raw(0x8b, 0xc6)                           # mov eax, esi
    c.call(site["name"])
    c.raw(0xff, 0x76, 0x40)                     # push [esi+40h]        ; weight
    c.raw(0xff, 0x76, 0x44)                     # push [esi+44h]        ; order, which breaks a tie in priority
    c.raw(0xff, 0x76, 0x0c)                     # push [esi+0Ch]        ; priority
    log(fmt_numbers, 3)
    c.raw(0x33, 0xdb)                           # xor ebx, ebx
    c.call(site["registers"])
    c.raw(0x8b, 0x7e, 0x38)                     # mov edi, [esi+38h]    ; the registers it would like, and how much
    c.raw(0x85, 0xff)                           # test edi, edi
    c.short_jump(0x74, "no_preference")         # je
    log(fmt_prefer, 0)
    c.label("preference")
    c.raw(0xff, 0x77, 0x08)                     # push [edi+8]
    c.raw(0x8b, 0x47, 0x04)                     # mov eax, [edi+4]      ; a register symbol
    c.raw(0x8b, 0x40, 0x1c)                     # mov eax, [eax+1Ch]    ; its number
    c.raw(0xff, 0x34, 0x85); c.abs(VC6_REG_NAME)     # push [name + eax*4]
    log(fmt_preference, 2)
    c.raw(0x8b, 0x3f)                           # mov edi, [edi]
    c.raw(0x85, 0xff)                           # test edi, edi
    c.short_jump(0x75, "preference")            # jne
    c.label("no_preference")
    log(newline, 0)
    struct.pack_into("<i", c.b, no_node - 4, len(c.b) - no_node)
    c.raw(0x61)                                 # popad
    c.raw(0x8b, 0x46, 0x40)                     # what was here: mov eax, [esi+40h]
    c.raw(0x85, 0xc0)                           # test eax, eax
    c.jmp(VC6_COLOUR_NODE + 5)

    site["pick"] = c.here()
    start("no_pick")
    c.raw(0x89, 0x1d); c.abs(VC6_CLASS)         # mov [class], ebx
    c.raw(0x8b, 0xf5)                           # mov esi, ebp
    c.raw(0xff, 0x76, 0x1c)                     # push [esi+1Ch]
    log(fmt_pick, 1)
    c.raw(0xbb, 1, 0, 0, 0)                     # mov ebx, 1
    c.call(site["registers"])
    c.raw(0x8b, 0x04, 0x24)                     # mov eax, [esp]        ; the register chosen, pushad's edi
    c.raw(0xff, 0x34, 0x85); c.abs(VC6_REG_NAME)     # push [name + eax*4]
    log(fmt_chosen, 1)
    c.label("no_pick")
    c.raw(0x61)                                 # popad
    c.raw(0x8b, 0xcf)                           # what was here: mov ecx, edi
    c.raw(0x6b, 0xc9, 0x58)                     # imul ecx, ecx, 58h
    c.jmp(VC6_COLOUR_PICK + 5)

    def outcome(name, fmt):
        site[name] = c.here()
        start("no_" + name)
        c.raw(0xff, 0x76, 0x1c)                 # push [esi+1Ch]
        log(fmt, 1)
        c.label("no_" + name)
        c.raw(0x61)                             # popad

    outcome("memory", fmt_memory)
    c.raw(0x57)                                 # what was here: push edi
    c.raw(0x8b, 0xd5)                           # mov edx, ebp
    c.raw(0x8b, 0xce)                           # mov ecx, esi
    c.jmp(VC6_COLOUR_MEMORY + 5)
    outcome("none", fmt_none)
    c.raw(0x8b, 0xd7)                           # what was here: mov edx, edi
    c.raw(0x8b, 0xce)                           # mov ecx, esi
    c.call(VC6_NO_FREE)
    c.jmp(VC6_NEXT_NODE)
    outcome("later", fmt_later)
    c.raw(0x8b, 0x15); c.abs(VC6_LIST)          # what was here: mov edx, [list]
    c.jmp(VC6_COLOUR_LATER + 6)

    # a block's weight, before the priorities change by it
    site["block"] = c.here()
    start("no_block")
    c.raw(0x8b, 0x44, 0x24, 0x44)               # mov eax, [esp+44h]    ; 2 ** depth: its slot 24h, past pushad
    c.raw(0x8b, 0xc8)                           # mov ecx, eax
    c.raw(0x0f, 0xaf, 0xce)                     # imul ecx, esi
    c.raw(0x51)                                 # push ecx
    c.raw(0x50)                                 # push eax
    c.raw(0x56)                                 # push esi
    log(fmt_block, 3)
    c.label("no_block")
    c.raw(0x61)                                 # popad
    c.raw(0x0f, 0xaf, 0x74, 0x24, 0x24)         # what was here: imul esi, [esp+24h]
    c.jmp(VC6_BLOCK + 5)

    def change(name, fmt, refs):
        """eax = the live range whose priority changes"""
        site[name] = c.here()
        start("no_" + name)
        c.raw(0x8b, 0x44, 0x24, 0x1c)           # mov eax, [esp+1Ch]    ; pushad's eax
        c.raw(0xff, 0x70, 0x1c)                 # push [eax+1Ch]
        log(fmt, 1)
        c.raw(0x8b, 0x44, 0x24, 0x1c)           # mov eax, [esp+1Ch]
        c.call(site["name"])
        c.raw(0x8b, 0x44, 0x24, 0x1c)           # mov eax, [esp+1Ch]
        if refs:
            c.raw(0xff, 0x70, 0x18)             # push [eax+18h]
            log(fmt_refs, 1)
        else:
            log(newline, 0)
        c.label("no_" + name)
        c.raw(0x61)                             # popad

    change("uses", fmt_uses, True)
    c.raw(0x8b, 0x48, 0x18)                     # what was here: mov ecx, [eax+18h]
    c.raw(0x8b, 0x58, 0x0c)                     # mov ebx, [eax+0Ch]
    c.jmp(VC6_USES + 6)
    change("uses_again", fmt_uses, True)
    c.raw(0x8b, 0x78, 0x0c)                     # what was here: mov edi, [eax+0Ch]
    c.raw(0x80, 0xe1, 0xef)                     # and cl, 0EFh
    c.jmp(VC6_USES_AGAIN + 6)
    change("live", fmt_live, False)
    c.raw(0x29, 0x70, 0x0c)                     # what was here: sub [eax+0Ch], esi
    c.jmp(VC6_LIVE_NEXT)                        # where the jmp after it went

    inline_vc6(c, site, log, start, fmt_inline, fmt_caller, fmt_verdict, fmt_inlined)
    c.finish()
    return c, site


def inline_vc6(c, site, log, start, fmt_inline, fmt_caller, fmt_verdict, fmt_inlined):
    """VC6's inliner: an "inline" line for each function it looks for calls in, with its size and budget, a "caller"
    line for each verdict, with the numbers it compares, and a "call" line once the call has or hasn't been expanded,
    after the lines of the calls in its copy, with the budget that leaves."""
    # the function, in place of the call that prepares it: esi = it, edi = its budget
    site["inline"] = c.here()
    start("no_inline")
    c.raw(0x8b, 0x1e)                           # mov ebx, [esi]        ; its symbol
    c.raw(0x57)                                 # push edi
    c.raw(0x0f, 0xb7, 0x43, 0x62)               # movzx eax, word ptr [ebx+62h]
    c.raw(0x50)                                 # push eax              ; its size
    c.raw(0x8b, 0xcb)                           # mov ecx, ebx
    c.call(VC6_SYM_NAME)
    c.raw(0x50)                                 # push eax
    log(fmt_inline, 3)
    c.label("no_inline")
    c.raw(0x61)                                 # popad
    c.raw(0x8b, 0xce)                           # what was here: mov ecx, esi
    c.call(VC6_INLINE_PREPARE)
    c.jmp(VC6_INLINE_START + 7)

    # the verdict on a call: eax = it, edi = the call, esi = the function it's in, ebp = where the budget is, and
    # 1075cc65's arguments: [esp+14h] the depth, [esp+18h] the call's limit on it, [esp+24h] the calls left
    site["verdict"] = c.here()
    start("no_verdict")
    c.raw(0x8b, 0x4f, 0x04)                     # mov ecx, [edi+4]
    c.call(VC6_CALLEE)
    c.raw(0x8b, 0xd8)                           # mov ebx, eax          ; the callee
    c.raw(0x8b, 0x0e)                           # mov ecx, [esi]        ; the caller's symbol
    c.call(VC6_SYM_NAME)
    c.raw(0x50)                                 # push eax
    log(fmt_caller, 1)
    c.raw(0xff, 0x73, 0x68)                     # push [ebx+68h]        ; the callee's flags
    c.raw(0xff, 0x35); c.abs(VC6_INLINE_TOTAL)  # push [total]
    c.raw(0xff, 0x74, 0x24, 0x4c)               # push [esp+4Ch]        ; left: its slot 24h, past pushad and two
    c.raw(0xff, 0x74, 0x24, 0x44)               # push [esp+44h]        ; the limit: 18h, past pushad and three
    c.raw(0xff, 0x74, 0x24, 0x44)               # push [esp+44h]        ; the depth: 14h, past pushad and four
    c.raw(0xff, 0x75, 0x00)                     # push [ebp]            ; the budget
    c.raw(0x0f, 0xb7, 0x43, 0x62)               # movzx eax, word ptr [ebx+62h]
    c.raw(0x50)                                 # push eax              ; the callee's size
    c.raw(0xff, 0x74, 0x24, 0x38)               # push [esp+38h]        ; the verdict: pushad's eax, past seven
    c.raw(0x8b, 0xcb)                           # mov ecx, ebx
    c.call(VC6_SYM_NAME)
    c.raw(0x50)                                 # push eax
    log(fmt_verdict, 9)
    c.label("no_verdict")
    c.raw(0x61)                                 # popad
    c.raw(0x85, 0xc0)                           # what was here: test eax, eax
    c.je(VC6_INLINE_REFUSED)
    c.raw(0x8b, 0xd6)                           # mov edx, esi
    c.jmp(VC6_INLINE_VERDICT + 6)

    # what became of the call: eax = whether it was expanded, ebx = the callee, [esp+1Ch] = the budget left
    site["inlined"] = c.here()
    start("no_inlined")
    c.raw(0xff, 0x35); c.abs(VC6_INLINE_TOTAL)  # push [total]
    c.raw(0xff, 0x74, 0x24, 0x40)               # push [esp+40h]        ; the budget: its slot 1Ch, past pushad and one
    c.raw(0xff, 0x74, 0x24, 0x24)               # push [esp+24h]        ; pushad's eax, past two
    c.raw(0x8b, 0xcb)                           # mov ecx, ebx
    c.call(VC6_SYM_NAME)
    c.raw(0x50)                                 # push eax
    log(fmt_inlined, 4)
    c.label("no_inlined")
    c.raw(0x61)                                 # popad
    c.raw(0x85, 0xc0)                           # what was here: test eax, eax
    c.raw(0x8b, 0xcb)                           # mov ecx, ebx
    c.je(VC6_INLINE_NOT)
    c.jmp(VC6_INLINE_DONE + 6)


# ---- block layout (cl 13): its own section and functions, apart from the cave's hooks above ----
# C2 lays a function's blocks out after register allocation, on its list of machine instructions ("tuples": [0] the
# next, [10h] the previous, byte [8] the kind, 1Bh a label and 12h a jump, byte [9] bit 0 a real instruction, word [14h]
# the line, and for a label [1Ch] its symbol, whose [28h] is the number the listing prints as $L<n>). The back end's
# driver for a function, 107bb222, runs the optimiser (107686ba, 107355ee, 1072d87e), register allocation (1071c796),
# then 10756ee4, which runs the jump optimiser 1075632d(1) with cross-jumping on (10755fcc, up to 17 times), the layout
# pass 10761e35, and 10761bf4, which drops the labels nothing jumps to any more.
BLOCKS_SIZE = 0x1000        # the section these hooks have, added after the image's last
CURRENT_FUNCTION = 0x1086c8d4   # the function being compiled: [0] its symbol, [8] its blocks
SOURCE_LINE = 0x10763457    # edx = an instruction's line, eax = where to put its file: eax = the line in that file
DELETE_RANGE = 0x10753d80   # eax = the first instruction to delete, ebx = the one to stop at
# every cross-jump ends in deleting one copy of the instructions: the calls to DELETE_RANGE, by who calls it
MERGES = [  # (call, rule, where the jump that ends the copy kept is, past the hook's pushad and return, or None)
    (0x10779fd1, "tail", 0xa0),     # 10779cff: two jumps to the same label, the same instructions before each
    (0x10788761, "tail", 0x4c),     # 107885f4: the same, for a label after a jump or return (from 10752342)
    (0x1075373e, "sunk", None),     # 1075353a: a jump and its label preceded by the same instructions, in any order
    (0x1077629f, "hoisted", None),  # 107761fd (from 10752869): the same at the start of two blocks
    (0x107c2d3b, "other", None),    # 1075269c, not worked out
    (0x107c204e, "early", None),    # 1071b56a, before register allocation (from 1072d87e)
]
TAIL_SWAPPED = 0x10779fd1   # in 10779cff: [esp+84h] = its 4th argument, which says the two copies were swapped
# 10761e35's first loop: a jump to a label after it whose block isn't fallen into gets that block right after it
PULL = 0x107621df           # call MOVE_RANGE: ebx = the jump, ebp = its label
MOVE_RANGE = 0x10762672     # eax = first, edx = last: moves them to before esi
INVERT = 0x10761cf0         # call INVERT_JUMP: eax = jcc L1 followed by edi = jmp L2, L1's block to come after it
INVERT_JUMP = 0x1077f51e
# 10761e35's second loop, for each jmp to a label: a block that isn't fallen into is moved after the jump, or else one
# that ends the function soon enough is copied in its place
MOVE = 0x107c3455           # call INSERT_AFTER: ecx = the jump, edx = its label
INSERT_AFTER = 0x10712980
COPY = 0x107623da           # neg eax; sbb eax, eax; and eax, 12h: ebp = the cost, eax = /O2, ebx = 1 if a call
COPY_BACK = 0x107623e1      # (or something else) stops it; [esp+18h] = the label, [esp+10h] = the jump
# the order of the labels: before the optimiser, after register allocation and before the function is written out
ORDER_IL = 0x107bb3bf       # call OPTIMISER
OPTIMISER = 0x107686ba
ORDER_REGS = 0x107bb406     # call FRAME, the first after register allocation
FRAME = 0x1075a093
ORDER_FINAL = 0x107bb47d    # call FINISH, the last before the function is written out
FINISH = 0x10766699
# every jump given a new label goes through RETARGET: [esp+4] = the jump, eax = the label; who calls it says why
RETARGET = 0x10707aa3       # push ebp; mov ebp, [esp+8]
RETARGET_BACK = 0x10707aa8
RETARGETS = [  # return address, rule, flags: 1 logged before register allocation too, 2 only if the code differs
    (0x107089c1, "known", 1),   # 107088de, the optimiser: a jump to a test whose outcome is known on that path goes
                                # to the outcome, often a new label (a flag set and then tested)
    (0x107165aa, "skip", 0),    # 10716506: jcc L1; jmp L2; L1: becomes jncc L2
    (0x107564c7, "flags", 0),   # 1075679e: a jcc to a jcc that the same flags decide goes on to that one's label
    (0x1075686d, "flags", 0),   # the same, through up to four
    (0x1075270f, "thread", 0),  # 10752758: a jump to code that's the same as what's before it goes past it
    (0x10753c91, "over", 0),    # 10753a67: a jcc over one instruction, not worked out further
    (0x1075373a, "sunk", 0),    # the merges, as above
    (0x10779fcd, "tail", 0),
    (0x10788776, "tail", 0),
    (0x10788784, "tail", 0),
    (0x1077f551, "invert", 0),  # INVERT_JUMP
    (0x1077f55b, "invert", 0),
    (0x107411f9, "swap", 0),    # 1074118e: a jcc and the jmp after it swap labels, the condition reversed
    (0x10741205, "swap", 0),
    # MOVE_REFS moves every jump to one label to another, and what calls it says why
    (0x1077a24f, "twin", 0),    # 1077a1a8: a label inside one copy of a tail goes to its twin in the other copy, as
                                # cross-jumping compares them, even if the copies aren't merged after all
    (0x1070c269, "same", 2),    # 1070c23e: two labels at the same place
    (0x107165db, "same", 2),
    (0x107793e1, "same", 2),
]
MOVE_REFS = 0x1070c1f8      # 1070c1d2's call to RETARGET, [esp+10h] = where 1070c1d2 returns to


def build_blocks(va):
    """The block layout's decisions: a "blocks" line for each merge of two copies of a tail, move, inversion or copy of
    a block, and the order of the blocks' labels before cross-jumping and before the function is written out."""
    c = Code(va)
    site = {}
    fmt_merge = c.string("C2LOG:\tblocks %s merge %s n=%d lines %d-%d at@%d ->")
    fmt_swapped = c.string(" swapped=%d")
    fmt_pull = c.string("C2LOG:\tblocks %s pull")
    fmt_move = c.string("C2LOG:\tblocks %s move")
    fmt_after = c.string(" after jmp@%d\n")
    fmt_invert = c.string("C2LOG:\tblocks %s invert jcc@%d")
    fmt_to = c.string(" to")
    fmt_copy = c.string("C2LOG:\tblocks %s copy")
    fmt_cost = c.string(" for jmp@%d cost=%d limit=%d call=%d -> %s\n")
    yes = c.string("copied")
    no = c.string("kept")
    fmt_order = c.string("C2LOG:\tblocks %s order %s:")
    regs = c.string("regs")
    il = c.string("il")
    unknown = c.string("?")
    final = c.string("final")
    fmt_block = c.string(" L%d@%d")
    fmt_none = c.string(" -")
    newline = c.string("\n")
    names = {rule: c.string(rule) for _, rule, _ in MERGES}
    fmt_kept = c.string(" kept jmp@%d")
    fmt_retarget = c.string("C2LOG:\tblocks %s retarget %s jmp@%d")
    fmt_caller = c.string("C2LOG:\tblocks %s retarget %x jmp@%d")
    fmt_arrow = c.string(" ->")
    rules = {rule: c.string(rule) for _, rule, _ in RETARGETS}
    while c.here() & 3:
        c.raw(0)
    callers = c.here()
    for ret, rule, early in RETARGETS:
        c.raw(*struct.pack("<I", ret)); c.abs(rules[rule]); c.raw(early, 0, 0, 0)
    c.raw(0, 0, 0, 0)
    saved = c.here()
    c.raw(0, 0, 0, 0)                           # ORDER_FINAL's return
    laying_out = c.here()
    c.raw(0, 0, 0, 0)                           # 1 from ORDER_IL, 2 from ORDER_REGS, 0 from ORDER_FINAL
    chosen = c.here()
    c.raw(0, 0, 0, 0)                           # the retarget line's format
    while c.here() & 3:
        c.raw(0)

    def log(fmt, arguments):
        c.raw(0x68); c.abs(fmt)                 # push fmt
        c.call(LOG)
        c.raw(0x83, 0xc4, 4 * arguments + 4)    # add esp, ...

    def function_name():
        """eax = the name of the function being compiled"""
        c.call(site["function_name"])

    site["function_name"] = c.here()
    c.raw(0xa1); c.abs(CURRENT_FUNCTION)        # mov eax, [function]
    c.raw(0x85, 0xc0)                           # test eax, eax
    c.short_jump(0x75, "named_function")        # jne
    c.raw(0xb8); c.abs(unknown)                 # mov eax, "?"
    c.raw(0xc3)                                 # ret
    c.label("named_function")
    c.raw(0x6a, 0x00)                           # push 0
    c.raw(0x8b, 0x00)                           # mov eax, [eax]        ; its symbol
    c.call(SYM_NAME)
    c.raw(0xc3)                                 # ret

    def head(fmt):
        """the line's start, with the function's name: what follows is logged under a log"""
        function_name()
        c.raw(0x50)                             # push eax
        log(fmt, 1)

    def skip_without_log(label):
        c.raw(0x83, 0x3d); c.abs(FILE); c.raw(0x00)     # cmp [file], 0
        c.je(0)
        site.setdefault("fix", []).append((len(c.b), label))

    # eax = an instruction's line, which counts in a table of the files' lines: eax = the line in its file, or 0
    site["source"] = c.here()
    c.raw(0x51)                                 # push ecx
    c.raw(0x52)                                 # push edx
    c.raw(0x8b, 0xd0)                           # mov edx, eax
    c.raw(0x85, 0xd2)                           # test edx, edx
    c.short_jump(0x74, "source_none")           # je
    c.raw(0x50)                                 # push eax              ; room for the file
    c.raw(0x8b, 0xc4)                           # mov eax, esp
    c.call(SOURCE_LINE)
    c.raw(0x59)                                 # pop ecx
    c.label("source_none")
    c.raw(0x5a)                                 # pop edx
    c.raw(0x59)                                 # pop ecx
    c.raw(0xc3)                                 # ret

    # eax = an instruction: eax = the source line of it or the first one after it that has one, or 0
    site["line"] = c.here()
    c.label("line_loop")
    c.raw(0x85, 0xc0)                           # test eax, eax
    c.short_jump(0x74, "line_end")              # je
    c.raw(0x0f, 0xb7, 0x48, 0x14)               # movzx ecx, word ptr [eax+14h]
    c.raw(0x85, 0xc9)                           # test ecx, ecx
    c.short_jump(0x75, "line_found")            # jne
    c.raw(0x8b, 0x00)                           # mov eax, [eax]
    c.short_jump(0xeb, "line_loop")
    c.label("line_found")
    c.raw(0x8b, 0xc1)                           # mov eax, ecx
    c.jmp(site["source"])
    c.label("line_end")
    c.raw(0xc3)                                 # ret

    # eax = a jump: eax = the label it goes to, or 0
    site["target"] = c.here()
    c.raw(0x80, 0x78, 0x08, 0x12)               # cmp byte ptr [eax+8], 12h
    c.short_jump(0x75, "no_target")             # jne
    c.raw(0x8b, 0x40, 0x28)                     # mov eax, [eax+28h]    ; the operand
    c.raw(0x80, 0x78, 0x08, 0x04)               # cmp byte ptr [eax+8], 4
    c.short_jump(0x75, "no_target")             # jne
    c.raw(0x8b, 0x40, 0x18)                     # mov eax, [eax+18h]    ; its symbol
    c.raw(0x80, 0x78, 0x30, 0x03)               # cmp byte ptr [eax+30h], 3
    c.short_jump(0x75, "no_target")             # jne
    c.raw(0x8b, 0x40, 0x33)                     # mov eax, [eax+33h]    ; the label
    c.raw(0xc3)                                 # ret
    c.label("no_target")
    c.raw(0x33, 0xc0)                           # xor eax, eax
    c.raw(0xc3)                                 # ret

    # eax = a label: prints " L<n>@<line>", or " -" for none
    site["block"] = c.here()
    c.raw(0x85, 0xc0)                           # test eax, eax
    c.short_jump(0x74, "no_block")              # je
    c.raw(0x80, 0x78, 0x08, 0x1b)               # cmp byte ptr [eax+8], 1Bh
    c.short_jump(0x75, "no_block")              # jne
    c.raw(0x56)                                 # push esi
    c.raw(0x8b, 0xf0)                           # mov esi, eax
    c.raw(0x8b, 0x00)                           # mov eax, [eax]        ; from the instruction after it
    c.call(site["line"])
    c.raw(0x50)                                 # push eax              ; its first line
    c.raw(0x8b, 0x46, 0x1c)                     # mov eax, [esi+1Ch]
    c.raw(0xff, 0x70, 0x28)                     # push [eax+28h]        ; its number
    log(fmt_block, 2)
    c.raw(0x5e)                                 # pop esi
    c.raw(0xc3)                                 # ret
    c.label("no_block")
    log(fmt_none, 0)
    c.raw(0xc3)                                 # ret

    # eax = a label: eax = the first instruction after it
    site["first"] = c.here()
    c.raw(0x85, 0xc0)                           # test eax, eax
    c.short_jump(0x74, "first_end")             # je
    c.label("first_loop")
    c.raw(0x8b, 0x00)                           # mov eax, [eax]
    c.raw(0x85, 0xc0)                           # test eax, eax
    c.short_jump(0x74, "first_end")             # je
    c.raw(0xf6, 0x40, 0x09, 0x01)               # test byte ptr [eax+9], 1
    c.short_jump(0x74, "first_loop")            # je
    c.label("first_end")
    c.raw(0xc3)                                 # ret

    # eax = a jump: prints the block it goes to
    site["to"] = c.here()
    c.call(site["target"])
    c.jmp(site["block"])

    # the labels in the order they are, [esp+4] = il, regs or final
    site["order"] = c.here()
    c.raw(0x60)                                 # pushad
    skip_without_log("order_done")
    function_name()
    c.raw(0xff, 0x74, 0x24, 0x24)               # push [esp+24h]        ; il, regs or final: past pushad and ret
    c.raw(0x50)                                 # push eax
    log(fmt_order, 2)
    c.raw(0xa1); c.abs(CURRENT_FUNCTION)        # mov eax, [function]
    c.raw(0x8b, 0x40, 0x08)                     # mov eax, [eax+8]
    c.raw(0x8b, 0x48, 0x04)                     # mov ecx, [eax+4]
    c.raw(0x8b, 0x79, 0x20)                     # mov edi, [ecx+20h]    ; the exit
    c.raw(0x8b, 0x00)                           # mov eax, [eax]
    c.raw(0x8b, 0x58, 0x1c)                     # mov ebx, [eax+1Ch]    ; the entry
    c.label("order_loop")
    c.raw(0x85, 0xdb)                           # test ebx, ebx
    c.short_jump(0x74, "order_end")             # je
    c.raw(0x80, 0x7b, 0x08, 0x1b)               # cmp byte ptr [ebx+8], 1Bh
    c.short_jump(0x75, "order_next")            # jne
    c.raw(0x8b, 0xc3)                           # mov eax, ebx
    c.call(site["block"])
    c.label("order_next")
    c.raw(0x3b, 0xdf)                           # cmp ebx, edi
    c.short_jump(0x74, "order_end")             # je
    c.raw(0x8b, 0x1b)                           # mov ebx, [ebx]
    c.short_jump(0xeb, "order_loop")
    c.label("order_end")
    log(newline, 0)
    c.label("order_done")
    c.raw(0x61)                                 # popad
    c.raw(0xc2, 0x04, 0x00)                     # ret 4

    site["order_il"] = c.here()
    c.raw(0x68); c.abs(il)                      # push "il"
    c.call(site["order"])
    c.raw(0xc7, 0x05); c.abs(laying_out); c.raw(1, 0, 0, 0)    # mov [laying_out], 1
    c.jmp(OPTIMISER)
    site["order_regs"] = c.here()
    c.raw(0x68); c.abs(regs)                    # push "regs"
    c.call(site["order"])
    c.raw(0xc7, 0x05); c.abs(laying_out); c.raw(2, 0, 0, 0)    # mov [laying_out], 2
    c.jmp(FRAME)
    site["order_final"] = c.here()
    c.raw(0x8f, 0x05); c.abs(saved)             # pop [saved]
    c.call(FINISH)
    c.raw(0xff, 0x35); c.abs(saved)             # push [saved]
    c.raw(0xc7, 0x05); c.abs(laying_out); c.raw(0, 0, 0, 0)    # mov [laying_out], 0
    c.raw(0x68); c.abs(final)                   # push "final"
    c.call(site["order"])
    c.raw(0xc3)                                 # ret

    # ebp = a label, edi = another: ZF if the same instruction follows both (eax and ecx kept)
    site["moved"] = c.here()
    c.raw(0x50)                                 # push eax
    c.raw(0x51)                                 # push ecx
    c.raw(0x8b, 0xc5)                           # mov eax, ebp
    c.call(site["first"])
    c.raw(0x8b, 0xc8)                           # mov ecx, eax
    c.raw(0x8b, 0xc7)                           # mov eax, edi
    c.call(site["first"])
    c.raw(0x3b, 0xc1)                           # cmp eax, ecx
    c.raw(0x59)                                 # pop ecx
    c.raw(0x58)                                 # pop eax
    c.raw(0xc3)                                 # ret

    # retarget: [esp] = who calls, [esp+4] = a jump, eax = the label it's to go to
    site["retarget"] = c.here()
    c.raw(0x60)                                 # pushad
    skip_without_log("retarget_done")
    c.raw(0x83, 0x3d); c.abs(laying_out); c.raw(0x00)  # cmp [laying_out], 0
    c.je(0)
    site["fix"].append((len(c.b), "retarget_done"))
    c.raw(0x80, 0x78, 0x08, 0x1b)               # cmp byte ptr [eax+8], 1Bh
    c.je(0)
    site["fix"].append((len(c.b), "retarget_label"))
    c.jmp(0)
    site.setdefault("fix", []).append((len(c.b), "retarget_done"))
    c.label("retarget_label")
    c.raw(0x8b, 0xf8)                           # mov edi, eax          ; the new label
    c.raw(0x8b, 0x74, 0x24, 0x24)               # mov esi, [esp+24h]    ; the jump
    c.raw(0x8b, 0xc6)                           # mov eax, esi
    c.call(site["target"])
    c.raw(0x3b, 0xc7)                           # cmp eax, edi
    c.je(0)
    site["fix"].append((len(c.b), "retarget_done"))
    c.raw(0x8b, 0xe8)                           # mov ebp, eax          ; the old label
    c.raw(0x8b, 0xc6)                           # mov eax, esi
    c.call(site["line"])
    c.raw(0x50)                                 # push eax
    c.raw(0x8b, 0x44, 0x24, 0x24)               # mov eax, [esp+24h]    ; who calls: past pushad and one
    c.raw(0x3d); c.raw(*struct.pack("<I", MOVE_REFS))  # cmp eax, MOVE_REFS
    c.short_jump(0x75, "retarget_caller")       # jne
    c.raw(0x8b, 0x44, 0x24, 0x34)               # mov eax, [esp+34h]    ; who called that
    c.label("retarget_caller")
    c.raw(0xbb); c.abs(callers)                 # mov ebx, callers
    c.label("retarget_find")
    c.raw(0x8b, 0x0b)                           # mov ecx, [ebx]
    c.raw(0x85, 0xc9)                           # test ecx, ecx
    c.short_jump(0x74, "retarget_unknown")      # je
    c.raw(0x3b, 0xc8)                           # cmp ecx, eax
    c.short_jump(0x74, "retarget_known")        # je
    c.raw(0x83, 0xc3, 0x0c)                     # add ebx, 0Ch
    c.short_jump(0xeb, "retarget_find")
    c.label("retarget_known")
    c.raw(0xf6, 0x43, 0x08, 0x02)               # test byte ptr [ebx+8], 2
    c.short_jump(0x74, "retarget_moves")        # je
    c.call(site["moved"])
    c.short_jump(0x74, "retarget_skip")         # je: the same code
    c.label("retarget_moves")
    c.raw(0x83, 0x3d); c.abs(laying_out); c.raw(0x01)  # cmp [laying_out], 1
    c.short_jump(0x75, "retarget_now")          # jne
    c.raw(0xf6, 0x43, 0x08, 0x01)               # test byte ptr [ebx+8], 1
    c.short_jump(0x75, "retarget_now")          # jne
    c.label("retarget_skip")
    c.raw(0x58)                                 # pop eax               ; the line
    c.jmp(0)
    site["fix"].append((len(c.b), "retarget_done"))
    c.label("retarget_now")
    c.raw(0xff, 0x73, 0x04)                     # push [ebx+4]
    c.raw(0xbb); c.abs(fmt_retarget)            # mov ebx, fmt
    c.short_jump(0xeb, "retarget_print")
    c.label("retarget_unknown")
    c.call(site["moved"])
    c.short_jump(0x74, "retarget_skip")         # je: the same code
    c.raw(0x83, 0x3d); c.abs(laying_out); c.raw(0x01)  # cmp [laying_out], 1
    c.short_jump(0x75, "retarget_unnamed")      # jne
    c.raw(0x58)                                 # pop eax               ; the line
    c.jmp(0)
    site["fix"].append((len(c.b), "retarget_done"))
    c.label("retarget_unnamed")
    c.raw(0x50)                                 # push eax
    c.raw(0xbb); c.abs(fmt_caller)              # mov ebx, fmt
    c.label("retarget_print")
    c.raw(0x89, 0x1d); c.abs(chosen)            # mov [chosen], ebx
    function_name()
    c.raw(0x50)                                 # push eax
    c.raw(0xff, 0x35); c.abs(chosen)            # push [chosen]
    c.call(LOG)
    c.raw(0x83, 0xc4, 0x10)                     # add esp, 10h
    c.raw(0x8b, 0xc5)                           # mov eax, ebp
    c.call(site["block"])
    log(fmt_arrow, 0)
    c.raw(0x8b, 0xc7)                           # mov eax, edi
    c.call(site["block"])
    log(newline, 0)
    c.label("retarget_done")
    c.raw(0x61)                                 # popad
    c.raw(0x55)                                 # what was here: push ebp
    c.raw(0x8b, 0x6c, 0x24, 0x08)               # mov ebp, [esp+8]
    c.jmp(RETARGET_BACK)

    # a merge: [esp+4] = the rule, then pushad's registers: eax = the first instruction deleted, ebx = the one after
    # the last, which is kept (in a tail, the jump, which now goes to the other copy)
    site["merge"] = c.here()
    skip_without_log("merge_done")
    c.raw(0x8b, 0x74, 0x24, 0x24)               # mov esi, [esp+24h]    ; pushad's eax
    c.raw(0x8b, 0x7c, 0x24, 0x18)               # mov edi, [esp+18h]    ; pushad's ebx
    c.raw(0x33, 0xed)                           # xor ebp, ebp          ; how many instructions
    c.raw(0x33, 0xdb)                           # xor ebx, ebx          ; the first line
    c.raw(0x33, 0xd2)                           # xor edx, edx          ; the last
    c.label("merge_loop")
    c.raw(0x85, 0xf6)                           # test esi, esi
    c.short_jump(0x74, "merge_counted")         # je
    c.raw(0x3b, 0xf7)                           # cmp esi, edi
    c.short_jump(0x74, "merge_counted")         # je
    c.raw(0xf6, 0x46, 0x09, 0x01)               # test byte ptr [esi+9], 1   ; an instruction
    c.short_jump(0x74, "merge_lines")           # je
    c.raw(0x45)                                 # inc ebp
    c.label("merge_lines")
    c.raw(0x0f, 0xb7, 0x46, 0x14)               # movzx eax, word ptr [esi+14h]
    c.raw(0x85, 0xc0)                           # test eax, eax
    c.short_jump(0x74, "merge_next")            # je
    c.raw(0x85, 0xdb)                           # test ebx, ebx
    c.short_jump(0x75, "merge_last")            # jne
    c.raw(0x8b, 0xd8)                           # mov ebx, eax
    c.label("merge_last")
    c.raw(0x8b, 0xd0)                           # mov edx, eax
    c.label("merge_next")
    c.raw(0x8b, 0x36)                           # mov esi, [esi]
    c.short_jump(0xeb, "merge_loop")
    c.label("merge_counted")
    c.raw(0x8b, 0xc3)                           # mov eax, ebx
    c.call(site["source"])
    c.raw(0x8b, 0xd8)                           # mov ebx, eax
    c.raw(0x8b, 0xc2)                           # mov eax, edx
    c.call(site["source"])
    c.raw(0x8b, 0xd0)                           # mov edx, eax
    c.raw(0x8b, 0xc7)                           # mov eax, edi
    c.call(site["line"])
    c.raw(0x50)                                 # push eax              ; the kept instruction's line
    c.raw(0x52)                                 # push edx
    c.raw(0x53)                                 # push ebx
    c.raw(0x55)                                 # push ebp
    c.raw(0xff, 0x74, 0x24, 0x14)               # push [esp+14h]        ; the rule: ret, then four
    function_name()
    c.raw(0x50)                                 # push eax
    log(fmt_merge, 6)
    c.raw(0x8b, 0xc7)                           # mov eax, edi
    c.call(site["to"])
    c.label("merge_done")
    c.raw(0xc3)                                 # ret

    for at, rule, kept in MERGES:
        site["merge", at] = c.here()
        c.raw(0x60)                             # pushad
        c.raw(0x68); c.abs(names[rule])         # push rule
        c.call(site["merge"])
        c.raw(0x83, 0xc4, 0x04)                 # add esp, 4
        if kept:
            skip_without_log("kept_" + hex(at))
            c.raw(0x8b, 0x84, 0x24); c.raw(*struct.pack("<I", kept))  # mov eax, [esp+kept]
            c.call(site["line"])
            c.raw(0x50)                         # push eax
            log(fmt_kept, 1)
            c.label("kept_" + hex(at))
        if at == TAIL_SWAPPED:
            skip_without_log("swapped_" + hex(at))
            c.raw(0x8b, 0x84, 0x24, 0xa8, 0, 0, 0)  # mov eax, [esp+0A8h]   ; the 4th argument: pushad, ret, 84h
            c.raw(0xff, 0x30)                   # push [eax]
            log(fmt_swapped, 1)
            c.label("swapped_" + hex(at))
        skip_without_log("merged_" + hex(at))
        log(newline, 0)
        c.label("merged_" + hex(at))
        c.raw(0x61)                             # popad
        c.jmp(DELETE_RANGE)

    # pull: ebx = a jmp, ebp = its label, whose block comes after the jmp, which goes
    site["pull"] = c.here()
    c.raw(0x60)                                 # pushad
    skip_without_log("pull_done")
    head(fmt_pull)
    c.raw(0x8b, 0xc5)                           # mov eax, ebp
    c.call(site["block"])
    c.raw(0x8b, 0xc3)                           # mov eax, ebx
    c.call(site["line"])
    c.raw(0x50)                                 # push eax
    log(fmt_after, 1)
    c.label("pull_done")
    c.raw(0x61)                                 # popad
    c.jmp(MOVE_RANGE)

    # invert: eax = jcc L1, edi = the jmp L2 after it: jcc becomes the opposite to L2 and the jmp goes to L1
    site["invert"] = c.here()
    c.raw(0x60)                                 # pushad
    skip_without_log("invert_done")
    c.raw(0x8b, 0xd8)                           # mov ebx, eax
    c.call(site["line"])
    c.raw(0x50)                                 # push eax
    function_name()
    c.raw(0x50)                                 # push eax
    log(fmt_invert, 2)
    c.raw(0x8b, 0xc3)                           # mov eax, ebx
    c.call(site["to"])
    log(fmt_to, 0)
    c.raw(0x8b, 0xc7)                           # mov eax, edi
    c.call(site["to"])
    log(newline, 0)
    c.label("invert_done")
    c.raw(0x61)                                 # popad
    c.jmp(INVERT_JUMP)

    # move: ecx = a jmp, edx = its label, whose block is put after it
    site["move"] = c.here()
    c.raw(0x60)                                 # pushad
    skip_without_log("move_done")
    c.raw(0x8b, 0xf1)                           # mov esi, ecx
    c.raw(0x8b, 0xfa)                           # mov edi, edx
    head(fmt_move)
    c.raw(0x8b, 0xc7)                           # mov eax, edi
    c.call(site["block"])
    c.raw(0x8b, 0xc6)                           # mov eax, esi
    c.call(site["line"])
    c.raw(0x50)                                 # push eax
    log(fmt_after, 1)
    c.label("move_done")
    c.raw(0x61)                                 # popad
    c.jmp(INSERT_AFTER)

    # copy: ebp = the cost of the block, eax = /O2, ebx = whether something else stops it, [esp+18h] = its label and
    # [esp+10h] the jmp to it
    site["copy"] = c.here()
    c.raw(0x60)                                 # pushad
    skip_without_log("copy_done")
    head(fmt_copy)
    c.raw(0x8b, 0x44, 0x24, 0x38)               # mov eax, [esp+38h]    ; the label, past pushad
    c.call(site["block"])
    c.raw(0x8b, 0x44, 0x24, 0x1c)               # mov eax, [esp+1Ch]    ; pushad's eax: /O2
    c.raw(0xf7, 0xd8)                           # neg eax
    c.raw(0x1b, 0xc0)                           # sbb eax, eax
    c.raw(0x83, 0xe0, 0x12)                     # and eax, 12h
    c.raw(0x83, 0xc0, 0x02)                     # add eax, 2            ; the limit: 20, or 2
    c.raw(0xb9); c.abs(yes)                     # mov ecx, "copied"
    c.raw(0x8b, 0x54, 0x24, 0x08)               # mov edx, [esp+8]      ; pushad's ebp: the cost
    c.raw(0x3b, 0xd0)                           # cmp edx, eax
    c.short_jump(0x7e, "copy_cheap")            # jle
    c.raw(0xb9); c.abs(no)                      # mov ecx, "kept"
    c.label("copy_cheap")
    c.raw(0x83, 0x7c, 0x24, 0x10, 0x00)         # cmp dword ptr [esp+10h], 0   ; pushad's ebx
    c.short_jump(0x74, "copy_free")             # je
    c.raw(0xb9); c.abs(no)                      # mov ecx, "kept"
    c.label("copy_free")
    c.raw(0x51)                                 # push ecx
    c.raw(0xff, 0x74, 0x24, 0x14)               # push [esp+14h]        ; pushad's ebx, past one
    c.raw(0x50)                                 # push eax
    c.raw(0x52)                                 # push edx
    c.raw(0x8b, 0x44, 0x24, 0x40)               # mov eax, [esp+40h]    ; the jmp: 30h past pushad, past four
    c.call(site["line"])
    c.raw(0x50)                                 # push eax
    log(fmt_cost, 5)
    c.label("copy_done")
    c.raw(0x61)                                 # popad
    c.raw(0xf7, 0xd8)                           # what was here: neg eax
    c.raw(0x1b, 0xc0)                           # sbb eax, eax
    c.raw(0x83, 0xe0, 0x12)                     # and eax, 12h
    c.jmp(COPY_BACK)

    for at, label in site.pop("fix"):
        struct.pack_into("<i", c.b, at - 4, c.labels[label] - at)
    c.finish()
    return c, site


def patch_blocks(image):
    """The block layout's hooks, in a section of their own, apart from the cave's and the x87 ones: says where."""
    va = add_section(image, b".c2blk", BLOCKS_SIZE)
    blocks, at = build_blocks(va)
    if len(blocks.b) > BLOCKS_SIZE:
        sys.exit("the block layout hooks don't fit")
    o = image.offset(va)
    image.data[o:o + len(blocks.b)] = blocks.b

    def call(va, target, hook):
        image.jump(va, 0xe8, hook, b"\xe8" + struct.pack("<i", target - va - 5))

    for merge, _, _ in MERGES:
        call(merge, DELETE_RANGE, at["merge", merge])
    call(PULL, MOVE_RANGE, at["pull"])
    call(INVERT, INVERT_JUMP, at["invert"])
    call(MOVE, INSERT_AFTER, at["move"])
    call(ORDER_IL, OPTIMISER, at["order_il"])
    call(ORDER_REGS, FRAME, at["order_regs"])
    call(ORDER_FINAL, FINISH, at["order_final"])
    image.jump(RETARGET, 0xe9, at["retarget"], b"\x55\x8b\x6c\x24\x08")
    image.jump(COPY, 0xe9, at["copy"], b"\xf7\xd8\x1b\xc0\x83\xe0\x12")
    image.add_relocations(blocks.fix)
    return f"block layout hooks {len(blocks.b):x} bytes at {va:x}"


# ---- operand order (lgil): its own section and functions, apart from the others ------------------------------------
# Which operand of a commutative operation comes first is settled while the optimiser turns the function's tuples into
# expression trees (10714bd5 -> 10710f06 -> 1070e839, from 107686ba and again from 107355ee; other passes call 1070e839
# too): 1070f18b flattens a chain of the same associative operation into one tuple with a list of operands, and
# 1070eea3 gives every operand a rank, at its +10h, and sorts the list of an add, a multiply, an and, an or, an xor and
# two others (opcodes 630, 632, 635-637, 647, 648) by it, highest first (1071115b, a stable merge sort, comparing with
# 10711241). 1070e8a4 rebuilds binary tuples in that order, and the code generator loads the first operand and uses the
# second as the memory one, except that the float lowering (107a24e3) moves a first operand reached through a pointer
# behind a second that isn't (a variable, a temporary, an address).
# A rank (1070e30b) has in its high word 0 for a constant and 1 for any other leaf; for a tree, a register count (as
# Sethi and Ullman count, 7 more for a call) times 256 plus its size, so a tree always comes before a leaf and a constant
# last. Its low word is a hash (1070e346): for a variable, its symbol's number (+1Ch) times 32, 16 bits of it, xored
# with the number >> 11; for an address, the number's halves xored; for a temporary set once, its definition's hash;
# through a pointer, the offset + (the leaf's opcode - 584) + 256 times the base's hash; for a tree, the sum of its
# operands' hashes shifted left by their place (0 to 7) + its opcode - 584, all 16 bits. The numbers are C2's own, per
# function (10767fdd, 10701d20, 10702052): symbols come from pools of 32, numbered as each pool is made, parameters,
# locals and the front end's temporaries from 1 to 31 (the last parameter first), globals and statics from 32 to 63,
# C2's own temporaries from 64 to 95, later pools from 128 up in the order they're needed, and a symbol let go keeps its
# number for the next one taken.
ORDER_SIZE = 0x1000         # the section these hooks have, added after the image's last
CURRENT_LINE = 0x1086c8cc   # word: the line of the tuple being worked on, which 10714bd5 sets
ORDER_SORT_CALL = 0x1070ef5b    # 1070eea3's call of the sort: eax = the operand list, ebp = the tuple
ORDER_SORT = 0x1071115b     # eax = a list, one stack argument (the comparison), callee cleans: eax = the list sorted
ORDER_LOWER = 0x107e71d5    # 107a24e3's call that takes the first operand out, to put it back last
ORDER_UNLINK = 0x107129b9   # ecx = a tuple, edx = one of its operands: takes it out of the list
# an operand ("leaf"): byte +8 its kind: 1 a temporary, 2 a variable, 3 an address, 4 a label or function, 5 and 6 a
# reference through a pointer (+30h the offset, +34h the base, +38h the index), 7 to 9 constants (+18h the value), 13 and
# up a tuple, whose operands are listed from +28h through +0; +18h a variable's symbol: +8 the whole variable (another
# symbol for a member of a split one, at +24h in it), +14h the tuple that sets it if only one does, +1Ch its number
ORDER_OPS = [(612, "cvt"), (614, "neg"), (615, "paren"), (630, "add"), (631, "sub"), (632, "mul"), (635, "and"),
             (636, "or"), (637, "xor")]


# where an operand keeps its parts in cl 13 (above) and in VC6 (below): the leaf's symbol, a reference's offset, base and
# index, a tuple's operands, the first kind that's a tuple, and the rank
ORDER_LAYOUT = {"symbol": 0x18, "offset": 0x30, "base": 0x34, "index": 0x38, "operands": 0x28, "tree": 13, "rank": 0x10}


def order_strings(c, ops):
    """the operand order's formats, and its depth counter"""
    s = {}
    s["head"] = c.string("C2LOG:\tcommute %s line %d ")
    s["rank"] = c.string(" %x.%04x")
    s["arrow"] = c.string(" ->")
    s["lower"] = c.string(" lower ")
    s["space"] = c.string(" ")
    s["s"] = c.string("%s")
    s["tv"] = c.string("tv%d")
    s["member"] = c.string("+%d")
    s["number"] = c.string("$%d")
    s["const"] = c.string("#%d")
    s["kind"] = c.string("?%d")
    s["amp"] = c.string("&")
    s["open"] = c.string("[")
    s["close"] = c.string("%+d]")
    s["label"] = c.string("label")
    s["paren"] = c.string("(")
    s["end"] = c.string(")")
    s["more"] = c.string("(...)")
    s["none"] = c.string("-")
    s["op"] = c.string("op%d")
    s["unknown"] = c.string("?")
    s["newline"] = c.string("\n")
    s["names"] = [(op, c.string(name)) for op, name in ops]
    while c.here() & 3:
        c.raw(0)
    s["depth"] = c.here()
    c.raw(0, 0, 0, 0)
    while c.here() & 15:
        c.raw(0)
    return s


def order_describe(c, site, log, s, layout, name_text):
    """site["opname"], ["symbol"], ["describe"] and ["ranks"], which print operands; name_text(c) turns ecx, a front
    end symbol, into its text in eax"""
    depth = s["depth"]

    # eax = an opcode: prints its name
    site["opname"] = c.here()
    for op, name in s["names"]:
        c.raw(0x3d); c.raw(*struct.pack("<I", op))      # cmp eax, op
        c.short_jump(0x75, f"not_{op}")         # jne
        c.raw(0x68); c.abs(name)                # push name
        c.short_jump(0xeb, "opname_print")
        c.label(f"not_{op}")
    c.raw(0x50)                                 # push eax
    log(s["op"], 1)
    c.raw(0xc3)                                 # ret
    c.label("opname_print")
    log(s["s"], 1)
    c.raw(0xc3)                                 # ret

    # esi = a symbol: prints its name, or tv<n> for one of C2's own, with +<offset> for a member of a split variable,
    # and $<n>, the number its hash comes from
    site["symbol"] = c.here()
    c.raw(0x8b, 0xc6)                           # mov eax, esi
    c.raw(0x8b, 0x48, 0x08)                     # mov ecx, [eax+8]      ; the whole variable
    c.raw(0x85, 0xc9)                           # test ecx, ecx
    c.short_jump(0x74, "symbol_own")            # je
    c.raw(0x8b, 0xc1)                           # mov eax, ecx
    c.label("symbol_own")
    c.raw(0x50)                                 # push eax
    c.raw(0x8b, 0x08)                           # mov ecx, [eax]        ; its name
    c.raw(0x85, 0xc9)                           # test ecx, ecx
    c.short_jump(0x74, "symbol_temporary")      # je
    name_text(c)
    c.raw(0x50)                                 # push eax
    log(s["s"], 1)
    c.short_jump(0xeb, "symbol_member")
    c.label("symbol_temporary")
    c.raw(0xff, 0x70, 0x1c)                     # push [eax+1Ch]
    log(s["tv"], 1)
    c.label("symbol_member")
    c.raw(0x58)                                 # pop eax
    c.raw(0x3b, 0xc6)                           # cmp eax, esi
    c.short_jump(0x74, "symbol_number")         # je
    c.raw(0xff, 0x76, 0x24)                     # push [esi+24h]        ; its offset in the whole
    log(s["member"], 1)
    c.label("symbol_number")
    c.raw(0xff, 0x76, 0x1c)                     # push [esi+1Ch]
    log(s["number"], 1)
    c.raw(0xc3)                                 # ret

    # eax = an operand: prints it, a tree as (op operands...) three levels deep
    site["describe"] = c.here()
    c.raw(0x53)                                 # push ebx
    c.raw(0x56)                                 # push esi
    c.raw(0x57)                                 # push edi
    c.raw(0x8b, 0xf8)                           # mov edi, eax
    c.raw(0x85, 0xff)                           # test edi, edi
    c.short_jump(0x75, "describe_some")         # jne
    log(s["none"], 0)
    c.short_jump(0xeb, "describe_end")
    c.label("describe_some")
    c.raw(0x0f, 0xb6, 0x5f, 0x08)               # movzx ebx, byte ptr [edi+8]   ; its kind
    c.raw(0x83, 0xfb, layout["tree"])           # cmp ebx, the first tuple kind
    c.short_jump(0x73, "describe_tree")         # jae
    c.raw(0x83, 0xfb, 0x07)                     # cmp ebx, 7
    c.short_jump(0x72, "describe_variable")     # jb
    c.raw(0x83, 0xfb, 0x09)                     # cmp ebx, 9
    c.short_jump(0x77, "describe_other")        # ja
    c.raw(0xff, 0x77, 0x18)                     # push [edi+18h]        ; a constant's value
    log(s["const"], 1)
    c.short_jump(0xeb, "describe_end")
    c.label("describe_other")
    c.raw(0x53)                                 # push ebx
    log(s["kind"], 1)
    c.short_jump(0xeb, "describe_end")
    c.label("describe_variable")
    c.raw(0x83, 0xfb, 0x04)                     # cmp ebx, 4
    c.short_jump(0x74, "describe_label")        # je
    c.short_jump(0x77, "describe_pointer")      # ja: 5 or 6
    c.raw(0x8b, 0x77, layout["symbol"])         # mov esi, [edi+symbol]
    c.raw(0x83, 0xfb, 0x03)                     # cmp ebx, 3
    c.short_jump(0x75, "describe_value")        # jne
    log(s["amp"], 0)
    c.short_jump(0xeb, "describe_symbol")
    c.label("describe_value")
    c.raw(0x8b, 0x46, 0x14)                     # mov eax, [esi+14h]    ; the tuple that sets it, if only one does
    c.raw(0x85, 0xc0)                           # test eax, eax
    c.short_jump(0x74, "describe_symbol")       # je
    c.call(site["describe"])
    c.short_jump(0xeb, "describe_end")
    c.label("describe_symbol")
    c.call(site["symbol"])
    c.short_jump(0xeb, "describe_end")
    c.label("describe_label")
    log(s["label"], 0)
    c.short_jump(0xeb, "describe_end")
    c.label("describe_pointer")
    log(s["open"], 0)
    c.raw(0x8b, 0x47, layout["base"])           # mov eax, [edi+base]
    c.call(site["describe"])
    c.raw(0x8b, 0x47, layout["index"])          # mov eax, [edi+index]
    c.raw(0x85, 0xc0)                           # test eax, eax
    c.short_jump(0x74, "describe_offset")       # je
    c.raw(0x50)                                 # push eax
    log(s["space"], 0)
    c.raw(0x58)                                 # pop eax
    c.call(site["describe"])
    c.label("describe_offset")
    c.raw(0xff, 0x77, layout["offset"])         # push [edi+offset]
    log(s["close"], 1)
    c.short_jump(0xeb, "describe_end")
    c.label("describe_tree")
    c.raw(0x83, 0x3d); c.abs(depth); c.raw(0x03)    # cmp [depth], 3
    c.short_jump(0x72, "describe_deeper")       # jb
    log(s["more"], 0)
    c.short_jump(0xeb, "describe_end")
    c.label("describe_deeper")
    c.raw(0xff, 0x05); c.abs(depth)             # inc [depth]
    log(s["paren"], 0)
    c.raw(0x8b, 0x47, 0x04)                     # mov eax, [edi+4]
    c.call(site["opname"])
    c.raw(0x8b, 0x77, layout["operands"])       # mov esi, [edi+operands]
    c.label("describe_operand")
    c.raw(0x85, 0xf6)                           # test esi, esi
    c.short_jump(0x74, "describe_close")        # je
    log(s["space"], 0)
    c.raw(0x8b, 0xc6)                           # mov eax, esi
    c.call(site["describe"])
    c.raw(0x8b, 0x36)                           # mov esi, [esi]
    c.short_jump(0xeb, "describe_operand")
    c.label("describe_close")
    log(s["end"], 0)
    c.raw(0xff, 0x0d); c.abs(depth)             # dec [depth]
    c.label("describe_end")
    c.raw(0x5f)                                 # pop edi
    c.raw(0x5e)                                 # pop esi
    c.raw(0x5b)                                 # pop ebx
    c.raw(0xc3)                                 # ret

    # esi = a list of operands: prints each with its rank, high word and low word
    site["ranks"] = c.here()
    c.label("ranks_loop")
    c.raw(0x85, 0xf6)                           # test esi, esi
    c.short_jump(0x74, "ranks_end")             # je
    log(s["space"], 0)
    c.raw(0x8b, 0xc6)                           # mov eax, esi
    c.call(site["describe"])
    c.raw(0x0f, 0xb7, 0x46, layout["rank"])     # movzx eax, word ptr [esi+rank]
    c.raw(0x50)                                 # push eax
    c.raw(0x0f, 0xb7, 0x46, layout["rank"] + 2) # movzx eax, word ptr [esi+rank+2]
    c.raw(0x50)                                 # push eax
    log(s["rank"], 2)
    c.raw(0x8b, 0x36)                           # mov esi, [esi]
    c.short_jump(0xeb, "ranks_loop")
    c.label("ranks_end")
    c.raw(0xc3)                                 # ret


def build_order(va):
    """The order of a commutative operation's operands: a "commute" line for each list of operands sorted, with each
    operand and its rank before and the order after, and a "commute ... lower" line for each first operand the float
    lowering puts last."""
    c = NearCode(va)
    site = {}
    s = order_strings(c, ORDER_OPS)

    def log(fmt, arguments):
        c.raw(0x68); c.abs(fmt)                 # push fmt
        c.call(LOG)
        c.raw(0x83, 0xc4, 4 * arguments + 4)    # add esp, ...

    def skip_without_log(label):
        c.raw(0x83, 0x3d); c.abs(FILE); c.raw(0x00)     # cmp [file], 0
        c.short_jump(0x74, label)               # je

    def name_text(c):
        c.raw(0x56)                             # push esi
        c.raw(0x8b, 0xf1)                       # mov esi, ecx
        c.call(NAME_TEXT)
        c.raw(0x5e)                             # pop esi

    order_describe(c, site, log, s, ORDER_LAYOUT, name_text)

    # ebx = a tuple: the line's start, its function, line and operation
    site["head"] = c.here()
    c.raw(0x8b, 0x43, 0x04)                     # mov eax, [ebx+4]
    c.raw(0x0f, 0xb7, 0x15); c.abs(CURRENT_LINE)    # movzx edx, word ptr [line]
    c.raw(0x85, 0xd2)                           # test edx, edx
    c.short_jump(0x74, "head_line")             # je
    c.raw(0x50)                                 # push eax              ; room for the file
    c.raw(0x8b, 0xc4)                           # mov eax, esp
    c.call(SOURCE_LINE)
    c.raw(0x59)                                 # pop ecx
    c.raw(0x8b, 0xd0)                           # mov edx, eax
    c.label("head_line")
    c.raw(0x52)                                 # push edx              ; the line
    c.raw(0xa1); c.abs(CURRENT_FUNCTION)        # mov eax, [function]
    c.raw(0x85, 0xc0)                           # test eax, eax
    c.short_jump(0x75, "head_named")            # jne
    c.raw(0xb8); c.abs(s["unknown"])            # mov eax, "?"
    c.short_jump(0xeb, "head_print")
    c.label("head_named")
    c.raw(0x6a, 0x00)                           # push 0
    c.raw(0x8b, 0x00)                           # mov eax, [eax]        ; its symbol
    c.call(SYM_NAME)
    c.label("head_print")
    c.raw(0x5a)                                 # pop edx
    c.raw(0x52)                                 # push edx
    c.raw(0x50)                                 # push eax
    log(s["head"], 2)
    c.raw(0x8b, 0x43, 0x04)                     # mov eax, [ebx+4]
    c.jmp(site["opname"])

    # the sort: eax = the operand list, ebp = the tuple; [esp+4] the comparison, as the sort takes it
    site["sort"] = c.here()
    c.raw(0x60)                                 # pushad
    skip_without_log("sort_before")
    c.raw(0x8b, 0xdd)                           # mov ebx, ebp
    c.call(site["head"])
    c.raw(0x8b, 0x74, 0x24, 0x1c)               # mov esi, [esp+1Ch]    ; pushad's eax, the list
    c.call(site["ranks"])
    log(s["arrow"], 0)
    c.label("sort_before")
    c.raw(0x61)                                 # popad
    c.raw(0xff, 0x74, 0x24, 0x04)               # push [esp+4]          ; the comparison
    c.call(ORDER_SORT)
    c.raw(0x60)                                 # pushad
    skip_without_log("sort_after")
    c.raw(0x8b, 0xf0)                           # mov esi, eax          ; the list sorted
    c.label("sort_operand")
    c.raw(0x85, 0xf6)                           # test esi, esi
    c.short_jump(0x74, "sort_done")             # je
    log(s["space"], 0)
    c.raw(0x8b, 0xc6)                           # mov eax, esi
    c.call(site["describe"])
    c.raw(0x8b, 0x36)                           # mov esi, [esi]
    c.short_jump(0xeb, "sort_operand")
    c.label("sort_done")
    log(s["newline"], 0)
    c.label("sort_after")
    c.raw(0x61)                                 # popad
    c.raw(0xc2, 0x04, 0x00)                     # ret 4

    # the float lowering (107a24e3): for an add, a multiply and the others, a first operand reached through a pointer
    # goes after a second that isn't (a variable, a temporary, an address): ebp = the tuple, esi = the first operand
    site["lower"] = c.here()
    c.raw(0x60)                                 # pushad
    skip_without_log("lower_done")
    c.raw(0x8b, 0xdd)                           # mov ebx, ebp
    c.call(site["head"])
    log(s["lower"], 0)
    c.raw(0x8b, 0xc6)                           # mov eax, esi
    c.call(site["describe"])
    log(s["space"], 0)
    c.raw(0x8b, 0x06)                           # mov eax, [esi]
    c.call(site["describe"])
    log(s["arrow"], 0)
    log(s["space"], 0)
    c.raw(0x8b, 0x06)                           # mov eax, [esi]
    c.call(site["describe"])
    log(s["space"], 0)
    c.raw(0x8b, 0xc6)                           # mov eax, esi
    c.call(site["describe"])
    log(s["newline"], 0)
    c.label("lower_done")
    c.raw(0x61)                                 # popad
    c.jmp(ORDER_UNLINK)
    c.finish()
    return c, site


def patch_order(image):
    """The operand order's hooks, in a section of their own (.c2ord), apart from the others: says where."""
    va = add_section(image, b".c2ord", ORDER_SIZE)
    c, site = build_order(va)
    if len(c.b) > ORDER_SIZE:
        sys.exit("the operand order hooks don't fit")
    o = image.offset(va)
    image.data[o:o + len(c.b)] = c.b
    image.jump(ORDER_SORT_CALL, 0xe8, site["sort"], b"\xe8" + struct.pack("<i", ORDER_SORT - ORDER_SORT_CALL - 5))
    image.jump(ORDER_LOWER, 0xe8, site["lower"], b"\xe8" + struct.pack("<i", ORDER_UNLINK - ORDER_LOWER - 5))
    image.add_relocations(c.fix)
    return f"operand order hooks {len(c.b):x} bytes at {va:x}"


# ---- frame packing (sp1): its own section and functions, apart from the others --------------------------------------
# Once the registers are given out, 1075c033 (from 1075a093, the first pass after register allocation) lays out the
# frame. 1075c096 forgets the offsets the IL reader gave every local (10715778, in declaration order), 1075bdb7 walks
# the blocks and their instructions in the order they have then and hands every variable still in memory that an
# operand refers to to 1075cca1, which keeps them in a list (10895210, linked through +30h), 1075bc3f numbers them in
# that order, 10776561 and 107778c7 work out which are live at the same time, a set per variable (10895200), and
# 10777084 packs them into slots (108951fc, 24 bytes each) and gives the slots their offsets.
# The list is sorted by size, smallest first, and then by the number of operands that refer to the variable, most
# first; a variable met for the first time goes after the others of its size, and moves ahead of one of them only
# when it has more references than it, so a tie stays in the order of first reference.
# 10777084 gives each variable of kind 5 a slot of its own, and then takes the others in the list's order: 107785cc
# looks through the slots made so far, newest first, for one none of whose variables is live with this one (and whose
# size is at least half of this one's: the slot grows), and makes a new slot if there's none. If the new slots come
# to more than 128 bytes, 1079d2c0 sorts them by references times 1000 over size, highest first, with a quicksort
# whose pivot is the middle slot, so ties don't keep their order. Offsets are then given from the last slot to the
# first, each below the one before, so the first slot is the lowest in memory.
# Before 107785cc, a variable is offered the arguments' slots, in order (10777162): one at least as big as it, that it
# isn't live with, takes it. None are offered when the function's +84h has its top bit or its +42h its bit 0
# (1077710a, [esp+14h] = 0: a function with a 16-byte aligned local, for one), and a variable whose +6 has 4 is first
# made live with every other (107dab86; an argument's at 10776f6d). With [esp+24h] zero (the function's +54h isn't
# 10865fec, which it is when the locals are reached through ebp, as with _alloca), if any variable took an argument's
# slot and the new slots came to 112 bytes or more, 107774cc throws the slots away and packs every variable but the
# arguments again from the start, with no argument slots at all (107775b0).
FRAME_ARG = 0x10776f91      # mov eax, [free]: [esp+10h] = an argument, about to get its slot, after 10776f6d
FRAME_FREE = 0x1086cb68
FRAME_HEAD = 0x10777152     # mov eax, [esp+14h]; test eax, eax: [esp+10h] = a variable that isn't an argument, taken,
                            # after 107dab86
FRAME_ARG_NEXT = 0x107771ce     # inc ebx; add esi, 18h; cmp ebx, ebp: the argument's slot ebx turned it down, esi = its
FRAME_ARG_BACK = 0x107771d4     # +4, [esp+28h] = the variable's size
FRAME_ARG_TAKEN = 0x107773bf    # mov ecx, [slots]: it takes the argument's slot ebx
FRAME_PACK_CALLS = [0x107771eb, 0x107775dd]     # the calls of 107785cc: the variable, the bytes so far, the first slot
FRAME_PACK_ONE = 0x107785cc
FRAME_PACK_NEXT = 0x10778640    # mov eax, [esp+20h]; dec esi; sub ebx, 18h: in 107785cc, the slot esi turned it down,
                                # ebx = its +4, [esp+18h] = the variable
FRAME_FIRST = 0x1077720d    # mov ebp, [esp+24h]; xor ebx, ebx: the first packing's done: [esp+14h] = the arguments'
                            # slots offered, [esp+1Ch] the new slots' bytes, [esp+20h] how many took an argument's
FRAME_AGAIN = 0x107774d9    # cmp esi, ebx; jle 107775b0: the packing starts again
FRAME_SIZE = 0x1000         # the section these hooks have, added after the image's last
FRAME_REFS_CALL = 0x1075c040    # the call of the walk that lists the variables, one stack argument: the function
FRAME_REFS = 0x1075bdb7
FRAME_REF = 0x1075cca1      # mov eax, [edx]; test eax, eax; je FRAME_REF_NONE: edx = a variable an operand refers to
FRAME_REF_NONE = 0x1075ccaf
FRAME_PACK = 0x10777084     # sub esp, 28h; push ebx; push ebp: [esp+4] = the function
FRAME_SORT_CALL = 0x10776eff    # the call of the sort: ecx = the first slot it sorts, edx = the last
FRAME_SORT = 0x1079d2c0
FRAME_SLOT = 0x10777381     # a slot's variables have their offsets: [esp+18h] = the slot's place in the table, [esp+1Ch]
FRAME_SLOT_BACK = 0x10777389    # its number, [esp+40h] = its offset
FRAME_LIST = 0x10895210     # the variables, sorted
FRAME_BY_ID = 0x10895204    # the variables by number
FRAME_LIVE = 0x10895200     # by number, the set of the variables live at the same time
FRAME_SLOTS = 0x108951fc    # the slots: +0 the set of its variables, +4 of those live with any of them, +8 its size,
FRAME_COUNT = 0x108951f8    # +0Ch its references, +10h its offset, +14h its alignment; and how many there are
# The liveness walk (107778c7, called once per function just before the packing) goes by the instructions from the
# last to the first, and at a call (10777fc5) takes as used every variable of each kind 0Ch operand's alias symbol: the
# symbol's number (+18h) indexes ALIAS_TABLE, a list of nodes (+0 the next, +4 a variable), and a variable of kind 0Ch
# there is a group with a list of its own at +34h. With exception handling every call has one whose own list has
# __$EHRec$, the base group and the head of the scope groups (docs/symptoms/2026-11-14-0515).
ALIAS_WALK_CALL = 0x1075beca    # the call of the liveness walk, one stack argument: the function
ALIAS_WALK = 0x107778c7
ALIAS_INSTRUCTION = 0x10777a39  # mov edx, [esp+14h]; test byte ptr [edx+9], 1: the walk's next instruction
ALIAS_TABLE = 0x108707c4        # by symbol number, an alias symbol's list
ALIAS_COUNT = 0x108707a4        # how many symbols the table has
ALIAS_MAX = 32                  # EH alias symbols kept per function, the rest left out
# a variable: +0 its symbol, none for one of C2's temporaries, +4 its kind, +1Ch its number as tv<n>, +20h its size,
# +28h its offset unless its symbol has it (+18h), +2Ch its alignment's log2 plus 1, +38h its references, +3Ch its
# number in the list; a set: +0 its first word: +0 the number of its bit 0, +4 the next word, +8 32 bits


def build_frame(va):
    """The frame's packing: a "frame refs" line for each function, with the variables in memory in the order its
    instructions refer to them, a "frame" line for each function with any, a "frame var" line for each of
    them in the order they're packed, with the numbers of those live at the same time and, but for an argument's, the
    slots that turned it down, a "frame args" line when the first packing's done, a "frame again" line if it starts
    again without the arguments' slots, followed by a "frame var" line for each variable packed again, a "frame packed"
    line for each slot as packed if the slots are then sorted, and a "frame slot" line for each slot with its offset and
    its variables, in the order the offsets are given, highest first. And, from the liveness walk just before the
    packing, a "frame alias" line for each EH alias symbol its calls have, with how many and its variables."""
    c = NearCode(va)
    site = {}
    fmt_frame = c.string("C2LOG:\tframe %s\n")
    fmt_refs = c.string("C2LOG:\tframe refs %s:")
    fmt_var = c.string("C2LOG:\tframe var id=%d ")
    fmt_numbers = c.string(" size=%d align=%d refs=%d kind=%d live:")
    fmt_id = c.string(" %d")
    fmt_refused = c.string(" refused:")
    fmt_too_big = c.string(" size:%d")
    fmt_live = c.string(" live:%d")
    fmt_args = c.string("C2LOG:\tframe args offered=%d taken=%d bytes=%d ebp=%d\n")
    fmt_again = c.string("C2LOG:\tframe again\n")
    fmt_packed = c.string("C2LOG:\tframe packed %d size=%d refs=%d key=%d:")
    fmt_slot = c.string("C2LOG:\tframe slot %d offset=%d size=%d refs=%d key=%d:")
    fmt_space = c.string(" ")
    fmt_member = c.string("[id=%d offset=%d size=%d]")
    fmt_packed_member = c.string("[id=%d size=%d]")
    fmt_s = c.string("%s")
    fmt_tv = c.string("tv%d")
    newline = c.string("\n")
    while c.here() & 3:
        c.raw(0)
    sorting = c.here()                          # nonzero while the slots have no offsets yet
    c.raw(0, 0, 0, 0)
    walking = c.here()                          # nonzero while a "frame refs" line is open
    c.raw(0, 0, 0, 0)
    started = c.here()                          # nonzero while a "frame var" line is open
    c.raw(0, 0, 0, 0)
    while c.here() & 15:
        c.raw(0)

    def log(fmt, arguments):
        c.raw(0x68); c.abs(fmt)                 # push fmt
        c.call(LOG)
        c.raw(0x83, 0xc4, 4 * arguments + 4)    # add esp, ...

    def skip_without_log(label):
        c.raw(0x83, 0x3d); c.abs(FILE); c.raw(0x00)     # cmp [file], 0
        c.short_jump(0x74, label)               # je

    def each_bit(name, body):
        """esi = a set's first word: runs body with eax = the number of each bit set in it; uses ebx"""
        c.label(f"{name}_word")
        c.raw(0x85, 0xf6)                       # test esi, esi
        c.short_jump(0x74, f"{name}_end")       # je
        c.raw(0x33, 0xdb)                       # xor ebx, ebx
        c.label(f"{name}_bit")
        c.raw(0x8b, 0x46, 0x08)                 # mov eax, [esi+8]
        c.raw(0x0f, 0xa3, 0xd8)                 # bt eax, ebx
        c.short_jump(0x73, f"{name}_next")      # jnc
        c.raw(0x8b, 0x06)                       # mov eax, [esi]
        c.raw(0x03, 0xc3)                       # add eax, ebx
        body()
        c.label(f"{name}_next")
        c.raw(0x43)                             # inc ebx
        c.raw(0x83, 0xfb, 0x20)                 # cmp ebx, 32
        c.short_jump(0x72, f"{name}_bit")       # jb
        c.raw(0x8b, 0x76, 0x04)                 # mov esi, [esi+4]
        c.short_jump(0xeb, f"{name}_word")
        c.label(f"{name}_end")

    # eax = a variable: prints its symbol's name, as the listing does, or tv<n> for one of C2's own temporaries
    site["name"] = c.here()
    c.raw(0x8b, 0x08)                           # mov ecx, [eax]
    c.raw(0x85, 0xc9)                           # test ecx, ecx
    c.short_jump(0x74, "name_temporary")        # je
    c.raw(0x56)                                 # push esi
    c.raw(0x8b, 0xf1)                           # mov esi, ecx
    c.call(NAME_TEXT)
    c.raw(0x5e)                                 # pop esi
    c.raw(0x50)                                 # push eax
    log(fmt_s, 1)
    c.raw(0xc3)                                 # ret
    c.label("name_temporary")
    c.raw(0xff, 0x70, 0x1c)                     # push [eax+1Ch]
    log(fmt_tv, 1)
    c.raw(0xc3)                                 # ret

    def slot_numbers():
        """edi = a slot: pushes its key, references and size, for a line's start; the caller pushes the rest"""
        c.raw(0x8b, 0x47, 0x0c)                 # mov eax, [edi+0Ch]
        c.raw(0x69, 0xc0, 0xe8, 0x03, 0x00, 0x00)   # imul eax, eax, 1000
        c.raw(0x8b, 0x4f, 0x08)                 # mov ecx, [edi+8]
        c.raw(0x85, 0xc9)                       # test ecx, ecx
        c.raw(0x74, 0x03)                       # je over the division
        c.raw(0x99)                             # cdq
        c.raw(0xf7, 0xf9)                       # idiv ecx
        c.raw(0x50)                             # push eax
        c.raw(0xff, 0x77, 0x0c)                 # push [edi+0Ch]
        c.raw(0xff, 0x77, 0x08)                 # push [edi+8]

    # edi = a slot: prints its variables, each with its number, offset and size, and ends the line
    site["members"] = c.here()
    c.raw(0x53)                                 # push ebx
    c.raw(0x56)                                 # push esi
    c.raw(0x55)                                 # push ebp
    c.raw(0x8b, 0x37)                           # mov esi, [edi]        ; the set of its variables
    c.raw(0x85, 0xf6)                           # test esi, esi
    c.short_jump(0x74, "members_end")           # je
    c.raw(0x8b, 0x36)                           # mov esi, [esi]

    def member():
        c.raw(0x8b, 0x0d); c.abs(FRAME_BY_ID)   # mov ecx, [by id]
        c.raw(0x8b, 0x2c, 0x81)                 # mov ebp, [ecx+eax*4]  ; the variable
        log(fmt_space, 0)
        c.raw(0x8b, 0xc5)                       # mov eax, ebp
        c.call(site["name"])
        c.raw(0xff, 0x75, 0x20)                 # push [ebp+20h]        ; its size
        c.raw(0x83, 0x3d); c.abs(sorting); c.raw(0x00)  # cmp [sorting], 0
        c.short_jump(0x74, "member_placed")     # je
        c.raw(0xff, 0x75, 0x3c)                 # push [ebp+3Ch]
        log(fmt_packed_member, 2)
        c.short_jump(0xeb, "member_done")
        c.label("member_placed")
        c.raw(0x8b, 0x45, 0x00)                 # mov eax, [ebp]
        c.raw(0x85, 0xc0)                       # test eax, eax
        c.short_jump(0x74, "member_own")        # je
        c.raw(0x80, 0x7d, 0x04, 0x04)           # cmp byte ptr [ebp+4], 4
        c.short_jump(0x75, "member_own")        # jne
        c.raw(0xff, 0x70, 0x18)                 # push [eax+18h]        ; its symbol's offset
        c.short_jump(0xeb, "member_print")
        c.label("member_own")
        c.raw(0xff, 0x75, 0x28)                 # push [ebp+28h]        ; its own
        c.label("member_print")
        c.raw(0xff, 0x75, 0x3c)                 # push [ebp+3Ch]
        log(fmt_member, 3)
        c.label("member_done")

    each_bit("members", member)
    log(newline, 0)
    c.raw(0x5d)                                 # pop ebp
    c.raw(0x5e)                                 # pop esi
    c.raw(0x5b)                                 # pop ebx
    c.raw(0xc3)                                 # ret

    # the walk over the function's instructions, [esp+4] = the function: a line with each reference it finds
    site["refs"] = c.here()
    c.raw(0x60)                                 # pushad
    skip_without_log("refs_start")
    c.raw(0x8b, 0x44, 0x24, 0x24)               # mov eax, [esp+24h]    ; the function, past pushad
    c.raw(0x6a, 0x00)                           # push 0
    c.raw(0x8b, 0x00)                           # mov eax, [eax]        ; its symbol
    c.call(SYM_NAME)
    c.raw(0x50)                                 # push eax
    log(fmt_refs, 1)
    c.raw(0xff, 0x05); c.abs(walking)           # inc [walking]
    c.label("refs_start")
    c.raw(0x61)                                 # popad
    c.raw(0xff, 0x74, 0x24, 0x04)               # push [esp+4]
    c.call(FRAME_REFS)                          # which takes it off
    c.raw(0x60)                                 # pushad
    c.raw(0x83, 0x3d); c.abs(walking); c.raw(0x00)  # cmp [walking], 0
    c.short_jump(0x74, "refs_end")              # je
    c.raw(0xff, 0x0d); c.abs(walking)           # dec [walking]
    log(newline, 0)
    c.label("refs_end")
    c.raw(0x61)                                 # popad
    c.raw(0xc2, 0x04, 0x00)                     # ret 4

    # an operand refers to a variable in memory: edx = the variable
    site["ref"] = c.here()
    c.raw(0x60)                                 # pushad
    c.raw(0x83, 0x3d); c.abs(walking); c.raw(0x00)  # cmp [walking], 0
    c.short_jump(0x74, "ref_done")              # je
    c.raw(0x52)                                 # push edx
    log(fmt_space, 0)
    c.raw(0x58)                                 # pop eax
    c.call(site["name"])
    c.label("ref_done")
    c.raw(0x61)                                 # popad
    c.raw(0x8b, 0x02)                           # mov eax, [edx]        ; what was here
    c.raw(0x85, 0xc0)                           # test eax, eax
    c.je(FRAME_REF_NONE)
    c.jmp(FRAME_REF + 6)

    # edi = a variable: a "frame var" line's start, up to its live list; keeps edi
    site["var"] = c.here()
    c.raw(0x53)                                 # push ebx
    c.raw(0x56)                                 # push esi
    c.raw(0xff, 0x77, 0x3c)                     # push [edi+3Ch]
    log(fmt_var, 1)
    c.raw(0x8b, 0xc7)                           # mov eax, edi
    c.call(site["name"])
    c.raw(0x0f, 0xb6, 0x47, 0x04)               # movzx eax, byte ptr [edi+4]   ; kind
    c.raw(0x50)                                 # push eax
    c.raw(0xff, 0x77, 0x38)                     # push [edi+38h]        ; references
    c.raw(0x0f, 0xb6, 0x4f, 0x2c)               # movzx ecx, byte ptr [edi+2Ch]
    c.raw(0x33, 0xc0)                           # xor eax, eax
    c.raw(0x85, 0xc9)                           # test ecx, ecx
    c.raw(0x74, 0x04)                           # je over the shift
    c.raw(0x49)                                 # dec ecx
    c.raw(0x40)                                 # inc eax
    c.raw(0xd3, 0xe0)                           # shl eax, cl
    c.raw(0x50)                                 # push eax              ; alignment
    c.raw(0xff, 0x77, 0x20)                     # push [edi+20h]        ; size
    log(fmt_numbers, 4)
    c.raw(0xa1); c.abs(FRAME_LIVE)              # mov eax, [live]
    c.raw(0x85, 0xc0)                           # test eax, eax
    c.short_jump(0x74, "live_end")              # je
    c.raw(0x8b, 0x4f, 0x3c)                     # mov ecx, [edi+3Ch]
    c.raw(0x8b, 0x34, 0x88)                     # mov esi, [eax+ecx*4]
    c.raw(0x85, 0xf6)                           # test esi, esi
    c.short_jump(0x74, "live_end")              # je
    c.raw(0x8b, 0x36)                           # mov esi, [esi]

    def live():
        c.raw(0x50)                             # push eax
        log(fmt_id, 1)

    each_bit("live", live)
    c.raw(0x5e)                                 # pop esi
    c.raw(0x5b)                                 # pop ebx
    c.raw(0xc3)                                 # ret

    # edi = a variable the packing takes, which isn't an argument: its "frame var" line, left open for the slots that
    # turn it down
    site["taken"] = c.here()
    c.call(site["var"])
    log(fmt_refused, 0)
    c.raw(0xc7, 0x05); c.abs(started); c.raw(1, 0, 0, 0)    # mov [started], 1
    c.raw(0xc3)                                 # ret

    # the packing starts: [esp+4] = the function
    site["pack"] = c.here()
    c.raw(0x60)                                 # pushad
    skip_without_log("pack_done")
    c.raw(0x8b, 0x44, 0x24, 0x24)               # mov eax, [esp+24h]    ; the function, past pushad
    c.raw(0x6a, 0x00)                           # push 0
    c.raw(0x8b, 0x00)                           # mov eax, [eax]        ; its symbol
    c.call(SYM_NAME)
    c.raw(0x50)                                 # push eax
    log(fmt_frame, 1)
    c.label("pack_done")
    c.raw(0x61)                                 # popad
    c.raw(0x83, 0xec, 0x28)                     # sub esp, 28h          ; what was here
    c.raw(0x53)                                 # push ebx
    c.raw(0x55)                                 # push ebp
    c.jmp(FRAME_PACK + 5)

    # FRAME_ARG: an argument gets its slot, [esp+10h] = the argument
    site["arg"] = c.here()
    c.raw(0x60)                                 # pushad
    skip_without_log("arg_done")
    c.raw(0x8b, 0x7c, 0x24, 0x30)               # mov edi, [esp+30h]    ; [esp+10h], past pushad
    c.call(site["var"])
    log(newline, 0)
    c.label("arg_done")
    c.raw(0x61)                                 # popad
    c.raw(0xa1); c.abs(FRAME_FREE)              # mov eax, [free]       ; what was here
    c.jmp(FRAME_ARG + 5)

    # FRAME_HEAD: the next variable that isn't an argument, [esp+10h], in the list's order
    site["head"] = c.here()
    c.raw(0x60)                                 # pushad
    skip_without_log("head_done")
    c.raw(0x8b, 0x7c, 0x24, 0x30)               # mov edi, [esp+30h]    ; [esp+10h], past pushad
    c.call(site["taken"])
    c.label("head_done")
    c.raw(0x61)                                 # popad
    c.raw(0x8b, 0x44, 0x24, 0x14)               # mov eax, [esp+14h]    ; what was here
    c.raw(0x85, 0xc0)                           # test eax, eax
    c.jmp(FRAME_HEAD + 6)

    def refused(name, size, slot, number, twice):
        """a slot that turns the variable down: size:<n> if it's too small for it, else live:<n>, as the variable is
        live with what's in it. After pushad: [esp+size] = the variable's size, [esp+slot] = the slot's +4 and
        [esp+number] = its number; twice when the slot will do at half the variable's size"""
        c.raw(0x60)                             # pushad
        skip_without_log(f"{name}_refused_done")
        c.raw(0x83, 0x3d); c.abs(started); c.raw(0x00)  # cmp [started], 0
        c.short_jump(0x74, f"{name}_refused_done")      # je
        c.raw(0x8b, 0x44, 0x24, size)           # mov eax, [esp+size]   ; the variable's size
        c.raw(0x8b, 0x4c, 0x24, slot)           # mov ecx, [esp+slot]   ; the slot's +4
        c.raw(0x8b, 0x49, 0x04)                 # mov ecx, [ecx+4]      ; its size
        if twice:
            c.raw(0x03, 0xc9)                   # add ecx, ecx
        c.raw(0xff, 0x74, 0x24, number)         # push [esp+number]
        c.raw(0xba); c.abs(fmt_live)            # mov edx, fmt_live
        c.raw(0x3b, 0xc1)                       # cmp eax, ecx
        c.short_jump(0x7e, f"{name}_refused_print")     # jle
        c.raw(0xba); c.abs(fmt_too_big)         # mov edx, fmt_too_big
        c.label(f"{name}_refused_print")
        c.raw(0x52)                             # push edx
        c.call(LOG)
        c.raw(0x83, 0xc4, 0x08)                 # add esp, 8
        c.label(f"{name}_refused_done")
        c.raw(0x61)                             # popad

    # FRAME_ARG_NEXT: an argument's slot turned it down: ebx = its number, esi = its +4, [esp+28h] = the size
    site["arg_next"] = c.here()
    refused("arg", 0x48, 0x04, 0x10, False)
    c.raw(0x43)                                 # inc ebx               ; what was here
    c.raw(0x83, 0xc6, 0x18)                     # add esi, 18h
    c.raw(0x3b, 0xdd)                           # cmp ebx, ebp
    c.jmp(FRAME_ARG_BACK)

    # FRAME_PACK_NEXT, in 107785cc: the slot esi turned it down, ebx = its +4, [esp+18h] = the variable
    site["pack_next"] = c.here()
    c.raw(0x8b, 0x44, 0x24, 0x18)               # mov eax, [esp+18h]    ; the variable
    c.raw(0xff, 0x70, 0x20)                     # push [eax+20h]        ; its size
    refused("slot", 0x20, 0x10, 0x04, True)
    c.raw(0x83, 0xc4, 0x04)                     # add esp, 4
    c.raw(0x8b, 0x44, 0x24, 0x20)               # mov eax, [esp+20h]    ; what was here
    c.raw(0x4e)                                 # dec esi
    c.raw(0x83, 0xeb, 0x18)                     # sub ebx, 18h
    c.jmp(FRAME_PACK_NEXT + 8)

    def end_var(name):
        """ends an open "frame var" line"""
        skip_without_log(f"{name}_ended")
        c.raw(0x83, 0x3d); c.abs(started); c.raw(0x00)  # cmp [started], 0
        c.short_jump(0x74, f"{name}_ended")     # je
        log(newline, 0)
        c.raw(0xc7, 0x05); c.abs(started); c.raw(0, 0, 0, 0)    # mov [started], 0
        c.label(f"{name}_ended")

    # FRAME_ARG_TAKEN: it takes an argument's slot
    site["arg_taken"] = c.here()
    c.raw(0x60)                                 # pushad
    end_var("arg_taken")
    c.raw(0x61)                                 # popad
    c.raw(0x8b, 0x0d); c.abs(FRAME_SLOTS)       # mov ecx, [slots]      ; what was here
    c.jmp(FRAME_ARG_TAKEN + 6)

    # in place of a call of 107785cc: the variable, the bytes so far, the first slot it may have. A variable packed
    # again after "frame again" has had no line yet
    site["pack_one"] = c.here()
    c.raw(0x60)                                 # pushad
    skip_without_log("pack_one_open")
    c.raw(0x83, 0x3d); c.abs(started); c.raw(0x00)  # cmp [started], 0
    c.short_jump(0x75, "pack_one_open")         # jne
    c.raw(0x8b, 0x7c, 0x24, 0x24)               # mov edi, [esp+24h]    ; the variable, past pushad
    c.call(site["taken"])
    c.label("pack_one_open")
    c.raw(0x61)                                 # popad
    for _ in range(3):
        c.raw(0xff, 0x74, 0x24, 0x0c)           # push [esp+0Ch]
    c.call(FRAME_PACK_ONE)
    c.raw(0x60)                                 # pushad
    end_var("pack_one")
    c.raw(0x61)                                 # popad
    c.raw(0xc2, 0x0c, 0x00)                     # ret 0Ch

    # FRAME_FIRST: the first packing's done
    site["first"] = c.here()
    c.raw(0x60)                                 # pushad
    skip_without_log("first_done")
    c.raw(0xff, 0x74, 0x24, 0x44)               # push [esp+44h]        ; [esp+24h], locals through ebp
    c.raw(0xff, 0x74, 0x24, 0x40)               # push [esp+40h]        ; [esp+1Ch], the bytes
    c.raw(0xff, 0x74, 0x24, 0x48)               # push [esp+48h]        ; [esp+20h], how many took an argument's
    c.raw(0xff, 0x74, 0x24, 0x40)               # push [esp+40h]        ; [esp+14h], the arguments' slots offered
    log(fmt_args, 4)
    c.label("first_done")
    c.raw(0x61)                                 # popad
    c.raw(0x8b, 0x6c, 0x24, 0x24)               # mov ebp, [esp+24h]    ; what was here
    c.raw(0x33, 0xdb)                           # xor ebx, ebx
    c.jmp(FRAME_FIRST + 6)

    # FRAME_AGAIN: the slots are thrown away and the packing starts again without the arguments'
    site["again"] = c.here()
    c.raw(0x60)                                 # pushad
    skip_without_log("again_done")
    log(fmt_again, 0)
    c.label("again_done")
    c.raw(0x61)                                 # popad
    c.raw(0x3b, 0xf3)                           # cmp esi, ebx          ; what was here
    c.raw(0x0f, 0x8e); c.rel(FRAME_AGAIN + 8 + 0xcf)    # jle 107775b0
    c.jmp(FRAME_AGAIN + 8)

    # the slots are about to be sorted: as packed, in the order they were made
    site["sort"] = c.here()
    c.raw(0x60)                                 # pushad
    skip_without_log("sort_done")
    c.raw(0x8b, 0x3d); c.abs(FRAME_SLOTS)       # mov edi, [slots]
    c.raw(0x33, 0xed)                           # xor ebp, ebp
    c.raw(0xff, 0x05); c.abs(sorting)           # inc [sorting]
    c.label("sort_slot")
    c.raw(0x3b, 0x2d); c.abs(FRAME_COUNT)       # cmp ebp, [count]
    c.short_jump(0x7d, "sort_end")              # jge
    slot_numbers()
    c.raw(0x55)                                 # push ebp
    log(fmt_packed, 4)
    c.call(site["members"])
    c.raw(0x83, 0xc7, 0x18)                     # add edi, 18h
    c.raw(0x45)                                 # inc ebp
    c.short_jump(0xeb, "sort_slot")
    c.label("sort_end")
    c.raw(0xff, 0x0d); c.abs(sorting)           # dec [sorting]
    c.label("sort_done")
    c.raw(0x61)                                 # popad
    c.jmp(FRAME_SORT)

    # a slot has its offset, and its variables theirs
    site["slot"] = c.here()
    c.raw(0x60)                                 # pushad
    skip_without_log("slot_done")
    c.raw(0x8b, 0x3d); c.abs(FRAME_SLOTS)       # mov edi, [slots]
    c.raw(0x03, 0x7c, 0x24, 0x38)               # add edi, [esp+38h]    ; its place, [esp+18h] past pushad
    slot_numbers()
    c.raw(0xff, 0x74, 0x24, 0x6c)               # push [esp+6Ch]        ; its offset, [esp+40h] past pushad and three
    c.raw(0xff, 0x74, 0x24, 0x4c)               # push [esp+4Ch]        ; its number, [esp+1Ch] past pushad and four
    log(fmt_slot, 5)
    c.call(site["members"])
    c.label("slot_done")
    c.raw(0x61)                                 # popad
    c.raw(0x8b, 0x4c, 0x24, 0x28)               # mov ecx, [esp+28h]    ; what was here
    c.raw(0x8b, 0x74, 0x24, 0x1c)               # mov esi, [esp+1Ch]
    c.jmp(FRAME_SLOT_BACK)

    # The EH alias (docs/symptoms/2026-11-14-0515): the alias symbols, of a call's kind 0Ch operands, whose own list
    # has __$EHRec$, each with how many calls refer to it, collected while the liveness walk goes by the calls and
    # printed as "frame alias" lines once it's done
    while c.here() & 3:
        c.raw(0)
    aliasing = c.here()                         # nonzero while the liveness walk runs
    c.raw(0, 0, 0, 0)
    alias_count = c.here()                      # how many of the table's entries are used
    c.raw(0, 0, 0, 0)
    alias_table = c.here()                      # per alias symbol: its number, how many calls refer to it
    c.raw(*bytes(8 * ALIAS_MAX))
    fmt_alias = c.string("C2LOG:\tframe alias %s: sym=%d calls=%d:")
    fmt_open = c.string(" [")
    fmt_close = c.string(" ]")
    fmt_number = c.string("=%d")
    ehrec = c.string("__$EHRec$")

    # eax = a variable of an alias: " name=its number", if it's in memory or has a number in the list
    site["alias_leaf"] = c.here()
    c.raw(0x80, 0x78, 0x04, 0x04)               # cmp byte ptr [eax+4], 4
    c.short_jump(0x74, "alias_leaf_print")      # je
    c.raw(0x83, 0x78, 0x3c, 0x00)               # cmp dword ptr [eax+3Ch], 0
    c.short_jump(0x7c, "alias_leaf_end")        # jl
    c.label("alias_leaf_print")
    c.raw(0x50)                                 # push eax
    log(fmt_space, 0)
    c.raw(0x8b, 0x04, 0x24)                     # mov eax, [esp]
    c.call(site["name"])
    c.raw(0x58)                                 # pop eax
    c.raw(0xff, 0x70, 0x3c)                     # push [eax+3Ch]
    log(fmt_number, 1)
    c.label("alias_leaf_end")
    c.raw(0xc3)                                 # ret

    # eax = an alias symbol's number: its variables, a group's in brackets
    site["alias_members"] = c.here()
    c.raw(0x60)                                 # pushad
    c.raw(0x8b, 0x0d); c.abs(ALIAS_TABLE)       # mov ecx, [table]
    c.raw(0x8b, 0x1c, 0x81)                     # mov ebx, [ecx+eax*4]  ; its list
    c.label("alias_member")
    c.raw(0x85, 0xdb)                           # test ebx, ebx
    c.short_jump(0x74, "alias_members_end")     # je
    c.raw(0x8b, 0x43, 0x04)                     # mov eax, [ebx+4]      ; the variable
    c.raw(0x80, 0x78, 0x04, 0x0c)               # cmp byte ptr [eax+4], 0Ch
    c.short_jump(0x74, "alias_group")           # je
    c.call(site["alias_leaf"])
    c.short_jump(0xeb, "alias_member_next")
    c.label("alias_group")
    c.raw(0x8b, 0x70, 0x34)                     # mov esi, [eax+34h]    ; the group's list
    log(fmt_open, 0)
    c.label("alias_group_member")
    c.raw(0x85, 0xf6)                           # test esi, esi
    c.short_jump(0x74, "alias_group_end")       # je
    c.raw(0x8b, 0x46, 0x04)                     # mov eax, [esi+4]
    c.call(site["alias_leaf"])
    c.raw(0x8b, 0x36)                           # mov esi, [esi]
    c.short_jump(0xeb, "alias_group_member")
    c.label("alias_group_end")
    log(fmt_close, 0)
    c.label("alias_member_next")
    c.raw(0x8b, 0x1b)                           # mov ebx, [ebx]
    c.short_jump(0xeb, "alias_member")
    c.label("alias_members_end")
    c.raw(0x61)                                 # popad
    c.raw(0xc3)                                 # ret

    # eax = an alias symbol's number: counted in the table if its own list has __$EHRec$
    site["alias_check"] = c.here()
    c.raw(0x60)                                 # pushad
    c.raw(0x8b, 0xe8)                           # mov ebp, eax
    c.raw(0x8b, 0x0d); c.abs(ALIAS_TABLE)       # mov ecx, [table]
    c.raw(0x8b, 0x1c, 0x81)                     # mov ebx, [ecx+eax*4]
    c.label("alias_check_node")
    c.raw(0x85, 0xdb)                           # test ebx, ebx
    c.short_jump(0x74, "alias_check_end")       # je
    c.raw(0x8b, 0x43, 0x04)                     # mov eax, [ebx+4]
    c.raw(0x80, 0x78, 0x04, 0x0c)               # cmp byte ptr [eax+4], 0Ch
    c.short_jump(0x74, "alias_check_next")      # je
    c.raw(0x8b, 0x30)                           # mov esi, [eax]        ; its symbol
    c.raw(0x85, 0xf6)                           # test esi, esi
    c.short_jump(0x74, "alias_check_next")      # je
    c.raw(0x53)                                 # push ebx
    c.raw(0x55)                                 # push ebp
    c.call(NAME_TEXT)
    c.raw(0x5d)                                 # pop ebp
    c.raw(0x5b)                                 # pop ebx
    c.raw(0x8b, 0xf0)                           # mov esi, eax
    c.raw(0xbf); c.abs(ehrec)                   # mov edi, ehrec
    c.raw(0xb9, 10, 0, 0, 0)                    # mov ecx, 10
    c.raw(0xf3, 0xa6)                           # repe cmpsb
    c.short_jump(0x74, "alias_check_found")     # je
    c.label("alias_check_next")
    c.raw(0x8b, 0x1b)                           # mov ebx, [ebx]
    c.short_jump(0xeb, "alias_check_node")
    c.label("alias_check_found")
    c.raw(0x8b, 0x0d); c.abs(alias_count)       # mov ecx, [count]
    c.raw(0x33, 0xd2)                           # xor edx, edx
    c.label("alias_check_seen")
    c.raw(0x3b, 0xd1)                           # cmp edx, ecx
    c.short_jump(0x7d, "alias_check_new")       # jge
    c.raw(0x39, 0x2c, 0xd5); c.abs(alias_table)     # cmp [table+edx*8], ebp
    c.short_jump(0x74, "alias_check_count")     # je
    c.raw(0x42)                                 # inc edx
    c.short_jump(0xeb, "alias_check_seen")
    c.label("alias_check_new")
    c.raw(0x83, 0xf9, ALIAS_MAX)                # cmp ecx, ALIAS_MAX
    c.short_jump(0x7d, "alias_check_end")       # jge                   ; no room: left out
    c.raw(0x89, 0x2c, 0xcd); c.abs(alias_table)     # mov [table+ecx*8], ebp
    c.raw(0xc7, 0x04, 0xcd); c.abs(alias_table + 4); c.raw(0, 0, 0, 0)  # mov [table+ecx*8+4], 0
    c.raw(0xff, 0x05); c.abs(alias_count)       # inc [count]
    c.raw(0x8b, 0xd1)                           # mov edx, ecx
    c.label("alias_check_count")
    c.raw(0xff, 0x04, 0xd5); c.abs(alias_table + 4)     # inc [table+edx*8+4]
    c.label("alias_check_end")
    c.raw(0x61)                                 # popad
    c.raw(0xc3)                                 # ret

    # esi = an instruction's first operand: each kind 0Ch operand's alias symbol, checked
    site["alias_operands"] = c.here()
    c.label("alias_operand")
    c.raw(0x85, 0xf6)                           # test esi, esi
    c.short_jump(0x74, "alias_operands_end")    # je
    c.raw(0x80, 0x7e, 0x08, 0x0c)               # cmp byte ptr [esi+8], 0Ch
    c.short_jump(0x75, "alias_operand_next")    # jne
    c.raw(0x8b, 0x46, 0x18)                     # mov eax, [esi+18h]    ; its symbol's number
    c.raw(0x3b, 0x05); c.abs(ALIAS_COUNT)       # cmp eax, [symbols]
    c.short_jump(0x73, "alias_operand_next")    # jae
    c.call(site["alias_check"])
    c.label("alias_operand_next")
    c.raw(0x8b, 0x36)                           # mov esi, [esi]
    c.short_jump(0xeb, "alias_operand")
    c.label("alias_operands_end")
    c.raw(0xc3)                                 # ret

    # ALIAS_INSTRUCTION: the next instruction of the walk, [esp+14h]: a call's operands, as 10777fc5 takes them
    site["alias_instruction"] = c.here()
    c.raw(0x60)                                 # pushad
    skip_without_log("alias_instruction_done")
    c.raw(0x83, 0x3d); c.abs(aliasing); c.raw(0x00)     # cmp [aliasing], 0
    c.short_jump(0x74, "alias_instruction_done")    # je
    c.raw(0x8b, 0x7c, 0x24, 0x34)               # mov edi, [esp+34h]    ; [esp+14h], past pushad
    c.raw(0xf6, 0x47, 0x09, 0x01)               # test byte ptr [edi+9], 1
    c.short_jump(0x74, "alias_instruction_done")    # je
    c.raw(0x80, 0x7f, 0x08, 0x0f)               # cmp byte ptr [edi+8], 0Fh
    c.short_jump(0x74, "alias_instruction_call")    # je
    c.raw(0x81, 0x7f, 0x04, 0xa2, 0x01, 0, 0)   # cmp dword ptr [edi+4], 1A2h
    c.short_jump(0x75, "alias_instruction_done")    # jne
    c.label("alias_instruction_call")
    c.raw(0x8b, 0x77, 0x28)                     # mov esi, [edi+28h]
    c.call(site["alias_operands"])
    c.raw(0x8b, 0x77, 0x2c)                     # mov esi, [edi+2Ch]
    c.call(site["alias_operands"])
    c.label("alias_instruction_done")
    c.raw(0x61)                                 # popad
    c.raw(0x8b, 0x54, 0x24, 0x14)               # mov edx, [esp+14h]    ; what was here
    c.raw(0xf6, 0x42, 0x09, 0x01)               # test byte ptr [edx+9], 1
    c.jmp(ALIAS_INSTRUCTION + 8)

    # in place of the call of the liveness walk, [esp+4] = the function: a "frame alias" line for each EH alias found
    site["alias_walk"] = c.here()
    c.raw(0xc7, 0x05); c.abs(alias_count); c.raw(0, 0, 0, 0)    # mov [count], 0
    c.raw(0xc7, 0x05); c.abs(aliasing); c.raw(1, 0, 0, 0)       # mov [aliasing], 1
    c.raw(0xff, 0x74, 0x24, 0x04)               # push [esp+4]
    c.call(ALIAS_WALK)                          # which takes it off
    c.raw(0x60)                                 # pushad
    c.raw(0xc7, 0x05); c.abs(aliasing); c.raw(0, 0, 0, 0)       # mov [aliasing], 0
    skip_without_log("alias_walk_done")
    c.raw(0x8b, 0x6c, 0x24, 0x24)               # mov ebp, [esp+24h]    ; the function, past pushad
    c.raw(0x33, 0xff)                           # xor edi, edi
    c.label("alias_walk_entry")
    c.raw(0x3b, 0x3d); c.abs(alias_count)       # cmp edi, [count]
    c.short_jump(0x7d, "alias_walk_done")       # jge
    c.raw(0xff, 0x34, 0xfd); c.abs(alias_table + 4)     # push [table+edi*8+4]  ; the calls
    c.raw(0xff, 0x34, 0xfd); c.abs(alias_table)         # push [table+edi*8]    ; the symbol's number
    c.raw(0x6a, 0x00)                           # push 0
    c.raw(0x8b, 0x45, 0x00)                     # mov eax, [ebp]        ; the function's symbol
    c.call(SYM_NAME)
    c.raw(0x50)                                 # push eax
    log(fmt_alias, 3)
    c.raw(0x8b, 0x04, 0xfd); c.abs(alias_table)         # mov eax, [table+edi*8]
    c.call(site["alias_members"])
    log(newline, 0)
    c.raw(0x47)                                 # inc edi
    c.short_jump(0xeb, "alias_walk_entry")
    c.label("alias_walk_done")
    c.raw(0x61)                                 # popad
    c.raw(0xc2, 0x04, 0x00)                     # ret 4
    c.finish()
    return c, site


def patch_frame(image):
    """The frame packing's hooks, in a section of their own (.c2frm), apart from the others: says where."""
    va = add_section(image, b".c2frm", FRAME_SIZE)
    c, site = build_frame(va)
    if len(c.b) > FRAME_SIZE:
        sys.exit("the frame packing hooks don't fit")
    o = image.offset(va)
    image.data[o:o + len(c.b)] = c.b
    image.jump(FRAME_REFS_CALL, 0xe8, site["refs"], b"\xe8" + struct.pack("<i", FRAME_REFS - FRAME_REFS_CALL - 5))
    image.jump(FRAME_REF, 0xe9, site["ref"], b"\x8b\x02\x85\xc0\x74\x08")
    image.jump(FRAME_PACK, 0xe9, site["pack"], b"\x83\xec\x28\x53\x55")
    image.jump(FRAME_SORT_CALL, 0xe8, site["sort"], b"\xe8" + struct.pack("<i", FRAME_SORT - FRAME_SORT_CALL - 5))
    image.jump(FRAME_SLOT, 0xe9, site["slot"], b"\x8b\x4c\x24\x28\x8b\x74\x24\x1c")
    image.jump(FRAME_ARG, 0xe9, site["arg"], b"\xa1" + struct.pack("<I", FRAME_FREE))
    image.jump(FRAME_HEAD, 0xe9, site["head"], b"\x8b\x44\x24\x14\x85\xc0")
    image.jump(FRAME_ARG_NEXT, 0xe9, site["arg_next"], b"\x43\x83\xc6\x18\x3b\xdd")
    image.jump(FRAME_ARG_TAKEN, 0xe9, site["arg_taken"], b"\x8b\x0d" + struct.pack("<I", FRAME_SLOTS))
    for at in FRAME_PACK_CALLS:
        image.jump(at, 0xe8, site["pack_one"], b"\xe8" + struct.pack("<i", FRAME_PACK_ONE - at - 5))
    image.jump(FRAME_PACK_NEXT, 0xe9, site["pack_next"], b"\x8b\x44\x24\x20\x4e\x83\xeb\x18")
    image.jump(FRAME_FIRST, 0xe9, site["first"], b"\x8b\x6c\x24\x24\x33\xdb")
    image.jump(FRAME_AGAIN, 0xe9, site["again"], b"\x3b\xf3\x0f\x8e\xcf\x00\x00\x00")
    image.jump(ALIAS_WALK_CALL, 0xe8, site["alias_walk"],
               b"\xe8" + struct.pack("<i", ALIAS_WALK - ALIAS_WALK_CALL - 5))
    image.jump(ALIAS_INSTRUCTION, 0xe9, site["alias_instruction"], b"\x8b\x54\x24\x14\xf6\x42\x09\x01")
    image.add_relocations(c.fix)
    return f"frame packing hooks {len(c.b):x} bytes at {va:x}"


# ---- the blocks' frequencies (cl 13): its own section, after .c2frm --------------------------------------------------
# For each function the inliner looks at (1076fc15, which then lists the call sites and scores them), 1076ff1a estimates
# how often each block runs, in FREQUENCY_ONEs for once per call (freq_propagate, 10770099: a test splits what reaches
# it equally between its exits, a loop's header has ten times what enters it, and, but for a loop C2 marks irreducible,
# as every `for` with an increment is, its exits get back what entered it). A call site's weight is its cost over its
# block's frequency (inl_score_site, 10771671).
FREQUENCY_SIZE = 0x10000    # the section these hooks have, added after the image's last: the code, then from
FREQUENCY_CODE = 0x1000     # here room for a function's name, undecorated, and from
FREQUENCY_SCRATCH = 0x3000  # here for what undecorating it takes
UNDNAME = 0x1084c11c        # IAT: __unDName(buffer, name, its length, alloc, free, flags), which SYM_NAME has
UNDNAME_LENGTH = 0x101f     # undecorate a C++ name (1079cbfd), into a buffer of its own, with C2's pool 6 to allocate
UNDNAME_FLAGS = 0x1800
FREQUENCY_CALL = 0x1076fc85 # 1076fc15's call of the estimate, eax = edi = the function: [0] its symbol, [8] its blocks
FREQUENCY = 0x1076ff1a
# a block: +0 the next, +8 the edges in (+4 the next, +8 where from), +0Ch the edges out (+0 the next, +0Ch where to,
# +18h the edge's frequency, a qword), +1Ch its first tuple (+0 the next, word +14h its line), +9Ch its loop, word
# +0A4h its number, +0B8h its frequency, a qword. A loop: +8 the loop round it, +14h its first block, +18h its last,
# +48h its flags, 1 if it's irreducible (its first block in the layout doesn't dominate a latch).


def build_frequency(va, cave_site):
    """A "freq" line names the function, and a "freq block" line follows for each block, in the layout's order, with
    its first source line, its frequency, its loop's first and last block, flags and the loop round it, and its edges
    out, each with its frequency, and in. frequency is the cave's, which prints a frequency."""
    c = NearCode(va)
    site = {}
    fmt_function = c.string("C2LOG:\tfreq %s\n")
    empty = c.string("")
    fmt_block = c.string("C2LOG:\tfreq block=%d line=%d freq=")
    fmt_loop = c.string(" loop=%d..%d flags=%x outer=%d")
    fmt_out = c.string(" ->")
    fmt_edge = c.string(" %d:")
    fmt_in = c.string(" <-")
    fmt_from = c.string(" %d")
    newline = c.string("\n")
    while c.here() & 3:
        c.raw(0)
    scratch_next = c.here()                     # where __unDName's next allocation goes
    c.raw(0, 0, 0, 0)
    buffer, scratch = va + FREQUENCY_CODE, va + FREQUENCY_SCRATCH
    while c.here() & 15:
        c.raw(0)

    def log(fmt, arguments):
        c.raw(0x68); c.abs(fmt)                 # push fmt
        c.call(LOG)
        c.raw(0x83, 0xc4, 4 * arguments + 4)    # add esp, ...

    # __unDName's allocator, cdecl, [esp+4] = the size: from the scratch room, which each name starts again, or 0
    site["alloc"] = c.here()
    c.raw(0x8b, 0x44, 0x24, 0x04)               # mov eax, [esp+4]
    c.raw(0x83, 0xc0, 0x03)                     # add eax, 3
    c.raw(0x83, 0xe0, 0xfc)                     # and eax, -4
    c.raw(0x8b, 0x0d); c.abs(scratch_next)      # mov ecx, [next]
    c.raw(0x03, 0xc1)                           # add eax, ecx
    c.raw(0x3d); c.abs(va + FREQUENCY_SIZE)     # cmp eax, the section's end
    c.short_jump(0x77, "alloc_none")            # ja
    c.raw(0xa3); c.abs(scratch_next)            # mov [next], eax
    c.raw(0x8b, 0xc1)                           # mov eax, ecx
    c.raw(0xc3)                                 # ret
    c.label("alloc_none")
    c.raw(0x33, 0xc0)                           # xor eax, eax
    site["free"] = c.here()                     # and its free, which leaves it all to the next name
    c.raw(0xc3)                                 # ret

    def number(at):
        """eax = the number of the block at [eax + at]"""
        c.raw(0x8b, 0x40, at)                   # mov eax, [eax+at]
        c.raw(0x0f, 0xbf, 0x80, 0xa4, 0, 0, 0)  # movsx eax, word ptr [eax+0A4h]

    site["frequency"] = c.here()
    c.call(FREQUENCY)
    c.raw(0x60)                                 # pushad
    c.raw(0x83, 0x3d); c.abs(FILE); c.raw(0x00) # cmp [file], 0
    c.short_jump(0x74, "done")                  # je
    # the name as SYM_NAME gives it, but a C++ name is undecorated here with room of this section's: in C2's pool, as
    # SYM_NAME has it, it would move what's allocated after it, and the addresses some lines print (a float
    # constant's in a "commute" line)
    c.raw(0x8b, 0x07)                           # mov eax, [edi]        ; the function's symbol
    c.raw(0x8b, 0x48, 0x04)                     # mov ecx, [eax+4]      ; its name
    c.raw(0x85, 0xc9)                           # test ecx, ecx
    c.short_jump(0x74, "unnamed")               # je
    c.raw(0x80, 0x39, 0x3f)                     # cmp byte ptr [ecx], '?'
    c.short_jump(0x74, "decorated")             # je
    c.raw(0x6a, 0x00)                           # push 0
    c.call(SYM_NAME)                            # which a C name costs nothing
    c.short_jump(0xeb, "named")
    c.label("unnamed")
    c.raw(0xb8); c.abs(empty)                   # mov eax, ""
    c.short_jump(0xeb, "named")
    c.label("decorated")
    c.raw(0x51)                                 # push ecx
    c.raw(0xc7, 0x05); c.abs(scratch_next); c.abs(scratch)  # mov [next], scratch
    c.raw(0x68, *struct.pack("<I", UNDNAME_FLAGS))  # push flags
    c.raw(0x68); c.abs(site["free"])            # push free
    c.raw(0x68); c.abs(site["alloc"])           # push alloc
    c.raw(0x68, *struct.pack("<I", UNDNAME_LENGTH))  # push length
    c.raw(0x51)                                 # push ecx              ; the name
    c.raw(0x68); c.abs(buffer)                  # push buffer
    c.raw(0xff, 0x15); c.abs(UNDNAME)           # call [__unDName]
    c.raw(0x83, 0xc4, 0x18)                     # add esp, 18h
    c.raw(0x59)                                 # pop ecx
    c.raw(0x85, 0xc0)                           # test eax, eax
    c.short_jump(0x74, "decorated_only")        # je
    c.raw(0x80, 0x38, 0x00)                     # cmp byte ptr [eax], 0
    c.short_jump(0x75, "named")                 # jne
    c.label("decorated_only")
    c.raw(0x8b, 0xc1)                           # mov eax, ecx
    c.label("named")
    c.raw(0x50)                                 # push eax
    log(fmt_function, 1)
    c.raw(0x8b, 0x3c, 0x24)                     # mov edi, [esp]        ; pushad's
    c.raw(0x8b, 0x47, 0x08)                     # mov eax, [edi+8]
    c.raw(0x8b, 0x30)                           # mov esi, [eax]        ; its first block
    c.label("block")
    c.raw(0x85, 0xf6)                           # test esi, esi
    c.short_jump(0x74, "done")                  # je
    # the line of the first of its first 16 tuples that has one, as the line in its file
    c.raw(0x33, 0xd2)                           # xor edx, edx
    c.raw(0x8b, 0x46, 0x1c)                     # mov eax, [esi+1Ch]
    c.raw(0xb9, 16, 0, 0, 0)                    # mov ecx, 16
    c.label("line")
    c.raw(0x85, 0xc0)                           # test eax, eax
    c.short_jump(0x74, "line_done")             # je
    c.raw(0x0f, 0xb7, 0x50, 0x14)               # movzx edx, word ptr [eax+14h]
    c.raw(0x85, 0xd2)                           # test edx, edx
    c.short_jump(0x75, "line_found")            # jne
    c.raw(0x8b, 0x00)                           # mov eax, [eax]
    c.raw(0x49)                                 # dec ecx
    c.short_jump(0x75, "line")                  # jne
    c.short_jump(0xeb, "line_done")
    c.label("line_found")
    c.raw(0x50)                                 # push eax              ; room for the file
    c.raw(0x8b, 0xc4)                           # mov eax, esp
    c.call(SOURCE_LINE)
    c.raw(0x59)                                 # pop ecx
    c.raw(0x8b, 0xd0)                           # mov edx, eax
    c.label("line_done")
    c.raw(0x52)                                 # push edx
    c.raw(0x0f, 0xbf, 0x86, 0xa4, 0, 0, 0)      # movsx eax, word ptr [esi+0A4h]
    c.raw(0x50)                                 # push eax
    log(fmt_block, 2)
    c.raw(0x8d, 0x8e, 0xb8, 0, 0, 0)            # lea ecx, [esi+0B8h]
    c.call(cave_site["frequency"])
    # its loop, if it's in one
    c.raw(0x8b, 0x9e, 0x9c, 0, 0, 0)            # mov ebx, [esi+9Ch]
    c.raw(0x85, 0xdb)                           # test ebx, ebx
    c.short_jump(0x74, "no_loop")               # je
    c.raw(0x83, 0xc9, 0xff)                     # or ecx, -1
    c.raw(0x8b, 0x43, 0x08)                     # mov eax, [ebx+8]      ; the loop round it
    c.raw(0x85, 0xc0)                           # test eax, eax
    c.short_jump(0x74, "outermost")             # je
    number(0x14)
    c.raw(0x8b, 0xc8)                           # mov ecx, eax
    c.label("outermost")
    c.raw(0x51)                                 # push ecx
    c.raw(0xff, 0x73, 0x48)                     # push [ebx+48h]        ; flags
    c.raw(0x8b, 0xc3)                           # mov eax, ebx
    number(0x18)
    c.raw(0x50)                                 # push eax              ; its last block
    c.raw(0x8b, 0xc3)                           # mov eax, ebx
    number(0x14)
    c.raw(0x50)                                 # push eax              ; its first
    log(fmt_loop, 4)
    c.label("no_loop")
    log(fmt_out, 0)
    c.raw(0x8b, 0x5e, 0x0c)                     # mov ebx, [esi+0Ch]
    c.label("out")
    c.raw(0x85, 0xdb)                           # test ebx, ebx
    c.short_jump(0x74, "out_done")              # je
    c.raw(0x8b, 0xc3)                           # mov eax, ebx
    number(0x0c)
    c.raw(0x50)                                 # push eax
    log(fmt_edge, 1)
    c.raw(0x8d, 0x4b, 0x18)                     # lea ecx, [ebx+18h]
    c.call(cave_site["frequency"])
    c.raw(0x8b, 0x1b)                           # mov ebx, [ebx]
    c.short_jump(0xeb, "out")
    c.label("out_done")
    log(fmt_in, 0)
    c.raw(0x8b, 0x5e, 0x08)                     # mov ebx, [esi+8]
    c.label("in")
    c.raw(0x85, 0xdb)                           # test ebx, ebx
    c.short_jump(0x74, "in_done")               # je
    c.raw(0x8b, 0xc3)                           # mov eax, ebx
    number(0x08)
    c.raw(0x50)                                 # push eax
    log(fmt_from, 1)
    c.raw(0x8b, 0x5b, 0x04)                     # mov ebx, [ebx+4]
    c.short_jump(0xeb, "in")
    c.label("in_done")
    log(newline, 0)
    c.raw(0x8b, 0x36)                           # mov esi, [esi]
    c.short_jump(0xeb, "block")
    c.label("done")
    c.raw(0x61)                                 # popad
    c.raw(0xc3)                                 # ret
    c.finish()
    return c, site


def patch_frequency(image, cave_site):
    """The blocks' frequencies' hook, in a section of its own (.c2frq): says where."""
    va = add_section(image, b".c2frq", FREQUENCY_SIZE)
    c, site = build_frequency(va, cave_site)
    if len(c.b) > FREQUENCY_CODE:
        sys.exit("the block frequency hooks don't fit")
    o = image.offset(va)
    image.data[o:o + len(c.b)] = c.b
    image.jump(FREQUENCY_CALL, 0xe8, site["frequency"], b"\xe8" + struct.pack("<i", FREQUENCY - FREQUENCY_CALL - 5))
    image.add_relocations(c.fix)
    return f"block frequency hooks {len(c.b):x} bytes at {va:x}"


class Image:
    """A DLL being patched: its sections, and its relocations, which a patched instruction's operands lose and the
    added code needs."""

    def __init__(self, data):
        self.data = data
        self.pe = struct.unpack_from("<I", data, 0x3c)[0]
        self.optional = self.pe + 24
        self.base = struct.unpack_from("<I", data, self.optional + 28)[0]
        self.directory = self.optional + 96 + 5 * 8

    def sections(self):
        count = struct.unpack_from("<H", self.data, self.pe + 6)[0]
        first = self.optional + struct.unpack_from("<H", self.data, self.pe + 20)[0]
        return [first + i * 40 for i in range(count)]

    def section(self, name):
        for header in self.sections():
            if self.data[header:header + 8].rstrip(b"\0") == name:
                return header

    def offset(self, va):
        rva = va - self.base
        for header in self.sections():
            size, start, raw_size, raw = struct.unpack_from("<IIII", self.data, header + 8)
            if start <= rva < start + raw_size:
                return rva - start + raw
        sys.exit(f"{va:x} isn't in the file")

    def relocation_off(self, va):
        reloc_rva, reloc_size = struct.unpack_from("<II", self.data, self.directory)
        at = self.offset(self.base + reloc_rva)
        end = at + reloc_size
        while at < end:
            page, size = struct.unpack_from("<II", self.data, at)
            for item in range(at + 8, at + size, 2):
                entry = struct.unpack_from("<H", self.data, item)[0]
                if entry >> 12 == 3 and self.base + page + (entry & 0xfff) == va:
                    struct.pack_into("<H", self.data, item, 0)
                    return
            at += size

    def jump(self, va, op, target, expect):
        o = self.offset(va)
        if bytes(self.data[o:o + len(expect)]) != expect:
            sys.exit(f"bytes at {va:x} aren't what's expected")
        for at in range(va + 1, va + len(expect) - 3):
            self.relocation_off(at)
        self.data[o:o + len(expect)] = (bytes([op]) + struct.pack("<i", target - va - 5)).ljust(len(expect), b"\x90")

    def add_relocations(self, fixes):
        """relocations for the added code, in case the DLL isn't loaded at its preferred base: in .reloc's slack"""
        reloc_rva, reloc_size = struct.unpack_from("<II", self.data, self.directory)
        header = self.section(b".reloc")
        raw_size = struct.unpack_from("<I", self.data, header + 16)[0]
        pages = sorted({(v - self.base) & ~0xfff for v in fixes})
        at = self.offset(self.base + reloc_rva) + reloc_size
        start = at - reloc_size
        for page in pages:
            items = [0x3000 | ((v - self.base) & 0xfff) for v in fixes if (v - self.base) & ~0xfff == page]
            if len(items) & 1:
                items.append(0)
            block = struct.pack("<II", page, 8 + 2 * len(items)) + struct.pack(f"<{len(items)}H", *items)
            if at + len(block) - start > raw_size:
                sys.exit(".reloc has no room")
            self.data[at:at + len(block)] = block
            at += len(block)
        struct.pack_into("<I", self.data, self.directory + 4, at - start)
        size = struct.unpack_from("<I", self.data, header + 8)[0]
        struct.pack_into("<I", self.data, header + 8, max(size, at - start))


def patch_vc7(data):
    image = Image(data)
    cave, site = build(BASE + CAVE)
    if any(data[CAVE:CAVE + len(cave.b)]) or CAVE + len(cave.b) > TEXT_END:
        sys.exit("the cave isn't free")
    data[CAVE:CAVE + len(cave.b)] = cave.b

    def le(v):
        return struct.pack("<I", v)

    jump = image.jump
    jump(0x107ba628, 0xe8, site["open"], b"\xe8\x27\x00\x00\x00")
    jump(0x1082d1cb, 0xe9, site["flush"], b"\x83\xc4\x0c\x5e\xc3")
    jump(0x1077178a, 0xe9, site["early"], b"\xa1" + le(INL_S))
    jump(0x1077181c, 0xe9, site["weighted"], b"\x3b\x05" + le(INL_T))
    jump(0x10771a39, 0xe9, site["final"], b"\x8b\x0d" + le(INL_S))
    jump(0x10771550, 0xe9, site["verdict"], b"\x85\xc0\x74\x93\x56")
    jump(CONSTANTS_CALL, 0xe8, site["constants"], b"\xe8" + struct.pack("<i", CONSTANTS_RELEASE - CONSTANTS_CALL - 5))
    jump(CONSTANT_LOOP, 0xe9, site["constant"], b"\x8b\x45\x34\x83\x78\x14\x01")
    jump(COLOUR_START, 0xe9, site["colour"], b"\xa1" + le(0x1086cb68))
    jump(COLOUR_NODE, 0xe9, site["node"], b"\x8b\x45\x40\x3b\xc7")
    jump(COLOUR_PICK, 0xe9, site["pick"], b"\x8b\x44\x24\x20\x8b\x50\x20")
    jump(COLOUR_MEMORY, 0xe9, site["memory"], b"\x8b\x44\x24\x24\x53")
    jump(COLOUR_NONE, 0xe9, site["none"], b"\x8b\xc3\x8b\xcd\xe8" + struct.pack("<i", NO_FREE - COLOUR_NONE - 9))
    jump(COLOUR_LATER, 0xe9, site["later"], b"\x8b\x3d" + le(0x1086e3c0))
    jump(COLOUR_DROPPED, 0xe9, site["dropped"], b"\xf6\x41\x05\x02\x8b\x41\x14")
    for va in REASON_GUARDS:
        o = va - BASE
        if data[o] != 0x75:
            sys.exit(f"{va:x} isn't a jne")
        data[o:o + 2] = b"\x90\x90"

    # the mapped sizes have to cover what's been added
    for header in image.sections():
        name = data[header:header + 8].rstrip(b"\0")
        if name == b".text":
            struct.pack_into("<I", data, header + 8, 0x14b000)
        elif name == b".data":
            struct.pack_into("<I", data, header + 8, 0x33000)
    x87_fix, x87_done = patch_x87_sched(image, site)
    image.add_relocations(cave.fix + x87_fix)
    blocks_done = patch_blocks(image)
    order_done = patch_order(image)
    frame_done = patch_frame(image)
    frequency_done = patch_frequency(image, site)
    return f"cave ends at {cave.here():x}, {x87_done}, {blocks_done}, {order_done}, {frame_done}, {frequency_done}"


# ---- VC6's operand order: its own section, after .c2log -------------------------------------------------------------
# VC6's optimiser (P2\optimize.c) builds the same expression trees: 1071d3dd walks the function's tuples (from
# 1071cd72, the pass with the inliner, and again from 1073e0ee), setting the line, and 1071d4a0 -> 1071d5cd rewrites each
# tree, 1071fd83 ranking a tree's operands and 1071f5e8 the trees its rewrites (1071deee) make again. Both sort an add,
# a multiply, an and, an or, an xor and two others (622, 624, 627-629, 639, 640: cl 13's opcodes less 8; 1071ee60
# says which) with 10725527 (ecx = the list, edx = the comparison 10724175, eax = the list sorted), highest rank first.
# The rank (1071f734) and its hash (1071f7f0) are cl 13's: the same leaf kinds, the same symbol numbers, the same shifts, but
# at +0Ch, with the tree's opcode less 583 (so 39 for an add, 41 for a multiply) where cl 13 adds its opcode less 584.
# A tuple's operands are at +1Ch, a leaf's symbol at +14h and a reference's offset, base and index at +2Ch, +30h and
# +34h; a tuple is kind 12 and up. The float lowering (107651a3) moves a first operand reached through a pointer behind
# a second that isn't, at 1079fce4.
VC6_ORDER_SIZE = 0x1000
VC6_ORDER_LAYOUT = {"symbol": 0x14, "offset": 0x2c, "base": 0x30, "index": 0x34, "operands": 0x1c, "tree": 12,
                    "rank": 0x0c}
VC6_ORDER_OPS = [(608, "cvt"), (610, "neg"), (611, "paren"), (622, "add"), (623, "sub"), (624, "mul"), (627, "and"),
                 (628, "or"), (629, "xor")]
VC6_CURRENT_FUNCTION = 0x107c44bc   # the function being compiled: [0] its symbol
VC6_CURRENT_LINE = 0x107c44b4       # word: the line of the tuple being worked on, in its function, which 1071d3dd sets
VC6_LINE = 0x107c44a8               # and that line counted from the start of the compile, which VC6_SOURCE_LINE takes
VC6_SOURCE_LINE = 0x10717fc9        # ecx = a line, edx = where to put its file: eax = the line in that file
VC6_ORDER_SORT = 0x10725527
VC6_ORDER_SORTS = [(0x1071f712, 6), (0x1071f727, 3), (0x1071fedf, 5)]  # its calls, and the tuple's register there
VC6_ORDER_LOWER = 0x1079fcfd        # 107651a3's call that takes the first operand out (ecx = esi = the tuple, edx = edi
VC6_ORDER_UNLINK = 0x107274da       # = the operand), to put it back last


def build_order_vc6(va, vc6_site):
    """VC6's "commute" and "commute ... lower" lines, as cl 13's, printed with .c2log's own log"""
    c = NearCode(va)
    site = {}
    s = order_strings(c, VC6_ORDER_OPS)
    slot = c.here()
    c.raw(0, 0, 0, 0)                           # the tuple being sorted

    def log(fmt, arguments):
        c.raw(0x68); c.abs(fmt)                 # push fmt
        c.call(vc6_site["log"])
        c.raw(0x83, 0xc4, 4 * arguments + 4)    # add esp, ...

    def skip_without_log(label):
        c.call(vc6_site["opened"])
        c.raw(0x85, 0xc0)                       # test eax, eax
        c.short_jump(0x74, label)               # je

    def name_text(c):
        c.call(VC6_NAME_TEXT)

    order_describe(c, site, log, s, VC6_ORDER_LAYOUT, name_text)

    # ebx = a tuple: the line's start, its function, line and operation
    site["head"] = c.here()
    c.raw(0x0f, 0xb7, 0x0d); c.abs(VC6_CURRENT_LINE)    # movzx ecx, word ptr [line]
    c.raw(0x85, 0xc9)                           # test ecx, ecx
    c.short_jump(0x74, "head_line")             # je
    c.raw(0x8b, 0x0d); c.abs(VC6_LINE)          # mov ecx, [line counted from the start]
    c.raw(0x50)                                 # push eax              ; room for the file
    c.raw(0x8b, 0xd4)                           # mov edx, esp
    c.call(VC6_SOURCE_LINE)
    c.raw(0x59)                                 # pop ecx
    c.raw(0x8b, 0xc8)                           # mov ecx, eax
    c.label("head_line")
    c.raw(0x51)                                 # push ecx              ; the line
    c.raw(0xa1); c.abs(VC6_CURRENT_FUNCTION)    # mov eax, [function]
    c.raw(0x85, 0xc0)                           # test eax, eax
    c.short_jump(0x75, "head_named")            # jne
    c.raw(0xb8); c.abs(s["unknown"])            # mov eax, "?"
    c.short_jump(0xeb, "head_print")
    c.label("head_named")
    c.raw(0x8b, 0x08)                           # mov ecx, [eax]        ; its symbol
    c.call(VC6_SYM_NAME)
    c.label("head_print")
    c.raw(0x50)                                 # push eax
    log(s["head"], 2)
    c.raw(0x8b, 0x43, 0x04)                     # mov eax, [ebx+4]
    c.jmp(site["opname"])

    # the sort, called with ecx = the operand list and edx = the comparison, the tuple in [slot]
    site["sort"] = c.here()
    c.raw(0x60)                                 # pushad
    skip_without_log("sort_before")
    c.raw(0x8b, 0x1d); c.abs(slot)              # mov ebx, [slot]
    c.call(site["head"])
    c.raw(0x8b, 0x74, 0x24, 0x18)               # mov esi, [esp+18h]    ; pushad's ecx, the list
    c.call(site["ranks"])
    log(s["arrow"], 0)
    c.label("sort_before")
    c.raw(0x61)                                 # popad
    c.call(VC6_ORDER_SORT)
    c.raw(0x60)                                 # pushad
    skip_without_log("sort_after")
    c.raw(0x8b, 0x74, 0x24, 0x1c)               # mov esi, [esp+1Ch]    ; pushad's eax, the list sorted
    c.label("sort_operand")
    c.raw(0x85, 0xf6)                           # test esi, esi
    c.short_jump(0x74, "sort_done")             # je
    log(s["space"], 0)
    c.raw(0x8b, 0xc6)                           # mov eax, esi
    c.call(site["describe"])
    c.raw(0x8b, 0x36)                           # mov esi, [esi]
    c.short_jump(0xeb, "sort_operand")
    c.label("sort_done")
    log(s["newline"], 0)
    c.label("sort_after")
    c.raw(0x61)                                 # popad
    c.raw(0xc3)                                 # ret

    # each call of the sort: the tuple, in esi, ebx or ebp, to [slot]
    for at, reg in VC6_ORDER_SORTS:
        site[at] = c.here()
        c.raw(0x89, 0x05 | reg << 3); c.abs(slot)   # mov [slot], reg
        c.jmp(site["sort"])

    # the float lowering: esi = the tuple, edi = its first operand, reached through a pointer, ecx and edx the same
    site["lower"] = c.here()
    c.raw(0x60)                                 # pushad
    skip_without_log("lower_done")
    c.raw(0x8b, 0xde)                           # mov ebx, esi
    c.call(site["head"])
    log(s["lower"], 0)
    c.raw(0x8b, 0xc7)                           # mov eax, edi
    c.call(site["describe"])
    log(s["space"], 0)
    c.raw(0x8b, 0x07)                           # mov eax, [edi]
    c.call(site["describe"])
    log(s["arrow"], 0)
    log(s["space"], 0)
    c.raw(0x8b, 0x07)                           # mov eax, [edi]
    c.call(site["describe"])
    log(s["space"], 0)
    c.raw(0x8b, 0xc7)                           # mov eax, edi
    c.call(site["describe"])
    log(s["newline"], 0)
    c.label("lower_done")
    c.raw(0x61)                                 # popad
    c.jmp(VC6_ORDER_UNLINK)
    c.finish()
    return c, site


def patch_order_vc6(image, vc6_site):
    """VC6's operand order hooks, in a section of their own (.c2ord): says where."""
    va = add_section(image, b".c2ord", VC6_ORDER_SIZE)
    c, site = build_order_vc6(va, vc6_site)
    if len(c.b) > VC6_ORDER_SIZE:
        sys.exit("VC6's operand order hooks don't fit")
    o = image.offset(va)
    image.data[o:o + len(c.b)] = c.b
    for at, _ in VC6_ORDER_SORTS:
        image.jump(at, 0xe8, site[at], b"\xe8" + struct.pack("<i", VC6_ORDER_SORT - at - 5))
    image.jump(VC6_ORDER_LOWER, 0xe8, site["lower"], b"\xe8" + struct.pack("<i", VC6_ORDER_UNLINK - VC6_ORDER_LOWER - 5))
    image.add_relocations(c.fix)
    return f"operand order hooks {len(c.b):x} bytes at {va:x}"


# ---- VC6's block layout: its own section, after .c2ord -------------------------------------------------------------
# VC6's jump optimiser is P2\fg.c, and runs after register allocation as cl 13's does: 1070ea02 runs 1070a5c3(0) and
# 1070ec81 runs 1070a5c3(1) (1070a5fe up to 17 times, cl 13's 1075632d/10755fcc), then the layout pass 10713812 (cl 13's
# 10761e35), then 1071b7d6, which drops the labels nothing jumps to. A tuple has its next at +0, its previous at +0Ch,
# its kind at byte +8 (1Ah a label, 11h a jump: cl 13's less 1), its line at word +10h, counted from the function's
# +24h, and a jump its condition at +24h (0 for a jmp) and its operand at +1Ch, whose +14h is the label's symbol and the
# symbol's +30h the label; a label's symbol is at its +18h, its number in the listing at the symbol's +28h, and its
# jumps are a list at its +1Ch, each node's +0Ch the jump. 10703dac gives a jump a new label (ecx = the jump, edx = the
# label, one stack argument), prepending it to the label's list as cl 13's 10707aa3 does; 1070509e moves all of a
# label's jumps to another (cl 13's 1070c1d2); 107137a6 deletes a range (cl 13's 10753d80).
VC6_BLOCKS_SIZE = 0x1000
VC6_DELETE_RANGE = 0x107137a6   # ecx = the first instruction to delete, edx = the one to stop at
VC6_MERGES = [  # (call, rule, where the jump ending the copy kept is, where the label kept is: past the hook's pushad)
    (0x10746623, "tail", 0x08, None),       # 1074633c (from 10711fe6): two jumps to the same label; ebp = the jump kept
    (0x10771348, "tail", 0x44, 0x10),       # 107711fb (from 107120b9): for a label after a jump or return, the copy
                                            # kept moved to before the label: [esp+20h] its jump, ebx the new label
    (0x107126c8, "sunk", None, None),       # 10712437: a jmp and its label preceded by the same instructions
    (0x10746330, "hoisted", None, None),    # 107462f3 (from 10711883): the same at the start of a jcc's two blocks
    (0x10776d49, "other", None, None),      # 10711bc8, only without /O2, not worked out
    (0x1077693e, "early", None, None),      # 1072a413, before register allocation (from 10728f2e)
]
VC6_TAIL_SWAPPED = 0x10746623   # [esp+40h] there: what 1074633c's 2nd argument points to, 1 if it swapped the copies
# 10713812's first loop: a jump to a later label whose block isn't fallen into gets that block right after it
VC6_PULL = 0x1071394b       # call VC6_MOVE_RANGE: esi = the jump, ebp = its label
VC6_MOVE_RANGE = 0x1074bdd0
VC6_INVERT = 0x10713978     # call VC6_INVERT_JUMP: esi = jcc L1 followed by edi = jmp L2, L2's block to come after it
VC6_INVERT_JUMP = 0x107468b4
# its second loop, for each jmp: a block that isn't fallen into is moved after the jump, or else a short one is copied
VC6_MOVE = 0x10713bc3       # call VC6_INSERT_AFTER: ecx = the jump, edx = its label
VC6_INSERT_AFTER = 0x1071c8b6
VC6_COPY = 0x10713a8d       # neg eax; sbb eax, eax; and eax, 12h: ebx = the cost, eax = /O2, ebp = the label,
VC6_COPY_BACK = 0x10713a94  # [esp+14h] = the jump (VC6 has no rule against calls; a block with an instruction of
                            # kind 13h or 18h is turned down before it's costed, as is every block once one with a
                            # label of kind 53h or 56h has been seen)
# the order of the labels: before the optimiser, after register allocation and before the function is written out
VC6_ORDER_IL = 0x1076e0e2       # call VC6_OPTIMISER, from the driver 1076e010
VC6_OPTIMISER = 0x1071cd72
VC6_ORDER_REGS = 0x1076e119     # call VC6_AFTER_REGS, the first after register allocation
VC6_AFTER_REGS = 0x1070cdb9
VC6_ORDER_FINAL = 0x10716e3d    # call VC6_FINISH, which writes the function out
VC6_FINISH = 0x10717027
VC6_RETARGET = 0x10703dac       # push esi; mov esi, ecx; cmp byte ptr [esi+8], 11h
VC6_RETARGET_BACK = 0x10703db3
VC6_RETARGETS = [  # return address, rule, flags: 1 logged before register allocation too, 2 only if the code differs
    (0x10722127, "known", 1),       # 10721ca6, the optimiser: a jump to a test whose outcome is known on that path goes
                                    # to the outcome, often a new label (a flag set and then tested)
    (0x10706aca, "skip", 0),        # 10706a2d: jcc L1; jmp L2; L1: becomes jncc L2
    (0x10714436, "skip", 0),        # the same in 10713d7a (from 10713cbe, after the layout)
    (0x1070eb2b, "swap", 0),        # 1070ea47 (from 1070ea02): a jcc and the jmp after it swap labels, the condition
    (0x1070eb36, "swap", 0),        # reversed, when the jmp leaves a loop the jcc's label is in
    (0x10711849, "flags", 0),       # 10711775: a jcc to a jcc that the same flags decide goes on to that one's label
    (0x10711879, "flags", 0),
    (0x10711dc9, "thread", 0),      # 10711ca7: a jump to code that's the same as what's before it goes past it
    (0x10712ac6, "over", 0),        # 107128e8: a jcc over one instruction, not worked out further
    (0x107126c4, "sunk", 0),        # the merges, as above
    (0x1074661f, "tail", 0),
    (0x10771358, "tail", 0),
    (0x10771365, "tail", 0),
    (0x1071398a, "invert", 0),      # the layout's inversion: the jcc, then the jmp
    (0x10713997, "invert", 0),
    # VC6_MOVE_REFS moves every jump to one label to another, and what calls it says why
    (0x1074b538, "twin", 0),        # 1074b4e7: a label inside one copy of a tail goes to its twin in the other copy
    # and VC6_DROP_LABEL, which moves them and drops the label, by what calls it
    (0x1070a725, "same", 2),        # 1070a5fe: two labels at the same place
    (0x10776a51, "same", 2),
    (0x107410d7, "same", 2),        # 1074108c (from 1071b6f3, after the layout)
    (0x1070a789, "jump", 0),        # 1070a5fe: a label followed by a jmp: its jumps go to the jmp's label
]
VC6_MOVE_REFS = 0x107050ba      # 1070509e's call to VC6_RETARGET, [esp+10h] = where 1070509e returns to
VC6_DROP_LABEL = 0x10703857     # 1070384f's call to 1070509e, [esp+18h] (from VC6_RETARGET) = where 1070384f returns to


def build_blocks_vc6(va, vc6_site):
    """VC6's "blocks" lines, as cl 13's, printed with .c2log's own log"""
    c = NearCode(va)
    site = {}
    fmt_merge = c.string("C2LOG:\tblocks %s merge %s n=%d lines %d-%d at@%d ->")
    fmt_swapped = c.string(" swapped=%d")
    fmt_pull = c.string("C2LOG:\tblocks %s pull")
    fmt_move = c.string("C2LOG:\tblocks %s move")
    fmt_after = c.string(" after jmp@%d\n")
    fmt_invert = c.string("C2LOG:\tblocks %s invert jcc@%d")
    fmt_to = c.string(" to")
    fmt_copy = c.string("C2LOG:\tblocks %s copy")
    fmt_cost = c.string(" for jmp@%d cost=%d limit=%d call=%d -> %s\n")
    yes = c.string("copied")
    no = c.string("kept")
    fmt_order = c.string("C2LOG:\tblocks %s order %s:")
    regs = c.string("regs")
    il = c.string("il")
    unknown = c.string("?")
    final = c.string("final")
    fmt_block = c.string(" L%d@%d")
    fmt_none = c.string(" -")
    newline = c.string("\n")
    names = {rule: c.string(rule) for _, rule, _, _ in VC6_MERGES}
    fmt_kept = c.string(" kept jmp@%d")
    fmt_retarget = c.string("C2LOG:\tblocks %s retarget %s jmp@%d")
    fmt_caller = c.string("C2LOG:\tblocks %s retarget %x jmp@%d")
    fmt_arrow = c.string(" ->")
    rules = {rule: c.string(rule) for _, rule, _ in VC6_RETARGETS}
    while c.here() & 3:
        c.raw(0)
    callers = c.here()
    for ret, rule, early in VC6_RETARGETS:
        c.raw(*struct.pack("<I", ret)); c.abs(rules[rule]); c.raw(early, 0, 0, 0)
    c.raw(0, 0, 0, 0)
    laying_out = c.here()
    c.raw(0, 0, 0, 0)                           # 1 from VC6_ORDER_IL, 2 from VC6_ORDER_REGS, 0 from VC6_ORDER_FINAL
    chosen = c.here()
    c.raw(0, 0, 0, 0)                           # the retarget line's format

    def log(fmt, arguments):
        c.raw(0x68); c.abs(fmt)                 # push fmt
        c.call(vc6_site["log"])
        c.raw(0x83, 0xc4, 4 * arguments + 4)    # add esp, ...

    def skip_without_log(label):
        c.call(vc6_site["opened"])
        c.raw(0x85, 0xc0)                       # test eax, eax
        c.short_jump(0x74, label)               # je

    def function_name():
        """eax = the name of the function being compiled"""
        c.call(site["function_name"])

    def head(fmt):
        """the line's start, with the function's name"""
        function_name()
        c.raw(0x50)                             # push eax
        log(fmt, 1)

    site["function_name"] = c.here()
    c.raw(0xa1); c.abs(VC6_CURRENT_FUNCTION)    # mov eax, [function]
    c.raw(0x85, 0xc0)                           # test eax, eax
    c.short_jump(0x75, "named_function")        # jne
    c.raw(0xb8); c.abs(unknown)                 # mov eax, "?"
    c.raw(0xc3)                                 # ret
    c.label("named_function")
    c.raw(0x8b, 0x08)                           # mov ecx, [eax]        ; its symbol
    c.call(VC6_SYM_NAME)
    c.raw(0xc3)                                 # ret

    # eax = a line counted from the function's: eax = the line in its file, or 0
    site["source"] = c.here()
    c.raw(0x51)                                 # push ecx
    c.raw(0x52)                                 # push edx
    c.raw(0x85, 0xc0)                           # test eax, eax
    c.short_jump(0x74, "source_none")           # je
    c.raw(0x8b, 0x0d); c.abs(VC6_CURRENT_FUNCTION)  # mov ecx, [function]
    c.raw(0x03, 0x41, 0x24)                     # add eax, [ecx+24h]   ; counted from the compile's start
    c.raw(0x8b, 0xc8)                           # mov ecx, eax
    c.raw(0x50)                                 # push eax              ; room for the file
    c.raw(0x8b, 0xd4)                           # mov edx, esp
    c.call(VC6_SOURCE_LINE)
    c.raw(0x59)                                 # pop ecx
    c.label("source_none")
    c.raw(0x5a)                                 # pop edx
    c.raw(0x59)                                 # pop ecx
    c.raw(0xc3)                                 # ret

    # eax = an instruction: eax = the source line of it or the first one after it that has one, or 0
    site["line"] = c.here()
    c.label("line_loop")
    c.raw(0x85, 0xc0)                           # test eax, eax
    c.short_jump(0x74, "line_end")              # je
    c.raw(0x0f, 0xb7, 0x48, 0x10)               # movzx ecx, word ptr [eax+10h]
    c.raw(0x85, 0xc9)                           # test ecx, ecx
    c.short_jump(0x75, "line_found")            # jne
    c.raw(0x8b, 0x00)                           # mov eax, [eax]
    c.short_jump(0xeb, "line_loop")
    c.label("line_found")
    c.raw(0x8b, 0xc1)                           # mov eax, ecx
    c.jmp(site["source"])
    c.label("line_end")
    c.raw(0xc3)                                 # ret

    # eax = a jump: eax = the label it goes to, or 0
    site["target"] = c.here()
    c.raw(0x80, 0x78, 0x08, 0x11)               # cmp byte ptr [eax+8], 11h
    c.short_jump(0x75, "no_target")             # jne
    c.raw(0x8b, 0x40, 0x1c)                     # mov eax, [eax+1Ch]    ; the operand
    c.raw(0x80, 0x78, 0x08, 0x04)               # cmp byte ptr [eax+8], 4
    c.short_jump(0x75, "no_target")             # jne
    c.raw(0x8b, 0x40, 0x14)                     # mov eax, [eax+14h]    ; its symbol
    c.raw(0x8b, 0x40, 0x30)                     # mov eax, [eax+30h]    ; the label
    c.raw(0xc3)                                 # ret
    c.label("no_target")
    c.raw(0x33, 0xc0)                           # xor eax, eax
    c.raw(0xc3)                                 # ret

    # eax = a label: prints " L<n>@<line>", or " -" for none
    site["block"] = c.here()
    c.raw(0x85, 0xc0)                           # test eax, eax
    c.short_jump(0x74, "no_block")              # je
    c.raw(0x80, 0x78, 0x08, 0x1a)               # cmp byte ptr [eax+8], 1Ah
    c.short_jump(0x75, "no_block")              # jne
    c.raw(0x56)                                 # push esi
    c.raw(0x8b, 0xf0)                           # mov esi, eax
    c.raw(0x8b, 0x00)                           # mov eax, [eax]        ; from the instruction after it
    c.call(site["line"])
    c.raw(0x50)                                 # push eax              ; its first line
    c.raw(0x8b, 0x46, 0x18)                     # mov eax, [esi+18h]    ; its symbol
    c.raw(0xff, 0x70, 0x28)                     # push [eax+28h]        ; its number
    log(fmt_block, 2)
    c.raw(0x5e)                                 # pop esi
    c.raw(0xc3)                                 # ret
    c.label("no_block")
    log(fmt_none, 0)
    c.raw(0xc3)                                 # ret

    # eax = a label: eax = the first instruction after it
    site["first"] = c.here()
    c.raw(0x85, 0xc0)                           # test eax, eax
    c.short_jump(0x74, "first_end")             # je
    c.label("first_loop")
    c.raw(0x8b, 0x00)                           # mov eax, [eax]
    c.raw(0x85, 0xc0)                           # test eax, eax
    c.short_jump(0x74, "first_end")             # je
    c.raw(0xf6, 0x40, 0x09, 0x01)               # test byte ptr [eax+9], 1
    c.short_jump(0x74, "first_loop")            # je
    c.label("first_end")
    c.raw(0xc3)                                 # ret

    # eax = a jump: prints the block it goes to
    site["to"] = c.here()
    c.call(site["target"])
    c.jmp(site["block"])

    # the labels in the order they are, [esp+4] = il, regs or final
    site["order"] = c.here()
    c.raw(0x60)                                 # pushad
    skip_without_log("order_done")
    function_name()
    c.raw(0xff, 0x74, 0x24, 0x24)               # push [esp+24h]        ; il, regs or final: past pushad and ret
    c.raw(0x50)                                 # push eax
    log(fmt_order, 2)
    c.raw(0xa1); c.abs(VC6_CURRENT_FUNCTION)    # mov eax, [function]
    c.raw(0x8b, 0x40, 0x08)                     # mov eax, [eax+8]
    c.raw(0x8b, 0x48, 0x04)                     # mov ecx, [eax+4]
    c.raw(0x8b, 0x79, 0x20)                     # mov edi, [ecx+20h]    ; the exit
    c.raw(0x8b, 0x00)                           # mov eax, [eax]
    c.raw(0x8b, 0x58, 0x1c)                     # mov ebx, [eax+1Ch]    ; the entry
    c.label("order_loop")
    c.raw(0x85, 0xdb)                           # test ebx, ebx
    c.short_jump(0x74, "order_end")             # je
    c.raw(0x80, 0x7b, 0x08, 0x1a)               # cmp byte ptr [ebx+8], 1Ah
    c.short_jump(0x75, "order_next")            # jne
    c.raw(0x8b, 0xc3)                           # mov eax, ebx
    c.call(site["block"])
    c.label("order_next")
    c.raw(0x3b, 0xdf)                           # cmp ebx, edi
    c.short_jump(0x74, "order_end")             # je
    c.raw(0x8b, 0x1b)                           # mov ebx, [ebx]
    c.short_jump(0xeb, "order_loop")
    c.label("order_end")
    log(newline, 0)
    c.label("order_done")
    c.raw(0x61)                                 # popad
    c.raw(0xc2, 0x04, 0x00)                     # ret 4

    def set_laying_out(value):
        c.raw(0xc7, 0x05); c.abs(laying_out); c.raw(value, 0, 0, 0)    # mov [laying_out], value

    site["order_il"] = c.here()
    c.raw(0x68); c.abs(il)                      # push "il"
    c.call(site["order"])
    set_laying_out(1)
    c.jmp(VC6_OPTIMISER)
    site["order_regs"] = c.here()
    c.raw(0x68); c.abs(regs)                    # push "regs"
    c.call(site["order"])
    set_laying_out(2)
    c.jmp(VC6_AFTER_REGS)
    site["order_final"] = c.here()
    set_laying_out(0)
    c.raw(0x68); c.abs(final)                   # push "final"
    c.call(site["order"])
    c.jmp(VC6_FINISH)

    # ebp = a label, edi = another: ZF if the same instruction follows both (eax and ecx kept)
    site["moved"] = c.here()
    c.raw(0x50)                                 # push eax
    c.raw(0x51)                                 # push ecx
    c.raw(0x8b, 0xc5)                           # mov eax, ebp
    c.call(site["first"])
    c.raw(0x8b, 0xc8)                           # mov ecx, eax
    c.raw(0x8b, 0xc7)                           # mov eax, edi
    c.call(site["first"])
    c.raw(0x3b, 0xc1)                           # cmp eax, ecx
    c.raw(0x59)                                 # pop ecx
    c.raw(0x58)                                 # pop eax
    c.raw(0xc3)                                 # ret

    # retarget: [esp] = who calls, ecx = a jump, edx = the label it's to go to
    site["retarget"] = c.here()
    c.raw(0x60)                                 # pushad
    skip_without_log("retarget_done")
    c.raw(0x83, 0x3d); c.abs(laying_out); c.raw(0x00)  # cmp [laying_out], 0
    c.short_jump(0x74, "retarget_done")         # je
    c.raw(0x8b, 0x74, 0x24, 0x18)               # mov esi, [esp+18h]    ; pushad's ecx: the jump
    c.raw(0x8b, 0x7c, 0x24, 0x14)               # mov edi, [esp+14h]    ; pushad's edx: the new label
    c.raw(0x80, 0x7e, 0x08, 0x11)               # cmp byte ptr [esi+8], 11h
    c.short_jump(0x75, "retarget_done")         # jne
    c.raw(0x80, 0x7f, 0x08, 0x1a)               # cmp byte ptr [edi+8], 1Ah
    c.short_jump(0x75, "retarget_done")         # jne
    c.raw(0x8b, 0xc6)                           # mov eax, esi
    c.call(site["target"])
    c.raw(0x3b, 0xc7)                           # cmp eax, edi
    c.short_jump(0x74, "retarget_done")         # je
    c.raw(0x8b, 0xe8)                           # mov ebp, eax          ; the old label
    c.raw(0x8b, 0xc6)                           # mov eax, esi
    c.call(site["line"])
    c.raw(0x50)                                 # push eax
    c.raw(0x8b, 0x44, 0x24, 0x24)               # mov eax, [esp+24h]    ; who calls: past pushad and one
    c.raw(0x3d); c.raw(*struct.pack("<I", VC6_MOVE_REFS))  # cmp eax, VC6_MOVE_REFS
    c.short_jump(0x75, "retarget_caller")       # jne
    c.raw(0x8b, 0x44, 0x24, 0x34)               # mov eax, [esp+34h]    ; who called that
    c.raw(0x3d); c.raw(*struct.pack("<I", VC6_DROP_LABEL))  # cmp eax, VC6_DROP_LABEL
    c.short_jump(0x75, "retarget_caller")       # jne
    c.raw(0x8b, 0x44, 0x24, 0x3c)               # mov eax, [esp+3Ch]    ; and who called that
    c.label("retarget_caller")
    c.raw(0xbb); c.abs(callers)                 # mov ebx, callers
    c.label("retarget_find")
    c.raw(0x8b, 0x0b)                           # mov ecx, [ebx]
    c.raw(0x85, 0xc9)                           # test ecx, ecx
    c.short_jump(0x74, "retarget_unknown")      # je
    c.raw(0x3b, 0xc8)                           # cmp ecx, eax
    c.short_jump(0x74, "retarget_known")        # je
    c.raw(0x83, 0xc3, 0x0c)                     # add ebx, 0Ch
    c.short_jump(0xeb, "retarget_find")
    c.label("retarget_known")
    c.raw(0xf6, 0x43, 0x08, 0x02)               # test byte ptr [ebx+8], 2
    c.short_jump(0x74, "retarget_moves")        # je
    c.call(site["moved"])
    c.short_jump(0x74, "retarget_skip")         # je: the same code
    c.label("retarget_moves")
    c.raw(0x83, 0x3d); c.abs(laying_out); c.raw(0x01)  # cmp [laying_out], 1
    c.short_jump(0x75, "retarget_now")          # jne
    c.raw(0xf6, 0x43, 0x08, 0x01)               # test byte ptr [ebx+8], 1
    c.short_jump(0x75, "retarget_now")          # jne
    c.label("retarget_skip")
    c.raw(0x58)                                 # pop eax               ; the line
    c.short_jump(0xeb, "retarget_done")
    c.label("retarget_now")
    c.raw(0xff, 0x73, 0x04)                     # push [ebx+4]
    c.raw(0xbb); c.abs(fmt_retarget)            # mov ebx, fmt
    c.short_jump(0xeb, "retarget_print")
    c.label("retarget_unknown")
    c.call(site["moved"])
    c.short_jump(0x74, "retarget_skip")         # je: the same code
    c.raw(0x83, 0x3d); c.abs(laying_out); c.raw(0x01)  # cmp [laying_out], 1
    c.short_jump(0x74, "retarget_skip")         # je
    c.raw(0x50)                                 # push eax
    c.raw(0xbb); c.abs(fmt_caller)              # mov ebx, fmt
    c.label("retarget_print")
    c.raw(0x89, 0x1d); c.abs(chosen)            # mov [chosen], ebx
    function_name()
    c.raw(0x50)                                 # push eax
    c.raw(0xff, 0x35); c.abs(chosen)            # push [chosen]
    c.call(vc6_site["log"])
    c.raw(0x83, 0xc4, 0x10)                     # add esp, 10h
    c.raw(0x8b, 0xc5)                           # mov eax, ebp
    c.call(site["block"])
    log(fmt_arrow, 0)
    c.raw(0x8b, 0xc7)                           # mov eax, edi
    c.call(site["block"])
    log(newline, 0)
    c.label("retarget_done")
    c.raw(0x61)                                 # popad
    c.raw(0x56)                                 # what was here: push esi
    c.raw(0x8b, 0xf1)                           # mov esi, ecx
    c.raw(0x80, 0x7e, 0x08, 0x11)               # cmp byte ptr [esi+8], 11h
    c.jmp(VC6_RETARGET_BACK)

    # a merge: [esp+4] = the rule, then pushad's registers: ecx = the first instruction deleted, edx = the one after the
    # last, which is kept (in a tail, the jump, which goes to the other copy)
    site["merge"] = c.here()
    c.raw(0x8b, 0x74, 0x24, 0x20)               # mov esi, [esp+20h]    ; pushad's ecx
    c.raw(0x8b, 0x7c, 0x24, 0x1c)               # mov edi, [esp+1Ch]    ; pushad's edx
    c.raw(0x33, 0xed)                           # xor ebp, ebp          ; how many instructions
    c.raw(0x33, 0xdb)                           # xor ebx, ebx          ; the first line
    c.raw(0x33, 0xd2)                           # xor edx, edx          ; the last
    c.label("merge_loop")
    c.raw(0x85, 0xf6)                           # test esi, esi
    c.short_jump(0x74, "merge_counted")         # je
    c.raw(0x3b, 0xf7)                           # cmp esi, edi
    c.short_jump(0x74, "merge_counted")         # je
    c.raw(0xf6, 0x46, 0x09, 0x01)               # test byte ptr [esi+9], 1   ; an instruction
    c.short_jump(0x74, "merge_lines")           # je
    c.raw(0x45)                                 # inc ebp
    c.label("merge_lines")
    c.raw(0x0f, 0xb7, 0x46, 0x10)               # movzx eax, word ptr [esi+10h]
    c.raw(0x85, 0xc0)                           # test eax, eax
    c.short_jump(0x74, "merge_next")            # je
    c.raw(0x85, 0xdb)                           # test ebx, ebx
    c.short_jump(0x75, "merge_last")            # jne
    c.raw(0x8b, 0xd8)                           # mov ebx, eax
    c.label("merge_last")
    c.raw(0x8b, 0xd0)                           # mov edx, eax
    c.label("merge_next")
    c.raw(0x8b, 0x36)                           # mov esi, [esi]
    c.short_jump(0xeb, "merge_loop")
    c.label("merge_counted")
    c.raw(0x8b, 0xc3)                           # mov eax, ebx
    c.call(site["source"])
    c.raw(0x8b, 0xd8)                           # mov ebx, eax
    c.raw(0x8b, 0xc2)                           # mov eax, edx
    c.call(site["source"])
    c.raw(0x8b, 0xd0)                           # mov edx, eax
    c.raw(0x8b, 0xc7)                           # mov eax, edi
    c.call(site["line"])
    c.raw(0x50)                                 # push eax              ; the kept instruction's line
    c.raw(0x52)                                 # push edx
    c.raw(0x53)                                 # push ebx
    c.raw(0x55)                                 # push ebp
    c.raw(0xff, 0x74, 0x24, 0x14)               # push [esp+14h]        ; the rule: ret, then four
    function_name()
    c.raw(0x50)                                 # push eax
    log(fmt_merge, 6)
    c.raw(0xc3)                                 # ret

    for at, rule, kept, label in VC6_MERGES:
        site["merge", at] = c.here()
        c.raw(0x60)                             # pushad
        skip_without_log("merged_" + hex(at))
        c.raw(0x68); c.abs(names[rule])         # push rule
        c.call(site["merge"])
        c.raw(0x83, 0xc4, 0x04)                 # add esp, 4
        if label is None:
            c.raw(0x8b, 0x44, 0x24, 0x14)       # mov eax, [esp+14h]    ; pushad's edx: the jump kept
            c.call(site["to"])
        else:
            c.raw(0x8b, 0x44, 0x24, label)      # mov eax, [esp+label]
            c.call(site["block"])
        if kept:
            c.raw(0x8b, 0x84, 0x24); c.raw(*struct.pack("<I", kept))  # mov eax, [esp+kept]
            c.call(site["line"])
            c.raw(0x50)                         # push eax
            log(fmt_kept, 1)
        if at == VC6_TAIL_SWAPPED:
            c.raw(0x8b, 0x44, 0x24, 0x64)       # mov eax, [esp+64h]    ; [esp+40h] there, past pushad and ret
            c.raw(0xff, 0x30)                   # push [eax]
            log(fmt_swapped, 1)
        log(newline, 0)
        c.label("merged_" + hex(at))
        c.raw(0x61)                             # popad
        c.jmp(VC6_DELETE_RANGE)

    # pull: esi = a jmp, ebp = its label, whose block comes after the jmp, which goes
    site["pull"] = c.here()
    c.raw(0x60)                                 # pushad
    skip_without_log("pull_done")
    head(fmt_pull)
    c.raw(0x8b, 0xc5)                           # mov eax, ebp
    c.call(site["block"])
    c.raw(0x8b, 0xc6)                           # mov eax, esi
    c.call(site["line"])
    c.raw(0x50)                                 # push eax
    log(fmt_after, 1)
    c.label("pull_done")
    c.raw(0x61)                                 # popad
    c.jmp(VC6_MOVE_RANGE)

    # invert: esi = jcc L1, edi = the jmp L2 after it: jcc becomes the opposite to L2 and the jmp goes to L1
    site["invert"] = c.here()
    c.raw(0x60)                                 # pushad
    skip_without_log("invert_done")
    c.raw(0x8b, 0xc6)                           # mov eax, esi
    c.call(site["line"])
    c.raw(0x50)                                 # push eax
    function_name()
    c.raw(0x50)                                 # push eax
    log(fmt_invert, 2)
    c.raw(0x8b, 0xc6)                           # mov eax, esi
    c.call(site["to"])
    log(fmt_to, 0)
    c.raw(0x8b, 0xc7)                           # mov eax, edi
    c.call(site["to"])
    log(newline, 0)
    c.label("invert_done")
    c.raw(0x61)                                 # popad
    c.jmp(VC6_INVERT_JUMP)

    # move: ecx = a jmp, edx = its label, whose block is put after it
    site["move"] = c.here()
    c.raw(0x60)                                 # pushad
    skip_without_log("move_done")
    c.raw(0x8b, 0x74, 0x24, 0x18)               # mov esi, [esp+18h]    ; pushad's ecx
    c.raw(0x8b, 0x7c, 0x24, 0x14)               # mov edi, [esp+14h]    ; pushad's edx
    head(fmt_move)
    c.raw(0x8b, 0xc7)                           # mov eax, edi
    c.call(site["block"])
    c.raw(0x8b, 0xc6)                           # mov eax, esi
    c.call(site["line"])
    c.raw(0x50)                                 # push eax
    log(fmt_after, 1)
    c.label("move_done")
    c.raw(0x61)                                 # popad
    c.jmp(VC6_INSERT_AFTER)

    # copy: ebx = the cost of the block, eax = /O2, ebp = its label, [esp+14h] = the jmp to it
    site["copy"] = c.here()
    c.raw(0x60)                                 # pushad
    skip_without_log("copy_done")
    head(fmt_copy)
    c.raw(0x8b, 0xc5)                           # mov eax, ebp
    c.call(site["block"])
    c.raw(0x8b, 0x44, 0x24, 0x1c)               # mov eax, [esp+1Ch]    ; pushad's eax: /O2
    c.raw(0xf7, 0xd8)                           # neg eax
    c.raw(0x1b, 0xc0)                           # sbb eax, eax
    c.raw(0x83, 0xe0, 0x12)                     # and eax, 12h
    c.raw(0x83, 0xc0, 0x02)                     # add eax, 2            ; the limit: 20, or 2
    c.raw(0xb9); c.abs(yes)                     # mov ecx, "copied"
    c.raw(0x3b, 0xd8)                           # cmp ebx, eax
    c.short_jump(0x7e, "copy_cheap")            # jle
    c.raw(0xb9); c.abs(no)                      # mov ecx, "kept"
    c.label("copy_cheap")
    c.raw(0x51)                                 # push ecx
    c.raw(0x6a, 0x00)                           # push 0                ; no rule against calls
    c.raw(0x50)                                 # push eax
    c.raw(0x53)                                 # push ebx
    c.raw(0x8b, 0x44, 0x24, 0x44)               # mov eax, [esp+44h]    ; the jmp: 34h past pushad, past four
    c.call(site["line"])
    c.raw(0x50)                                 # push eax
    log(fmt_cost, 5)
    c.label("copy_done")
    c.raw(0x61)                                 # popad
    c.raw(0xf7, 0xd8)                           # what was here: neg eax
    c.raw(0x1b, 0xc0)                           # sbb eax, eax
    c.raw(0x83, 0xe0, 0x12)                     # and eax, 12h
    c.jmp(VC6_COPY_BACK)
    c.finish()
    return c, site


def patch_blocks_vc6(image, vc6_site):
    """VC6's block layout hooks, in a section of their own (.c2blk): says where."""
    va = add_section(image, b".c2blk", VC6_BLOCKS_SIZE)
    c, site = build_blocks_vc6(va, vc6_site)
    if len(c.b) > VC6_BLOCKS_SIZE:
        sys.exit("VC6's block layout hooks don't fit")
    o = image.offset(va)
    image.data[o:o + len(c.b)] = c.b

    def call(va, target, hook):
        image.jump(va, 0xe8, hook, b"\xe8" + struct.pack("<i", target - va - 5))

    for at, _, _, _ in VC6_MERGES:
        call(at, VC6_DELETE_RANGE, site["merge", at])
    call(VC6_PULL, VC6_MOVE_RANGE, site["pull"])
    call(VC6_INVERT, VC6_INVERT_JUMP, site["invert"])
    call(VC6_MOVE, VC6_INSERT_AFTER, site["move"])
    call(VC6_ORDER_IL, VC6_OPTIMISER, site["order_il"])
    call(VC6_ORDER_REGS, VC6_AFTER_REGS, site["order_regs"])
    call(VC6_ORDER_FINAL, VC6_FINISH, site["order_final"])
    image.jump(VC6_RETARGET, 0xe9, site["retarget"], b"\x56\x8b\xf1\x80\x7e\x08\x11")
    image.jump(VC6_COPY, 0xe9, site["copy"], b"\xf7\xd8\x1b\xc0\x83\xe0\x12")
    image.add_relocations(c.fix)
    return f"block layout hooks {len(c.b):x} bytes at {va:x}"


# ---- VC6's scheduler: its own section, after .c2blk ----------------------------------------------------------------
# VC6's list scheduler is cl 13's (P2's 10760964 and its callees), with the same node layout and priority formula. The
# driver 1076e010 runs 10713cbe after the jump optimiser, which calls the scheduler 10714976 (ecx = the function); for
# each region of a block (10714d7c, up to 81 instructions) 1070eebd builds the dependence graph, 10714f6a gives each
# node its priority (the weights picked by the target CPU in 1070ecdd), and 1071586c issues the nodes cycle by cycle,
# 10715a7c (ecx = the cycle) taking them off the ready list, which 107159a9 keeps sorted by priority, a tie going to the
# one first in the block. Its listing prints an instruction with 107a1ad4 (ecx = the instruction), through the printf
# 10781c55 to the FILE* at 107ae3e0, starting another segment unless 107ae3e4 is 107ae5d0, its column at 107c47f0.
VC6_SCHED_SIZE = 0x1000
VC6_SCHED_CALL = 0x10713d00     # call VC6_SCHED: ecx = the function
VC6_SCHED = 0x10714976
VC6_SCHED_REGION_CALL = 0x10714a2c  # call VC6_SCHED_ISSUE: ecx = the region, its first node and its end
VC6_SCHED_ISSUE = 0x1071586c
VC6_SCHED_PICK_CALL = 0x10715972    # call VC6_SCHED_PICK: ecx = the cycle; returns how many it picked
VC6_SCHED_PICK = 0x10715a7c
VC6_SCHED_PICKED = 0x107b1b74   # the nodes it picked
VC6_SCHED_READY = 0x107b1b8c    # the ready list, linked through a node's +10h, sorted by priority
VC6_SCHED_END = 0x107b1b6c      # the region's end, which ends the ready list too
VC6_SCHED_WEIGHTS = 0x107b1a00  # the shifts for each feature of the priority, seven signed words
VC6_SCHED_WIDTH = 0x107b1a08    # how many it issues in a cycle, a word
VC6_OPCODES = 0x246             # machine opcodes are 1 to this less 1; the rest are C2's own
VC6_LIST_FILE = 0x107ae3e0
VC6_LIST_SEGMENT = 0x107ae3e4
VC6_SEGMENT = 0x107ae5d0
VC6_LIST_COLUMN = 0x107c47f0
VC6_LIST_INSTRUCTION = 0x107a1ad4


def build_sched_vc6(va, vc6_site):
    """VC6's "sched", "sched region", "sched node" and "sched cycle" lines, as cl 13's, printed with .c2log's own log"""
    c = NearCode(va)
    site = {}
    fmt_function = c.string("C2LOG:\tsched %s\n")
    fmt_region = c.string("C2LOG:\tsched region weights=%d,%d,%d,%d,%d,%d,%d width=%d\n")
    fmt_node = c.string("C2LOG:\tsched node n=%d prio=%d height=%d succs=%d flags=%x")
    fmt_succ_head = c.string(" succ:")
    fmt_pair = c.string(" %d/%d")
    fmt_number = c.string(" #%d\n")
    fmt_named = c.string(" #%d %s\n")
    fmt_cycle = c.string("C2LOG:\tsched cycle=%d ready:")
    fmt_ready = c.string(" %d/%d@%d")
    fmt_picked_head = c.string(" ->")
    fmt_picked = c.string(" %d")
    newline = c.string("\n")
    names = [(op, c.string(name)) for op, name in VC6_ORDER_OPS]
    while c.here() & 15:
        c.raw(0)
    # the IL operations that can stay in a block as pseudo-ops (a bracket is a paren), named as the "commute" lines name
    # them: (opcode, its name), zero-ended
    op_names = c.here()
    for op, name in names:
        c.raw(*struct.pack("<I", op)); c.abs(name)
    c.raw(0, 0, 0, 0, 0, 0, 0, 0)

    def log(fmt, arguments):
        c.raw(0x68); c.abs(fmt)                 # push fmt
        c.call(vc6_site["log"])
        c.raw(0x83, 0xc4, 4 * arguments + 4)    # add esp, ...

    def start(skip):
        c.raw(0x60)                             # pushad
        c.call(vc6_site["opened"])
        c.raw(0x85, 0xc0)                       # test eax, eax
        c.short_jump(0x74, skip)                # je skip

    # edi = a machine instruction: prints it as the listing would, and a newline, by lending the listing the log's FILE
    site["print"] = c.here()
    c.raw(0xff, 0x35); c.abs(VC6_LIST_FILE)     # push [list file]
    c.raw(0xff, 0x35); c.abs(VC6_LIST_SEGMENT)  # push [its segment]
    c.raw(0xff, 0x35); c.abs(VC6_LIST_COLUMN)   # push [its column]
    c.raw(0xa1); c.abs(VC6_FILE)                # mov eax, [file]
    c.raw(0xa3); c.abs(VC6_LIST_FILE)           # mov [list file], eax
    c.raw(0xa1); c.abs(VC6_SEGMENT)             # mov eax, [segment]
    c.raw(0xa3); c.abs(VC6_LIST_SEGMENT)        # mov [its segment], eax
    c.raw(0xc7, 0x05); c.abs(VC6_LIST_COLUMN); c.raw(0, 0, 0, 0)    # mov [column], 0
    c.raw(0x8b, 0xcf)                           # mov ecx, edi
    c.call(VC6_LIST_INSTRUCTION)
    log(newline, 0)
    c.raw(0x8f, 0x05); c.abs(VC6_LIST_COLUMN)   # pop [column]
    c.raw(0x8f, 0x05); c.abs(VC6_LIST_SEGMENT)  # pop [segment]
    c.raw(0x8f, 0x05); c.abs(VC6_LIST_FILE)     # pop [list file]
    c.raw(0xc3)                                 # ret

    # the function being scheduled: ecx
    site["sched"] = c.here()
    start("no_sched")
    c.raw(0x8b, 0x4c, 0x24, 0x18)               # mov ecx, [esp+18h]    ; pushad's ecx, the function
    c.raw(0x8b, 0x09)                           # mov ecx, [ecx]        ; its symbol
    c.call(VC6_SYM_NAME)
    c.raw(0x50)                                 # push eax
    log(fmt_function, 1)
    c.label("no_sched")
    c.raw(0x61)                                 # popad
    c.jmp(VC6_SCHED)

    # a region's nodes, with their priorities, before they're issued: ecx = the region
    site["sched_region"] = c.here()
    start("no_region")
    c.raw(0x8b, 0x5c, 0x24, 0x18)               # mov ebx, [esp+18h]    ; pushad's ecx, the region
    c.raw(0x0f, 0xbf, 0x05); c.abs(VC6_SCHED_WIDTH)     # movsx eax, word ptr [width]
    c.raw(0x50)                                 # push eax
    c.raw(0x8b, 0x0d); c.abs(VC6_SCHED_WEIGHTS) # mov ecx, [weights]
    for i in reversed(range(7)):
        c.raw(0x0f, 0xbf, 0x41, 2 * i)          # movsx eax, word ptr [ecx+2*i]
        c.raw(0x50)                             # push eax
    log(fmt_region, 8)
    c.raw(0x8b, 0x33)                           # mov esi, [ebx]        ; the first node
    c.label("node")
    c.raw(0x85, 0xf6)                           # test esi, esi
    c.short_jump(0x74, "no_region")
    c.raw(0x3b, 0x73, 0x04)                     # cmp esi, [ebx+4]
    c.short_jump(0x74, "no_region")
    c.raw(0x0f, 0xb6, 0x46, 0x3c)               # movzx eax, byte ptr [esi+3Ch]   ; flags
    c.raw(0x50)                                 # push eax
    c.raw(0x0f, 0xb7, 0x46, 0x22)               # movzx eax, word ptr [esi+22h]   ; successors
    c.raw(0x50)                                 # push eax
    c.raw(0x0f, 0xb7, 0x46, 0x34)               # movzx eax, word ptr [esi+34h]   ; height
    c.raw(0x50)                                 # push eax
    c.raw(0xff, 0x76, 0x28)                     # push [esi+28h]                  ; priority
    c.raw(0x0f, 0xb7, 0x46, 0x36)               # movzx eax, word ptr [esi+36h]   ; place
    c.raw(0x50)                                 # push eax
    log(fmt_node, 5)
    c.raw(0x8b, 0x7e, 0x0c)                     # mov edi, [esi+0Ch]    ; its successors
    c.raw(0x85, 0xff)                           # test edi, edi
    c.short_jump(0x74, "no_successor")
    log(fmt_succ_head, 0)
    c.label("successor")
    c.raw(0x0f, 0xb7, 0x47, 0x14)               # movzx eax, word ptr [edi+14h]   ; latency
    c.raw(0x50)                                 # push eax
    c.raw(0x8b, 0x47, 0x0c)                     # mov eax, [edi+0Ch]
    c.raw(0x0f, 0xb7, 0x40, 0x36)               # movzx eax, word ptr [eax+36h]   ; its place
    c.raw(0x50)                                 # push eax
    log(fmt_pair, 2)
    c.raw(0x8b, 0x3f)                           # mov edi, [edi]
    c.raw(0x85, 0xff)                           # test edi, edi
    c.short_jump(0x75, "successor")
    c.label("no_successor")
    c.raw(0x8b, 0x7e, 0x1c)                     # mov edi, [esi+1Ch]    ; the instruction
    c.raw(0x85, 0xff)                           # test edi, edi
    c.short_jump(0x74, "no_instruction")
    c.raw(0x8b, 0x47, 0x04)                     # mov eax, [edi+4]
    c.raw(0x8d, 0x48, 0xff)                     # lea ecx, [eax-1]
    c.raw(0x81, 0xf9); c.raw(*struct.pack("<I", VC6_OPCODES - 1))   # cmp ecx, VC6_OPCODES - 1
    c.short_jump(0x73, "opcode")                # jae
    c.call(site["print"])
    c.short_jump(0xeb, "next_node")
    c.label("opcode")
    c.raw(0xb9); c.abs(op_names)                # mov ecx, op names
    c.label("op_name")
    c.raw(0x83, 0x39, 0x00)                     # cmp dword ptr [ecx], 0
    c.short_jump(0x74, "op_unnamed")            # je
    c.raw(0x39, 0x01)                           # cmp [ecx], eax
    c.short_jump(0x74, "op_named")              # je
    c.raw(0x83, 0xc1, 0x08)                     # add ecx, 8
    c.short_jump(0xeb, "op_name")
    c.label("op_named")
    c.raw(0xff, 0x71, 0x04)                     # push [ecx+4]          ; its name
    c.raw(0x50)                                 # push eax
    log(fmt_named, 2)
    c.short_jump(0xeb, "next_node")
    c.label("op_unnamed")
    c.raw(0x50)                                 # push eax
    log(fmt_number, 1)
    c.short_jump(0xeb, "next_node")
    c.label("no_instruction")
    log(newline, 0)
    c.label("next_node")
    c.raw(0x8b, 0x36)                           # mov esi, [esi]
    c.short_jump(0xeb, "node")
    c.label("no_region")
    c.raw(0x61)                                 # popad
    c.jmp(VC6_SCHED_ISSUE)

    # a cycle: the ready list, by priority, and the nodes picked from it: ecx = the cycle
    site["sched_pick"] = c.here()
    start("no_ready")
    c.raw(0xff, 0x74, 0x24, 0x18)               # push [esp+18h]        ; pushad's ecx, the cycle
    log(fmt_cycle, 1)
    c.raw(0x8b, 0x35); c.abs(VC6_SCHED_READY)   # mov esi, [ready]
    c.label("ready")
    c.raw(0x85, 0xf6)                           # test esi, esi
    c.short_jump(0x74, "no_ready")
    c.raw(0x3b, 0x35); c.abs(VC6_SCHED_END)     # cmp esi, [end]
    c.short_jump(0x74, "no_ready")
    c.raw(0xff, 0x76, 0x30)                     # push [esi+30h]        ; the cycle it's ready in
    c.raw(0xff, 0x76, 0x2c)                     # push [esi+2Ch]        ; its priority now
    c.raw(0x0f, 0xb7, 0x46, 0x36)               # movzx eax, word ptr [esi+36h]
    c.raw(0x50)                                 # push eax
    log(fmt_ready, 3)
    c.raw(0x8b, 0x76, 0x10)                     # mov esi, [esi+10h]
    c.short_jump(0xeb, "ready")
    c.label("no_ready")
    c.raw(0x61)                                 # popad
    c.call(VC6_SCHED_PICK)
    start("no_picked")
    c.raw(0x8b, 0x5c, 0x24, 0x1c)               # mov ebx, [esp+1Ch]    ; pushad's eax, how many
    log(fmt_picked_head, 0)
    c.raw(0x33, 0xf6)                           # xor esi, esi
    c.label("picked")
    c.raw(0x3b, 0xf3)                           # cmp esi, ebx
    c.short_jump(0x7d, "picked_end")            # jge
    c.raw(0x8b, 0x04, 0xb5); c.abs(VC6_SCHED_PICKED)    # mov eax, [picked + esi*4]
    c.raw(0x0f, 0xb7, 0x40, 0x36)               # movzx eax, word ptr [eax+36h]
    c.raw(0x50)                                 # push eax
    log(fmt_picked, 1)
    c.raw(0x46)                                 # inc esi
    c.short_jump(0xeb, "picked")
    c.label("picked_end")
    log(newline, 0)
    c.label("no_picked")
    c.raw(0x61)                                 # popad
    c.raw(0xc3)                                 # ret
    c.finish()
    return c, site


def patch_sched_vc6(image, vc6_site):
    """VC6's scheduler hooks, in a section of their own (.c2sch): says where."""
    va = add_section(image, b".c2sch", VC6_SCHED_SIZE)
    c, site = build_sched_vc6(va, vc6_site)
    if len(c.b) > VC6_SCHED_SIZE:
        sys.exit("VC6's scheduler hooks don't fit")
    o = image.offset(va)
    image.data[o:o + len(c.b)] = c.b
    for at, target, name in ((VC6_SCHED_CALL, VC6_SCHED, "sched"), (VC6_SCHED_REGION_CALL, VC6_SCHED_ISSUE, "sched_region"),
                             (VC6_SCHED_PICK_CALL, VC6_SCHED_PICK, "sched_pick")):
        image.jump(at, 0xe8, site[name], b"\xe8" + struct.pack("<i", target - at - 5))
    image.add_relocations(c.fix)
    return f"scheduler hooks {len(c.b):x} bytes at {va:x}"


def patch_vc6(data):
    image = Image(data)
    # a section for the hooks, code and data, after the last
    headers = image.sections()
    last = headers[-1]
    new = last + 40
    if any(data[new:new + 40]) or new + 40 > struct.unpack_from("<I", data, image.optional + 60)[0]:
        sys.exit("no room for a section header")
    image_size = struct.unpack_from("<I", data, image.optional + 56)[0]
    if image.base + image_size != VC6_SECTION:
        sys.exit("the image doesn't end where it should")
    file_align = struct.unpack_from("<I", data, image.optional + 36)[0]
    raw = -(-len(data) // file_align) * file_align
    cave, site = build_vc6(VC6_SECTION)
    if len(cave.b) > VC6_FILE - VC6_SECTION:
        sys.exit("the hooks don't fit")
    data.extend(bytes(raw + VC6_SECTION_SIZE - len(data)))
    data[raw:raw + len(cave.b)] = cave.b
    data[new:new + 40] = struct.pack("<8sIIIIIIHHI", b".c2log", VC6_SECTION_SIZE, VC6_SECTION - image.base,
                                     VC6_SECTION_SIZE, raw, 0, 0, 0, 0, 0xe0000020)
    struct.pack_into("<H", data, image.pe + 6, len(headers) + 1)
    struct.pack_into("<I", data, image.optional + 56, image_size + VC6_SECTION_SIZE)

    def le(v):
        return struct.pack("<I", v)

    jump = image.jump
    jump(VC6_CONSTANTS_CALL, 0xe8, site["constants"],
         b"\xe8" + struct.pack("<i", VC6_CONSTANTS_RELEASE - VC6_CONSTANTS_CALL - 5))
    jump(VC6_CONSTANT_LOOP, 0xe9, site["constant"], b"\x8b\x46\x30\x39\x58\x14")
    jump(VC6_COLOUR_START, 0xe9, site["colour"], b"\xb9\x09\x00\x00\x00")
    jump(VC6_COLOUR_NODE, 0xe9, site["node"], b"\x8b\x46\x40\x85\xc0")
    jump(VC6_COLOUR_PICK, 0xe9, site["pick"], b"\x8b\xcf\x6b\xc9\x58")
    jump(VC6_COLOUR_MEMORY, 0xe9, site["memory"], b"\x57\x8b\xd5\x8b\xce")
    jump(VC6_COLOUR_NONE, 0xe9, site["none"],
         b"\x8b\xd7\x8b\xce\xe8" + struct.pack("<i", VC6_NO_FREE - VC6_COLOUR_NONE - 9))
    jump(VC6_COLOUR_LATER, 0xe9, site["later"], b"\x8b\x15" + le(VC6_LIST))
    jump(VC6_BLOCK, 0xe9, site["block"], b"\x0f\xaf\x74\x24\x24")
    jump(VC6_USES, 0xe9, site["uses"], b"\x8b\x48\x18\x8b\x58\x0c")
    jump(VC6_USES_AGAIN, 0xe9, site["uses_again"], b"\x8b\x78\x0c\x80\xe1\xef")
    jump(VC6_LIVE, 0xe9, site["live"], b"\x29\x70\x0c\xeb\xe8")
    jump(VC6_INLINE_START, 0xe9, site["inline"],
         b"\x8b\xce\xe8" + struct.pack("<i", VC6_INLINE_PREPARE - VC6_INLINE_START - 7))
    jump(VC6_INLINE_VERDICT, 0xe9, site["verdict"], b"\x85\xc0\x74\x75\x8b\xd6")
    jump(VC6_INLINE_DONE, 0xe9, site["inlined"], b"\x85\xc0\x8b\xcb\x74\xb9")
    image.add_relocations(cave.fix)
    order_done = patch_order_vc6(image, site)
    blocks_done = patch_blocks_vc6(image, site)
    sched_done = patch_sched_vc6(image, site)
    return f"{len(cave.b):x} bytes of hooks at {VC6_SECTION:x}, {order_done}, {blocks_done}, {sched_done}"


def main():
    src, dst = sys.argv[1:3]
    data = bytearray(open(src, "rb").read())
    have = hashlib.sha256(data).hexdigest()
    if have == SHA256:
        done = patch_vc7(data)
    elif have == VC6_SHA256:
        done = patch_vc6(data)
    else:
        sys.exit(f"unexpected C2.DLL: {have}, wanted VC7's {SHA256} or VC6's {VC6_SHA256}")
    open(dst, "wb").write(data)
    print(f"{dst}: sha256 {hashlib.sha256(data).hexdigest()}, {done}")


main()
