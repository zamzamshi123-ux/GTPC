# 2026-11-13: TaskAttack.cpp, two drafts a few instructions off (ch7)

**Done** (#254): two drafts are closer, neither matches yet.

- `CTaskSimpleGangDriveBy::LookForTarget` (627600, 1,312 bytes): 131 lines of diff to 2. The three side styles of its
  switch fall through into each other, each with its own `m_nRequiredAnim == ANIM_STD_NUM` test and a `break`, and share
  the side test after the last; the side test is two ifs; the angle's `ATan2` is a statement of its own ahead of the
  heading's subtraction. What's left is one `mov al, 3; jmp` the original keeps for `DRIVEBY_FIXED_RHS` and cl merges
  into another copy.
- `CTaskComplexKillPedOnFootArmed::ControlSubTask` (62cce0, 1,456 bytes): 125 lines to 4. `pNewSubtask = NULL` for a
  missing or dead target (the original stores it and falls into the shared return), Android's order for the roll
  timer's test (the zero vector is then a temporary of its own, the original's 8 more bytes of frame), and the seek
  case's three creations as an else-if chain, each assigning `pNewSubtask`. What's left is a zero register (ebx) over
  the gun-control case's first half.
- `CTaskSimpleUseGun::ProcessPed` (62a380) matches with its blocked-position flag written the other way round, but it
  needs `CWeaponInfo::GetAnimLoopEnd` in WeaponInfo.h, a shared header, so it goes in a pull request of its own.
- Not changed: `CTaskSimpleFight::ProcessPed` (629920: with `currentCombo` declared before the chainsaw test, as the
  original computes it, the function loses its zero register, as its comment already says),
  `CTaskSimpleFightingControl::MakeAbortable` (61dd00) and `CTaskSimpleStealthKill::ProcessPed` (62e540), whose notes
  stand. `FightStrike` (6240b0) is claimed by another agent.

**Learned** (docs/symptoms/2026-11-13-0551-*): cases that test the same thing and jump to one shared else were written
falling through, and that's also what puts their constant in a register; a probe store tells a zero register that's one
reference short from one that needs another structure.

**Decided:** the probe store stays out of `ControlSubTask`: it's an extra statement the original doesn't have.

**Next:** in `ControlSubTask`, the missing integer zero between the duck task's test and `ChangeFiringTask`; in
`LookForTarget`, why `DRIVEBY_FIXED_RHS` keeps its own copy when `FIXED_BAK` shares the `nChooseFB == 1` arm's.
