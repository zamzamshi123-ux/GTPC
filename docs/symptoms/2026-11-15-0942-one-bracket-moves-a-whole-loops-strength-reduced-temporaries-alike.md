# One bracket moves a whole loop's strength-reduced temporaries alike

Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.

Family: floats

**Symptom:** a sum's term order depends on two `[tvN+0]` address temporaries' numbers mod 4 (#2579), and the shift
that turns it round turns its neighbours in the same loop too.

**Try:** measure first; it may not be reachable. In `CShadows::CastShadowEntityXY` (7086b0) tvhook shows each of the
three clipping edges' loop pointers made by that loop's strength reduction, and a whole-right-hand-side bracket moves
every temporary of a loop by the same amount: +9 for a bracket in that loop's own body, +3 for one in a later loop's
body, +11 for one in an earlier loop's body, +1 for one before the loops and +12 for one after them. The four wrong list
x sums need their pair moved 1 or 2 (mod 4) relative to the list y pair of the same loop, so no single bracket, and no
number of them, does it; none of the function's 76 single whole-right-hand-side brackets lowered its masked count. A
rank model (term rank = higher operand + 2 x lower + 30h, `[tvN+0]` = (N mod 4) x 4000h + 8, a plain tv 64 x N, a symbol
32 x N, all mod 10000h) reproduced the logged orders and gives the requirement.
`CPedGeometryAnalyser::GetIsLineOfSightClear` (5f5a30) shows the cheap case: its sums need the x/z temporaries at 3 mod
4 and y's elsewhere, and Android's unbracketed `fDot = DotProduct(normals[i], w)` (dropping the bracket kept for #1988)
gives exactly that.
