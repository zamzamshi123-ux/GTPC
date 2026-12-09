# TaskThreatResponse.cpp and CTaskCategories from source

Issue #268. 41 of its 45 functions match, from Android's source: `CTaskComplexInvestigateDeadPed`,
`CTaskComplexReactToGunAimedAt`, `CTaskComplexWaitForBackup` (the `CTask_870DA4` labels) and `CTaskComplexExtinguishFires`, and at the
end of the chunk `CTaskCategories`, which goes in `src/Game/Task/TaskTypes.cpp` as Android has it.
`CTaskTimer::IsOutOfTime` at 420e30 was taken with them, as `CreateNextSubTask` calls it out of line.

Where this binary differs from Android's source:

- Each `CreateSubTask` has a `TASK_FINISHED` case, and `ControlSubTask` returns `CreateSubTask(TASK_FINISHED, pPed)`, not `NULL`, for a
  missing ped. `WaitForBackup::CreateNextSubTask` has it on its `else` paths too.
- `ExtinguishFires::CreateNextSubTask` tests the `GetWeapon()` pointer before reading it.
- `ComputeTaskCategory` starts from 0 and sets 1 `if (pTask)`.

These headers now have real classes, so others can `new` them: `TaskBasic.h`, `TaskAnims.h`, `TaskAttack.h`, `TaskCar.h`, and the new
`TaskGoTo.h`, `TaskGangs.h`, `TaskFlee.h` and `TaskTimer.h`.

Left: `sub_6985D0`, `sub_6986E0`, `sub_6986F0` and `sub_698700`, four small functions with no references and no evidence of a class.
