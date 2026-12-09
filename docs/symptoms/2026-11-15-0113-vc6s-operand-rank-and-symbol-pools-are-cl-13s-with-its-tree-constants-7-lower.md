# VC6's operand rank and symbol pools are cl 13's, with its tree constants 7 lower

Folded into docs/decompiling.md#vc6s-operand-order on 2026-11-15.

Family: order

**Symptom:** a RenderWare draft (VC6) has a commutative operation's operands the other way round from the SDK object
or the original, and it isn't clear whether cl 13's rank rules (#2355) and pools (#2513) carry over to VC6.

**Try:** they do, number for number, except the constant each tree adds to its hash. Read from VC6's `C2.DLL` (rank
`1071f734`, hash `1071f7f0`, comparison `10724175`, merge sort `10725527`, symbols `10701701`, pools `1071c6fb`,
per-function init `107190df`) and checked by compiling the same tiny files with both logging compilers:

- **Rank** = Sethi-Ullman count << 24 | size << 16 | 16-bit hash, sorted highest first by a stable merge sort (a tie
  keeps the source's order). A constant's high word is 0 and any other leaf's 1. A tree's size is 1 plus its operands'
  sizes (a byte: it wraps at 256), and its count starts at its first operand's and becomes max + 1 when a later operand
  has at least the running count; a call adds 7 to it, which is why a call outranks a product (`805.02b3` against
  `102.006f` for `a * 3 + h(b) + b`).
- **Hash:** a symbol 32 x its number (16 bits, xored with the number >> 11), a C2 temporary 64 x its number, a value
  read through a pointer its offset + 7 + 256 x the pointer's hash (so a pointer symbol counts mod 8, a temporary mod
  4), a tree the sum of its operands' hashes each shifted left by its place in its sorted list, plus the tree's opcode
  less 583: add 39, mul 41, and 44, or 45, xor 46, cvt 25, neg 27, paren 28. cl 13 adds 7 more per tree (add 46, mul 48,
  and 51, or 52, xor 53) and 8 for a reference. So the same operands get the same numbers and majors in both, and the
  hashes differ by exactly 7 per tree and 1 per reference: `[(add _p$$3 #4)+0]` is `102.008f` under VC6 and `102.0096`
  under cl 13, `(mul [_p$$3+0] _a$$2)` `103.60b0` against `103.60b8`.
- **Symbols:** five classes as in cl 13 (C2 temporaries; locals, parameters and inlined calls' parameters; globals and
  statics; a small class; late temporaries), each numbered from pools of 32 taken from one shared counter, the first
  four opened in the order locals 0-31, globals 32-63, temporaries 64-95, small 96-127. A function with 36 float locals
  numbers its parameters last to first (`a1` 1, `a0` 2), its locals by first use from 3 to 31 (`l0`..`l28`), and the next
  local 128, as predicted. Freed numbers are reused (LIFO), as in cl 13.
- **Lowering** (`107651a3`, at `1079fce4`): a float add or multiply whose first operand is read through memory and whose
  second is a register, symbol or address puts the first last, as cl 13's does.

So everything in [Operand order](../decompiling.md#operand-order) about numbers and pools applies to RenderWare; only
compare VC6 hashes with VC6 hashes. Tiny cases and notes: `/home/owner/.cache/gtasa-pc/ida/vc6cs/` (NOTES.md, IDB names).
