# 2026-11-08: TaskBasic.cpp, CTaskSimpleWaitUntilLeaderAreaCodesMatch to CTaskComplexUseScriptedBrain

**Done:** the eighth part of #239 (`Game/Task/TaskBasic.cpp`), built on #969, #988, #999, #1012, #1031, #1043 and #1054:
`CTaskSimpleWaitUntilLeaderAreaCodesMatch::MakeAbortable`/`ProcessPed` (`6356a0`, `6356c0`), `CScriptedBrainTaskStore`
(`SetTask` `635720`, `GetTask` `6357c0`, `Clear(CTask *)` `6357f0`, `Clear(CPed *)` `635850`) and
`CTaskComplexUseScriptedBrain` (`6358b0`..`635b60`, its `Clone` `6371f0` and deleting destructor `6397c0`). All 15 match,
no drafts. That's the end of the file's own code: what's left of the chunk is other files' inline copies and `635110`.

**Learned:** two new files in `docs/symptoms/` (a `bool` returned once stays in `bl`; the order of an integer comparison
picks `cmp`'s operand order). Also seen: PC's `Clear(CTask *)` deletes `ms_entries[i].m_pTask` again rather than `pTask`,
and `CreateFirstSubTask` stores `m_pTaskBeingPerformed` in each branch, the NULL one first; `ControlSubTask` tests
`!pTask` first. `CTaskSimplePause`'s constructor is now inline in `TaskBasic.h`, as in Android: `CreateNextSubTask` and
`CreateFirstSubTask` inline it, and `try-func.py --all` still passes for every caller that calls `48e750`.

**Decided:**
- `sub_6357c0` is `CScriptedBrainTaskStore::GetTask` and `sub_6357f0` `Clear(CTask *)`: the destructor and
  `CreateNextSubTask` call `6357f0` where Android calls `Clear(m_pTaskBeingPerformed)`, and `6357c0`'s body is the loop
  `ControlSubTask` inlines, between `SetTask` and `Clear(CTask *)` as in Android's file.
- `CScriptedBrainTaskStore::ms_entries` (`c188f0`) is declared only: its functions reach it at `+0` and `+0xc`, which the
  data check can't place.
- Labels renamed to Itanium names (the name check failed on them): `CTaskComplexUseScriptedBrain__clone`/`__getId`, and
  `CTaskSimplePause`'s `?clone@`/`?getId@`/`?makeAbortable@`/`?processPed@` (`48e780`..`48e830`, `Events.cpp`'s rows),
  which its vtable now compiled here points at.
- `TASK_WAIT_FOR_MATCHING_LEADER_AREA_CODES = 278` added to `TaskTypes.h` (`getId` at `5f6870` returns `0x116`).
- Left in asm, as other files' copies of inlines, not this file's code:
  - `639fb0`..`63a210`: placed right before `TaskCar.cpp`'s first function (`63a220`), and `CEvent_86E6B0`
    (`63a110`..`63a1d0`, event type 57, `EVENT_LEADER_QUIT_ENTERING_CAR_AS_DRIVER`) is the event Android's `TaskCar.cpp`
    allocates; `639fc0` calls `CVehicleAnimGroup::GetGroup`. They belong with `Game/Task/TaskCar.cpp`.
  - `5f6710`..`5f6930`: between `savegame_overlay.cpp`'s and `PedGroup.cpp`'s functions; the
    `CTaskSimpleWaitUntilLeaderAreaCodesMatch` vtable is used by `5f9710`, its destructor by that function's unwind
    funclet, `CTaskAllocator_86C80C`'s vtable by `5fb590` and `CTaskComplexSequence::Clone` by `5f8180`
    (`CPedGroupDefaultTaskAllocatorChat::AllocateDefaultTask`). They belong with `Game/Peds/PedGroup.cpp`.
- `635110` (`CTaskComplexInWater::CreateNextSubTask`) left: `main` still has no `CTaskSimpleClimb` constructor declaration.

**Next:** nothing of `TaskBasic.cpp`'s own code is left but `635110` and the drafts of the earlier parts. The two runs of
copies can be matched with `TaskCar.cpp` and `PedGroup.cpp`, if their rows move there in `config/functions.csv`.
