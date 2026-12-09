# A test or load with no jump after it is the original's `if`, whose arms compile the same

Folded into docs/decompiling.md#tests-and-branches on 2026-11-14.

Family: flow

**Symptom:** the original sets flags and never reads them (`test al, 1` after `rand()`, a bare `fnstsw ax` after the
last compare of a chain), or loads a member it never uses, and the only form that matches is an `if` whose two arms are
the same, so it was tagged FAKEMATCH. `CWeather::AddRain` (72a9a0, #764), `sub_4C8B00` (4c8b00, #1804),
`CTaskUtilityLineUpPedWithCar::GetLocalPositionToOpenCarDoor` (64fc10, #712).

**Try:** read the block log (`blocks <fn> merge ...`). In all three the arms survive the optimiser and register
allocation and are only joined by the cross-jumper afterwards (`merge hoisted n=10` and `n=2` then `merge sunk` of the
two AddParticle calls; `merge sunk lines 1395 -> L@1397` of the two `return false`s; two `merge sunk` sending case 5's
arms into case 0/3's `iOffsetType = 0`), which is too late to delete the compare or the load. A test with no body, a
`?:` with equal arms or a bare statement is gone long before that. So the leftover instruction proves the original had a
test with a body there, and arms that compiled the same: the form isn't a workaround and its tag can go. The same log
settles "two copies of a call" (`CTaskComplexScreamInCarThenLeave::ControlSubTask`, 644360, #984): cl's only tail copy,
`copy L<n> ... cost=<c> limit=20 call=<0|1>`, refuses any block with a call, so two calls in the asm are two in the source.
