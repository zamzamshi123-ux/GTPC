# A reciprocal multiplied from memory where the original keeps it on the x87 stack: the vector was zeroed member by member

Folded into docs/decompiling.md#operand-order on 2026-11-14.

Family: floats

**Symptom:** an inlined normalise (`recip = 1.0f / dist; v.x *= recip; v.y *= recip;`) scales y with `fmul [v.y]`,
popping the reciprocal, and jumps over a pop, where the original has `fld v.y; fmul st(1)` and one `fstp st(0)` where the
branches meet; and the squares before it are summed y first for the original's x first. `CRadar::DrawBlips` (588050),
24 bytes in two inlined copies of `LimitRadarPoint`.

**Try:** read the `commute` lines for the vector's numbers. With `radarPt.x = 0.0f; radarPt.y = 0.0f;` at the top of
the function (Android's text) the members are `$9` and `$11`, below the inline's `recip` (`$578`, `$594`), so
`recip * y` has recip first and y is the memory operand. Assigned whole, `radarPt = CVector2D(0.0f, 0.0f);`, the same
two `mov`s come out in the same order, x is `$450` and y `$604`, above recip, and the scaling is the original's: 24
bytes to 8. So a vector the original's code orders after an inline's locals wasn't named member by member ahead of
them. What's left there is the squares (`(mul y y)` e2b0 ahead of `(mul x x)` a8f0): a square hashes `96n + 48` in 16
bits, so y has to be numbered `$683` to `$1132`, a whole-function count (2026-11-13-0440) that 4 to 40 dead inline
probes after the assignment didn't move. The stores with y first, or chained, fix the squares and swap the two `mov`s
(18 bytes), so the source order of two constant stores does show in the asm here.
