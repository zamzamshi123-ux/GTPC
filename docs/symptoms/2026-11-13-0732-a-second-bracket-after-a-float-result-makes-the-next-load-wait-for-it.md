# A second bracket after a float result makes the next load wait for that result

Folded into docs/decompiling.md#the-scheduler on 2026-11-14.

Family: order

**Symptom:** in a short block (13 scheduler nodes, nowhere near a region break) the original stores a compare's status
word between a quotient's numerator and its denominator (`fld [edi+4] / fsub [esi+4] / fnstsw ax / fld [edi] / test ah,
41h / fsub [esi] / fdivp`), where cl loads and subtracts the denominator first (`fsub [esi+4] / fld [edi] / fsub [esi] /
fnstsw ax / test ah, 41h / fdivp`). `CWorld::GetIsLineOfSightClear` (56a490), 9 bytes, from `float DiCo = (vecEnd.y -
vecStart.y) / (vecEnd.x - vecStart.x);` hoisted above an `if (vecEnd.x > vecStart.x)`.

**Try:** read the block's `sched node` lines. The numerator's `fsub` (n=6) has the denominator's `fld` (n=8) as a
successor at latency 0 and its bracket pseudo-instruction (`#615`, n=7) at latency 3, and the bracket's only successor
is the `fdivp`: so the `fld` is ready at once and goes ahead of the `fnstsw`, which has to wait 4 cycles for the
`fcomp`. The original's order is what the scheduler gives if the `fld` can't issue until the numerator's result is
there (cycle 6: then `fnstsw` at 5, `fld` at 6, `test` and `fsub` at 7). A second pseudo-instruction after the
numerator gives that order (the matching form's own log wasn't read, so the edge it adds is **unconfirmed**): `((vecEnd.y - vecStart.y)) / (vecEnd.x - vecStart.x)` matches, as do `float dy =
(vecEnd.y - vecStart.y);` with `dy / (...)` and `(float)((vecEnd.y - vecStart.y)) / (...)`: a named float local's
value and a `(float)` cast are brackets too (docs/decompiling.md#operand-order), so each of these has two on the
numerator. One bracket in any form doesn't: the plain quotient, both operands in locals initialised without
brackets, the whole quotient bracketed, a cast of the denominator, the variable declared and then assigned (all 9
bytes). Both copies of the statement (one in each arm, merged by cl) have to change: one alone is 135 bytes off.
It's a FAKEMATCH (#1766), as nothing says which of the three the original wrote. `CWorld::ProcessLineOfSight`
(56ba00) has the same statement and the same difference, and takes the same brackets.

So a scheduling difference in a block too short for a region break can still be a count of bracket
pseudo-instructions: not how many come before a break, but how many sit between a float result and the next push on
the x87 stack.
