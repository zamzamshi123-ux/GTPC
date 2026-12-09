# 2026-11-13: CTaskSimpleDead::ProcessPed matches (ch14)

**Done** (#239, Game/Task/TaskBasic.cpp): `CTaskSimpleDead::ProcessPed` (630600, 2336 bytes) matches. It was 92
bytes off, all register allocation: `this`, a zero, the mask of `SetUsesCollision(false)` and the shadows' 200 held
by other registers than the original's.

**Learned:** read against the asm statement by statement, one statement wasn't the draft's or Android's: after the
blood pool's position is copied the original subtracts 2000 from `TimeSinceDeath` in place (`sub edx, 7D0h` and a
store back to the slot it was loaded from) and uses the variable from then on, where Android writes
`TimeSinceDeath - 2000` four times. Shared, that difference was a temporary in ebp, and everything else moved round
it (docs/symptoms/2026-11-13-0903-a-difference-stored-back-into-its-variables-slot-is-a-compound-assignment.md).

**Decided:** `TimeSinceDeath -= 2000;` isn't a FAKEMATCH: the store back to the variable's slot is in the binary.
The PR says where it differs from Android's source.

**Next:** the other two drafts of the job, `CPointLights::RenderFogEffect` (7002d0) and
`CPlayerPed::FindWeaponLockOnTarget` (60dc50), read the same way.
