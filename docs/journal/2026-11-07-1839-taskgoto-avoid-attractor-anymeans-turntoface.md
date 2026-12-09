# 2026-11-07: TaskGoTo.cpp's avoid, attractor, any-means and turn-to-face tasks

**Done:** part 3 of #52, building on #978 and #1001: `CTaskComplexAvoidOtherPedWhileWandering` (the asm's
`CTaskComplexMoveAvoidOtherPedWhileWandering`), `CTaskComplexAvoidEntity`, `CTaskComplexGoToAttractor`,
`CTaskComplexGoToPointAnyMeans` and `CTaskComplexTurnToFaceEntityOrCoord`, 61 functions in `src/Game/Task/TaskGoTo.cpp`. 60
match; `CTaskComplexAvoidOtherPedWhileWandering::ComputeAvoidSphere` (`672080`) is a draft.

**Learned:** Android's code matched almost as written, including both avoid tasks' `ControlSubTask` with their function-local
static and the unrolled `ComputeSphere` loops. The differences were the order of independent statements or tests (a counter
increment, two stores, an `&&`), `pPed == FindPlayerPed(-1)` for Android's reversed compare, `if (m_bDoingIK &&
IsLooking(pPed))` for `CTaskComplexAvoidEntity::QuitIK` (the nested form matches its own copy but not where it's inlined),
`CEntity::GetBoundRadius` needing its inline body in the file, PC's `CTaskComplexGoToPointAnyMeans::CreateSubTask` being a
call with a `TASK_FINISHED` case and its `CreateNextSubTask` asking for one, and two findings now in `docs/symptoms/` (a timer
tested twice, a square summed first). `CTaskComplexGoToPointAnyMeans::CreateFirstSubTask` tests `m_pMyVehicle &&
bInVehicle` together where Android nests them.

**Decided:** the name-like labels of `CTaskComplexGoToPointAnyMeans`, `CTaskComplexAvoidEntity` and the avoid-other-ped task
(`__ctor`, `__clone`, `__getId`, `__m20`...) were renamed to Itanium names across `asm/` for the name check. Headers other
open pull requests change were copied from them: `PedAttractor.h`, `2DEffect.h` and `PedGroup.h`'s `CPedTaskPair` from
`chunk-235-pedattractor-part2-zsrv`, `CTaskComplexGoToAttractor`'s declaration from the same branch, and
`CTaskComplexGoToPointAnyMeans`, `CTaskSimpleCreateCarAndGetIn` and their task types from `chunk-31-taskcar-part2-zsrv`.
`CTaskSimpleSlideToCoord` and `CTaskComplexGangFollower` are declared as far as these tasks need, and the two collision
scanners only for their avoid distances.

**Next:** `ComputeAvoidSphere`'s loop (the draft says what was tried). The rest of the chunk is free: the wander subclasses,
`CTaskComplexFollowPatrolRoute`, `CTaskComplexGotoDoorAndOpen`, `CTaskSimpleSlideToCoord`, `CTask_870010`/`87004C`, the
events and interior tasks at the end, the head-of-file inline copies and the drafts of #978 and #1001.
