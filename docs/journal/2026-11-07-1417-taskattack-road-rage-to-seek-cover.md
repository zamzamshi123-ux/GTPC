# 2026-11-07: TaskAttack.cpp, CTaskComplexRoadRage to CTaskComplexSeekCoverUntilTargetDead

**Done:** part of #254, the seven classes whose constructors sit at 6220a0–622d50: `CTaskComplexRoadRage`,
`CTaskComplexKillAllThreats`, `CTaskComplexKillPedGroupOnFoot`, `CTaskSimpleStealthKill`, `CTaskComplexKillPedFromBoat`,
`CTaskSimpleSetCharIgnoreWeaponRangeFlag::ProcessPed` and `CTaskComplexSeekCoverUntilTargetDead`. 56 of their 58 functions
match, vtables included. `CTaskComplexRoadRage::ControlSubTask` and `CTaskSimpleStealthKill::ProcessPed` are drafts.
`src/Game/Task/TaskAttack.cpp` is new.

**Learned:**
- Android's `== true` on `IsAlive()`, `IsPlayer()`, `MakeAbortable()` and `AffectsPed()` was never in this file's original
  (`test al, al`), as the tables already say for other files.
- The unwind states give the source order of a `switch`'s cases (in `docs/symptoms/`).
- Where Android's code merges two task types into one `case` or uses a `?:` for an argument, the original often has a
  separate `case`, or an `if` with two calls (`KillPedGroupOnFoot::CreateNextSubTask`, `RoadRage::CreateNextSubTask`,
  `RoadRage::CreateFirstSubTask`).
- The original passes `TTaskComplexSeekEntity...::ms_fSlowDownDistance` and `ms_fFollowNodeThresholdHeightChange` where
  Android has `2.0f`, as `TaskPolice.cpp` already does.
- `sub_607a90` is `CPedAcquaintanceScanner::FindClosestAcquaintance`: the only member that takes the scanner and six
  arguments, as `GetNextThreatPed` calls it.

**Decided:**
- `CTaskSimpleLookAbout` moved from `taskallocator.cpp` into `TaskAnims.h` unchanged, as both files need it.
- The labels `fDamage` (`CPedDamageResponseCalculator::ms_fStealthKillDamage`) and
  `?process@CEntitySeekPosCalculatorRadiusAngleOffset@@...` (its `ComputeEntitySeekPos`) failed the name check and were
  renamed to their Itanium names.

**Next:** the rest of #254 is free: `CTaskSimpleFight` through `CTaskComplexDestroyCarArmed`. The two drafts' comments say
what was tried.
