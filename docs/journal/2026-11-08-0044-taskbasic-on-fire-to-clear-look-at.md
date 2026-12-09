# 2026-11-08: TaskBasic.cpp, CTaskComplexOnFire to CTaskSimpleClearLookAt

**Done:** the seventh part of #239 (`Game/Task/TaskBasic.cpp`), built on #969, #988, #999, #1012, #1031 and #1043:
`CTaskComplexOnFire`, `CTaskSimplePlayerOnFire`, `CTaskSimpleTogglePedThreatScanner::ProcessPed`,
`CTaskSimpleTriggerEvent::ProcessPed`, `CTaskSimpleIKManager` (`CTask_86E358`), `CTaskSimpleIKChain` (`CTask_86DB48`),
`CTaskSimpleIKLookAt` (`CTask_86E37C`), `CTaskSimpleIKPointArm` (`CTask_86E3A4`), `CTaskSimpleTriggerLookAt` and
`CTaskSimpleClearLookAt` (`CTask_86E404`): `633390`..`6346f0`, clones `636e30`..`636f70`, virtuals `639190`..`639510`.
All 71 match, no drafts.

**Learned:** one new file in `docs/symptoms/` (the IK clones pass `""`). The rest were known: `== true` on a bool call
gives `cmp al, 1` (twice), `offsetBoneTag > -1` for `cmp -1 / jle`, an `if`/`else` for `m_endTime` gives the original's two
copies of `ProcessPed`'s tail, and `GetTimeStepInSeconds() * 1000.0f` folds into one multiply by 20 (#578), so
`CTaskSimpleIKChain::ProcessPed` uses `CTimer::GetTimeElapsedInMilliseconds()`, marked with #578. PC's
`CTaskComplexOnFire::CreateNextSubTask` passes `TASK_FINISHED` for both `TASK_COMPLEX_DIE` and the flee, and
`CreateSubTask` has a `TASK_FINISHED` case, as in the other PC tasks. `ComputeFireDamage` reads `ms_fHealthRate` (`86db40`)
rather than a literal 500, and `CreateSubTask` reads `ms_fSafeDistance` (`86db3c`).

**Decided:**
- Placeholders named by Android's source order and their bodies (no callers in asm): `sub_6337D0` is
  `CTaskSimpleTriggerEvent::ProcessPed` (between the threat scanner's `ProcessPed` and the IK manager's constructor, as in
  Android, `AddEvent(*m_pEvent, false)`), `sub_633970`/`sub_6339A0` `CTaskSimpleIKManager::RemoveIKChainTask`/`IsSlotEmpty`,
  `sub_639410` `CTaskSimpleIKManager::BlendOut` (emitted last, as it calls `CTaskSimpleIKChain::BlendOut`, defined later),
  and `sub_634430` `CTaskSimpleIKPointArm::GetPointAtEntity`. #762 had already named the rest of the IK placeholders from
  `IKChain.cpp`'s calls.
- Labels renamed to Itanium names (the name check failed on them): `CTaskSimpleTriggerLookAt__clone` and
  `CTaskSimpleTriggerLookAt__getId`.
- `CTaskSimpleTriggerEvent` is partial: its destructor and `Clone`, inline in Android, are declared only, as they need
  `CEvent` complete in `TaskBasic.h`.
- `Ped.h`'s `0x734`..`0x74c` members are copied from #1044 (`FireDamageMultiplier` is the one used here).

**Next:** the rest of the chunk is free: `635110`, `6356a0` on, the clones from `6371f0`, the virtuals from `6397c0`
(except `6399f0`, `639cb0`, `639e20`..`639f90`), and `5f6710`..`5f6930`.
