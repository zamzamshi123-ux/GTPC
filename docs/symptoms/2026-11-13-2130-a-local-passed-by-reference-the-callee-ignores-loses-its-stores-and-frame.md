# A local passed by reference to a callee in the file that never reads it loses its stores, and the frame shrinks

Folded into docs/decompiling.md#the-stack-frame on 2026-11-14.

Family: calls

**Symptom:** the draft's frame is smaller than the original's (here 0x18 bytes), a local the original stores before a
call is computed on the x87 stack and popped, and the call is handed the address of a local that was never written.
`CTaskSimpleFight::FightStrike` (6240b0): `vecDelta = pColData->m_pSphereArray[j].m_vecCentre - vec;` before
`FightHitPed(pPed, pHitPed, vec, vecDelta, nColPieceType)`. The original stores the difference to a temporary and
copies it into vecDelta with integer moves, and both `GetBoundCentre()` temporaries have slots of their own; the draft
has neither. In the listing, `lea ecx, _vecDelta$[esp+N]` is pushed with no store to it anywhere in the function.

**Try:** look at how the callee uses that parameter. cl 13 records how each function in the file uses each pointer or
reference parameter (docs/symptoms/2026-11-13-0720-*), and FightHitPed (61cba0, matching) never touched `vecDelta`, so
every store to the caller's local was dead. Android's FightHitPed has `CVector vecStrikePos = vecHitPoint + vecDelta;`
(its DWARF has the local with no location): unused, so FightHitPed's code doesn't change, but it reads the parameter,
and FightStrike then keeps vecDelta, its temporary and the frame, and matched as it was. Several agents had tried the
caller's side (a temporary copied in, DotProduct, brackets, `?:`, braces) with no change: the cause is in the callee.
The frame log shows it as a `_vecDelta$` with `refs=1` and an empty `live:` list. A frame-size difference with a local
handed to a function defined above it in the file is worth checking for this before anything else; the other side of
it (a callee whose body lets the caller drop more than the original did) is 2026-11-09-0651-*.
