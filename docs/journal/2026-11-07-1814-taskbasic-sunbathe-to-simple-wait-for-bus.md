# 2026-11-07: TaskBasic.cpp, CTaskComplexSunbathe to CTaskSimpleWaitForBus

**Done:** the fourth part of #239 (`Game/Task/TaskBasic.cpp`), built on #969, #988 and #999: `CTaskComplexSunbathe`,
`CTaskComplexUseEffect`, `CTaskComplexWaitAtAttractor`, `CTaskComplexUseAttractor`, `CTaskComplexWaitForDryWeather`,
`CTaskComplexWaitForBus` and `CTaskSimpleWaitForBus` (`631f80`..`632b30`, clones `6366a0`..`636b40`, virtuals
`638180`..`6389d0`, `6399f0` and `639cb0`). 57 of the 60 functions of those classes match, three are drafts. The ten
inline copies of `CTaskComplexUseEffectRunning` and `CTaskComplexUseEffectSprinting` (`636780`..`636930`) were claimed
with them but left: their only user is `CTaskComplexUseClosestFreeScriptedAttractor::CreateFirstSubTask` (`639530`),
and `cl` emits them only once that is in the file. Both classes are declared in `TaskBasic.h` for it.

**Learned:** two new files in `docs/symptoms/` (a `bool` returned as one expression sets `eax`; `a && b || c` where
Android has parentheses). `sub_632190` is `ShouldLoadSunbatheAnims`, `sub_638290` `CTaskComplexSunbathe::CreateSubTask`
(both called from the class's own functions, with Android's bodies), `dummy_62F2D0` is the out-of-line `IsExtraSunny`
and `dummy_62EB80` `CTaskTimer::GetTimeLeft`. PC's `CreateSubTask` has a `TASK_FINISHED` case, as the heading tasks do.
`CTaskComplexUseEffect::MakeAbortable` needed its squares written y first (FAKEMATCH #1008). The `__clone` and `__getId`
labels of the seven classes (and UseEffectRunning's) failed the name check and were renamed across `asm/` to Itanium names; `__ctor`, `__dtor`
and `__scalar_dtor` ones passed and were left, as #235's alias rows use the two attractor constructors' labels.

**Decided:**
- Drafts: `CTaskComplexSunbathe::ControlSubTask` (`CTaskTimer::Stop`'s reassociated subtraction, as #52 found),
  `CTaskComplexSunbathe::CreateFirstSubTask` (register allocation, one byte) and `CTaskComplexWaitForBus::CreateNextSubTask`
  (the original returns from its first case yet keeps the end's NULL in `edi`, as `CTaskComplexDie::CreateNextSubTask` does).
- `TaskBasic.h` ends with #235's `CTaskComplexWaitAtAttractor`/`UseAttractor`/`UsePairedAttractor` block copied exactly
  (Clone and GetTaskType defined in the .cpp), and `TaskGoTo.h` with its `CTaskComplexGoToAttractor` plus `GetAttractPos`.
  `PedAttractor.h` gets a partial `CPedAttractor` and the manager's methods, in #235's words.

**Next:** the rest of the chunk is free: `CTask_86E1DC` (`632b30`) on, the UseEffectRunning/Sprinting copies
(`636780`..`636930`), the clones from `636b40` and the virtuals from `6389d0` (except `6399f0` and `639cb0`), and
`5f6710`..`5f6930`.
