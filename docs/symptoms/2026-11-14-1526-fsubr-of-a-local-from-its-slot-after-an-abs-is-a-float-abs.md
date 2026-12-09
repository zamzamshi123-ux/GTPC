# `fsubr [x]` after an `fabs` is a float abs, not the double `fabs`

Folded into docs/decompiling.md#floats on 2026-11-15.

Family: floats

**Symptom:** for `x -= abs(a - b)`, the original computes the absolute value first and subtracts it from the local in
memory, `fld [a]; fsub [b]; fabs; fsubr [x]`; the draft, with `fabs(a - b)` (the double one, its result subtracted as a double), loads `x` first
and pops the difference off it, `fld [x]; fld [a]; fsub [b]; fabs; fsubp st(1)`, two bytes longer. The `+=` arm,
`fadd [x]`, is the same either way, as an add's operands are sorted. Seen in `sub_5d8590` (5d8590).

**Try:** `CMaths::Abs(a - b)`; `fabsf(a - b)` and `(float)fabs((double)(a - b))` give the same code. 5d8590 then had
the original's instructions throughout, only its stack slots left.
