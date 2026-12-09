# TaskSeekEntity.cpp from source

Issue #267. 44 of its 48 functions match, from Android's source: `CTaskComplexFollowLeaderInFormation`,
`CTaskComplexFollowLeaderAnyMeans`, `CTaskComplexSeekEntityAiming`, `CTaskComplexFollowPedFootsteps` and the `CTask_870CF0` labels, which
are `CTaskComplexSeekEntityAnyMeans<CEntitySeekPosCalculatorXYOffset>`.

The `CTaskComplexSeekEntity` template is declared only, as its copies are outside this chunk. `CreateSubTask` on these classes has a
`TASK_FINISHED` case, as on those of TaskThreatResponse.cpp.

Where this binary differs from Android's source:

- The seek tasks take the template's constants, where Android has literals.
- `CTaskComplexFollowLeaderInFormation::ControlSubTask` has no early returns: `pReturnTask = CreateSubTask(TASK_FINISHED, pPed)` and
  `pReturnTask = CreateFirstSubTask(pPed)`, and it computes the radius before the distance.
- `CTaskComplexSeekEntityAiming::CreateNextSubTask` is two conditional expressions.

Left:

- `CTaskComplexFollowPedFootsteps::ControlSubTask` is a draft. The original has the loop index in `ebx` from the top of the function, and
  uses it as the constant 1.
- `sub_6955d0` (`SetTargetRadius`) and `sub_696280` (`SetEntitySeekPosCalculator`) inline everywhere here, so this file doesn't emit them.
- `sub_6958f0` looks like `CEntitySeekPosCalculatorVehicleId::ComputeEntitySeekPos`, which wasn't tried.
