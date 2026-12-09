# TaskCollisionResponse.cpp from source

#257: Android's `TaskCollisionResponse.cpp` ported to this binary. 131 of the chunk's 147 functions match and 16 are drafts, each with
a comment saying what differs. Seven of the drafts weren't worked through: KillPedWithCar::ProcessPed, HurtPedWithCar::ProcessPed,
ComputeRouteRoundBigCar, BuildingAttempt::ComputeRoute and ControlSubTask, WalkRoundCar::CreateFirstSubTask and
DiveFromAttachedEntityAndGetUp::CreateFirstSubTask.

- The subtask switches have a `TASK_FINISHED` case and a `pTask` local that Android doesn't
  (symptoms/2026-11-08-2032-task-createsubtask-finished-case.md).
- `== true` on a bool return compares with `cmp al, 1` here, while the original tests it, so the port drops Android's `== true`s.
- `CTaskSimpleHitWall` and `CTaskSimpleCower` have inline constructors in the headers, as the original inlines them at some call
  sites and calls them at others. `CTaskSimpleLookAbout` moved from `taskallocator.cpp` into `TaskAnims.h`.
- `CPed::DettachPedFromEntity` is `5e7ec0`, labelled `CPed__RemoveFromTurretMode`: it gets Android's name as a second label,
  which leaves the 30-odd asm files that call it alone.
- Labels that the name check still turns down (`CTaskFoo__getId`, `CTaskFoo__clone`, `?clone@...`, `?getId@...` and
  similar) became Android's names across `asm/`. The `CTask_86F...__` and `__m28` ones stayed, as the check now passes them.
- The class IDs: `86F1F4` is CTaskSimpleEvasiveStep, `86F294` CTaskComplexHitPedWithCar, `86F334` CTaskComplexWalkRoundBuildingAttempt,
  `86F364` CTaskComplexWalkRoundObject, `86F390` CTaskComplexMoveBackAndJump and `86F3BC` CTaskComplexEvasiveCower.
  `CTaskComplexWalkRoundCarWhileWandering` is CTaskComplexWalkRoundCar.

Next: the drafts. The ebx/ebp swaps in WalkRoundObject's CreateNextSubTask and CreateFirstSubTask look closest.
