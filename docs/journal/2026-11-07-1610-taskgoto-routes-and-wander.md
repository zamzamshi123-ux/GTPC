# 2026-11-07: TaskGoTo.cpp's route-following and wander tasks

**Done:** part 2 of #52, building on #978: `CTaskComplexFollowPointRoute`, `CTaskComplexFollowNodeRoute` (vtable `8700a8`)
with `CNodeRoute`'s deleting destructor, `CTaskComplexWander` and `CTaskComplexWanderGang`'s two out-of-line functions, in
`src/Game/Task/TaskGoTo.cpp`. 50 of the 57 functions claimed match; seven are drafts.

**Learned:** Android's code mostly matches as written, including `ComputePathNodes`, `ComputeRoute` and
`CTaskComplexWander::CreateNextSubTask`. Where it doesn't, PC differs from Android in a few real ways:
`CTaskComplexFollowPointRoute::CreateNextSubTask` returns `CreateSubTask(TASK_FINISHED)` where Android returns NULL,
`CTaskComplexFollowNodeRoute::CreateNextSubTask` asks `GetSubTaskType` in its last branch and creates a `TASK_FINISHED`
subtask after teleporting, `CTaskComplexWander::UpdateDir` turns by +10 rather than +2 and tests a null node pointer, and
the go-to-point-fine target radius is `CTaskSimpleGoTo::ms_fTargetRadius`. Six compiler findings are in `docs/symptoms/`
(a factored half cosine, a ternary between two members, exception states in case order, an early return that delays a
push, a uint8 sum before a modulo, the float test of `if (r >= 0) ... else ...`). `CTaskTimer::Stop` stays open, so
`CTaskComplexFollowNodeRoute::StopTimer` (`6694e0`) is a draft like part 1's.

**Decided:** `nTime` was renamed to `_ZN21CTaskSimpleStandStill18ms_iStandStillTimeE` and the
`CTaskComplexMoveFollowPointRoute__*` labels (a class name Android doesn't have) to their Itanium names across `asm/`, so
the name check can follow them. Headers that open pull requests also change were copied from them line for line:
`TaskGangs.h` (#968, with `BaseRatio` added), `pathfind.h` (`chunk-25-pathfind-zsrv`, with `ComputeRoute`,
`FindNextNodeWandering`, `TakeWidthIntoAccountForWandering`, `GetCoors(CVector &)` and `EmptyNodeAddress` added),
`Route.h`'s `CPointRoute` lines (`chunk-31-taskcar-zsrv`), `CPedScanner` (`chunk-239-taskbasic-part2-zsrv`) and
`GlobalSpeechContexts.h` (`chunk-254-taskattack-zsrv`).

**Next:** the drafts each say what's left: three are block layout or stack-slot choices (`CTaskComplexFollowPointRoute::
GetNextWaypoint` and `CreateNextSubTask`, `CTaskComplexWander::ScanForBlockedNodes`), three are the order of a sum or a
`lea`'s operands (`CTaskComplexFollowPointRoute::CreateFirstSubTask`, `CTaskComplexFollowNodeRoute::CalcGoToTaskType`,
`CTaskComplexWanderGang::GetDistanceSqToNode`). The rest of TaskGoTo.cpp is free: `CTaskComplexAvoidOtherPedWhileWandering`
(`66a100`) on, the wander subclasses' functions, and the head-of-file inline copies.
