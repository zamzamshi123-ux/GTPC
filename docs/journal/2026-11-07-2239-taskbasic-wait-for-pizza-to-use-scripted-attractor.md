# 2026-11-07: TaskBasic.cpp, CTaskSimpleWaitForPizza to CTaskComplexUseScriptedAttractor

**Done:** the sixth part of #239 (`Game/Task/TaskBasic.cpp`), built on #969, #988, #999, #1012 and #1031:
`CTaskSimpleWaitForPizza` (`CTask_86E1DC`), `CTaskComplexSequence`, `CTaskSequences`, `CTaskComplexBeInGroup`
(`CTask_86E22C`), `CTaskComplexUsePairedAttractor` (`CTask_86E258`), `CTaskComplexAttractorPartnerWait` (`CTask_86E284`),
`CTaskComplexUseAttractorPartner` (`CTask_86E2B0`) and `CTaskComplexUseScriptedAttractor` (`632b30`..`633390`, clones
`636b40`..`636e30`, virtuals `6389d0`..`639190` and `639e20`..`639f90`). 70 of the 72 claimed match, one is a draft and one
is left in asm.

**Learned:** two new files in `docs/symptoms/` (a constructor defined later in the file still inlines; two calls, not a
ternary argument). Placeholders placed by their callers and Android's order: `sub_632CE0` and `sub_632D50` are
`CTaskComplexSequence`'s `CreateFirstSubTask(CPed *, int &, int &)` and `AddTask(int, CTask *)`, `sub_632e00` is
`CTaskSequences::GetAvailableSlot`, `sub_636BC0` the out-of-line `CTaskComplexSequence::DeRegister`, `sub_633010`/
`sub_6330b0` `CTaskComplexBeInGroup::MonitorMainGroupTask`/`MonitorSecondaryGroupTask` (its `ControlSubTask` calls both),
`dummy_6331F0`/`dummy_633220`/`sub_638ae0`/`sub_638d30` `CTaskComplexUsePairedAttractor`'s `SetPartnership`/
`ClearPartnership`/`SeekPartnership`/`CreateSubTask`, and `sub_5f85a0`/`5f8620`/`5f8650`/`5f86f0`
`CPedGroupIntelligence::GetTaskMain`/`GetTaskSecondary`/`GetTaskSecondarySlot`/`ReportFinishedTask`. PC differs from
Android in places: no `== true` on bool calls, no `iSecondarySlot >= 0` test before `GetTaskSecondary`,
`ReportFinishedTask(pPed, *m_pTaskSecondaryGroup)` rather than the local, `m_iNoOfPairs > 0`, `&ms_effects[i] ==
GetEffect()` the other way round, and an `if`/`else if` for the partner use mode. `CTaskComplexSequence::CreateNextSubTask`
only kept `&iProgress` in `eax` with returns from each branch (`++iProgress`, the repeat modes in an `else`), and
`CTaskComplexUsePairedAttractor::ControlSubTask` needed its switch on `m_pSubTask` rather than on `pReturnTask`.

**Decided:**
- Draft: `CTaskComplexUsePairedAttractor::CreateSubTask` (`638d30`; the original zeroes `eax` before the switch and keeps
  the USE_ATTRACTOR_PARTNER branches' tests apart). `CTaskComplexSequence::Clone` (`5f6710`) stays in asm: it is another
  file's copy, calling the constructor that this file inlines.
- Labels renamed to Itanium names (the name check failed on them): `_currentTaskSequence` to
  `_ZN14CTaskSequences18ms_iActiveSequenceE` (also in the asm of `CRunningScript`'s `GivePedScriptedTask`,
  `ScriptTaskPickUpObject`, `ProcessCommands1400To1499`..`1700To1799`, `2000To2099`, `2100To2199` and `sub_470150`), and
  `CCTaskComplexUseScriptedAttractor__getId`/`CTaskComplexUseScriptedAttractor__clone`.
- `taskallocator.cpp`'s own one-member `CTaskComplexBeInGroup` is gone, as `TaskBasic.h` declares the class now (with
  Android's `GetGroupID`). `PlayerPed.cpp`'s copy stays, as that file doesn't include `TaskBasic.h`.
- Header lines copied from open PRs: `PedIntelligence.h`'s `AddTaskSecondary` as #995's, `PedAttractor.h`'s
  `GetPedUsingEffect` as #992's (and #976's).

**Next:** the rest of the chunk is free: `CTaskComplexOnFire` (`633390`) to `CTaskSimpleClearLookAt` (up to `6346f0`),
`635110`, `6356a0` on, the clones `636e30`..`636f70` and from `6371f0`, the virtuals `639190`..`639510` and from `6397c0`
(except `6399f0`, `639cb0`, `639e20`..`639f90`), and `5f6710`..`5f6930`.
