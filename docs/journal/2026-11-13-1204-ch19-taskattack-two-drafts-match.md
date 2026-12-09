# 2026-11-13: TaskAttack.cpp, two near-miss drafts match with an arm written twice (ch19)

**Done** (#254):

- `CTaskComplexKillPedOnFootArmed::ControlSubTask` (62cce0) matches, from 4 instructions off: the gun-control case calls
  `ChangeFiringTask(FTASK_END, NULL, NULL, NULL)` from two ifs (the three range tests, then the line of sight) where
  Android has one `||`. FAKEMATCH #2217.
- `CTaskSimpleFightingControl::MakeAbortable` (61dd00) matches, from 37 bytes off: the collision block once for each of
  the vehicle, object and building events. FAKEMATCH #2219.
- `CTaskSimpleGangDriveBy::LookForTarget` (627600) stays 2 instructions off. Its comment has what cross-jumping's code
  says about the copy the original keeps, and nine more case orders that don't give it.
- Not changed: `CTaskSimpleFight::ProcessPed` (629920), `CTaskSimpleStealthKill::ProcessPed` (62e540) and
  `CTaskSimpleFight::FightStrike` (6240b0); only read.

**Learned** (docs/symptoms/2026-11-13-1204-*): register allocation runs before cross-jumping, so an arm the source has
twice counts twice for every range it refers to and leaves one copy in the code: a priority or a constant's weight
that's one reference short, with nothing missing in the code, can be that. And the rule cross-jumping merges by, read
in `C2.DLL`: a copy that starts after a jump always merges, one that's fallen into only above a cost of 20.

**Decided:** both forms are tagged, though MakeAbortable's is decided by the bytes (only three copies match) and may
well be the original's: nothing but the registers shows it, and Android has one body. ControlSubTask's split isn't
decided (1+3, 2+2 and 3+1 all match), and 3+1 was kept as the one that reads best.

**Next:** the same sweep on other drafts whose comments say a range is one reference short or `this` is coloured too
late (#2061's list); `LookForTarget` needs what fell into `DRIVEBY_FIXED_RHS`'s block, or kept the other two copies
off the switch's end label, when cross-jumping ran.
