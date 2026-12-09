# A clamp in two statements tests the low bound first and jumps into the next loop

Folded into docs/decompiling.md#floats on 2026-11-15.

Family: floats

**Symptom:** a clamp before two wrapping loops loads the low bound and compares it with the value (`fld [-25.0]; fcomp
st(1); test ah, 41h; jne`), and the low arm jumps straight into the second loop, then the high bound is compared the same
way. `MIN(25.0f, MAX(-25.0f, x))` gets the comparisons but not the block order (18 bytes), and `MIN(MAX(x, -25.0f), 25.0f)`,
`CMaths::Clamp` and the `if`s with the value on the left are further off. Seen in `CGeneral::LimitRadianAngle` (`53cb50`,
#471).

**Try:** the two macros as two statements, constants first: `x = MAX(-25.0f, x); x = MIN(25.0f, x);`. That matched. In
the other order, `MIN` first, it's 6 bytes off.
