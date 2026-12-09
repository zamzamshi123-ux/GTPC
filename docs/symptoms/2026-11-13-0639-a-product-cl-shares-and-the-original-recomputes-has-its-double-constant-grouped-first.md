# A product cl shares and the original recomputes has its double constant grouped first

Folded into docs/decompiling.md#floats on 2026-11-14.

Family: floats

**Symptom:** the draft loads a `double` constant once and keeps a float product on the x87 stack for a later statement
(`fld qword; fmul st(1)` ... `fsubr st(1)`), where the original multiplies by the constant from memory
(`fmul qword ptr [k]`) and computes the product again further down (`fld cos; fmul SIZE`). Stack slots a long way off
swap with it, as the value kept alive changes what the allocator sees: in `CWeaponEffects::Render` (742cf0) the triangle
loop's `fOuterRadius` and the players pointer had each other's slots, 871 bytes of difference in all.

**Try:** write the statement so that the float product isn't a subexpression of it: the constant grouped with one factor
first. `triPts[0].x += fTempPedCos * TEST_EXTRA_TRI_SIZE * 0.1;` holds the float `fTempPedCos * TEST_EXTRA_TRI_SIZE`,
which cl shares with the next statements' `fTempPedCos * TEST_EXTRA_TRI_SIZE`;
`triPts[0].x += TEST_EXTRA_TRI_SIZE * 0.1 * fTempPedCos;` is a `double` product all the way, emits the same three
instructions in the same order (`fld cos; fmul SIZE; fmul qword 0.1`) and shares nothing: 871 bytes to 36, slots
included. Android's source has the folded form of the same grouping (`fTempPedCos * 1.5`, the size times a tenth),
which is what pointed at it. `(double)fTempPedCos * ...` and `fTempPedCos * (double)TEST_EXTRA_TRI_SIZE * 0.1` give the
same bytes; `fTempPedCos * (TEST_EXTRA_TRI_SIZE * 0.1)` doesn't (97 bytes off).
