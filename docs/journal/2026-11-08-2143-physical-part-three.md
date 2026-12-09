# CPhysical's released drafts, part three (#6)

**Done.** Took the eleven drafts parts one and two (#975, #1005) left in Physical.cpp. Four match: `ApplySpeed` (547b80)
and `ProcessCollision` (54dfb0), both once `CTimer::SetTimeStep` clamps its parameter in place (PC's `Timer.h` now) and
with ProcessCollision's switch on the vehicle type as an if/else chain and a literal 1.0f for the wheel ratios;
`ApplySoftCollision(CEntity *, ...)` (543890), once its `else` only zeroes the impulse; and `ApplyCollision(CEntity *,
...)` (5435c0) with three unused locals (FAKEMATCH #1153). Three big drafts moved closer: `ProcessCollisionSectorList`
(54ba60, from 4377 differing bytes to 580, all from one reciprocal two bytes longer, with ProcessShiftSectorList's `pList` and a duplicated piece-A test PC has),
`ApplyCollision(CPhysical *, ...)` (548680, now the original's size) and `ApplySoftCollision(CPhysical *, ...)` (54a2c0).
Their comments say what's left. `ApplySpringCollisionAlt`, `ApplySpringDampening`, `ApplySpringDampeningOld` and
`ApplyFriction(CPhysical *, ...)` are unchanged drafts.

**Learned.** See the symptom files of this time: an inline that clamps its parameter keeps an x87 select, a zeroing
`else` without its `return`, a static const in an unrolled loop, and unused locals whose effect depends on their count
past 8. PC's `ProcessCollisionSectorList` tests the first piece type twice where Android tests it once, and zeroes
`nNoOfSoftCollisions` before the collision count's test.

**Next.** `ApplySpringDampeningOld` (544100) is 8 bytes off and can't be accepted until functions.csv's rows at 544100 and
544144 are merged into one of 0x180 bytes. The float operand orders left in the spring functions and the two
`ApplyCollision`/`ApplySoftCollision(CPhysical *)` ped branches look like the same tie as 5435c0's: whatever natural form
fixes #1153 may fix them. `sub_541f40` (filed under Pad.cpp) is SetTimeStep's out-of-line copy, which the new Timer.h form may
now give.
