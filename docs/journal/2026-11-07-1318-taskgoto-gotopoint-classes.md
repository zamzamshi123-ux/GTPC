# 2026-11-07: TaskGoTo.cpp's go-to-point classes

**Done:** part of #52: `CTaskSimpleGoTo`, `CTaskSimpleGoToPoint`, `CTaskSimpleAchieveHeading`,
`CTaskComplexGoToPointAndStandStill` and its `Timed` and `UntilCollision` variants, `CTaskComplexGoToPointAiming`,
`CTaskComplexGoToPointShooting` and `CTaskComplexGoToPointAndStandStillAndAchieveHeading` (vtables `86fd1c` to `86fe58`),
in `src/Game/Task/TaskGoTo.cpp`. 61 of the 64 functions claimed match, two are drafts and `CTaskSimpleGoToPoint::ProcessPed`
(`66d710`) is left in asm.

**Learned:** Android's `CVector` `operator!=` (`!(v1 == v2)`) is the one PC has: its out-of-line copy (`509760`) and the
constructor that calls it both match with it. The go-to-point `SetTarget` compares the radius with itself on PC. Four
smaller findings are in `docs/symptoms/` (switches with a `TASK_FINISHED` case, a dot product times -1, ternaries between
two subtask types, a vector built from three expressions), and one that's still open: every copy of `CTaskTimer::Stop` here
subtracts `now - start` from the duration, which `cl` won't produce from any form tried.

**Decided:** 14 asm labels that named the wrong class (`CTaskSimpleMoveAchieveHeading__m18`,
`CTaskComplexMoveGoToPointAndStandStill__clone`...) or a non-Android name (`__getId`, `__clone`) were renamed to their Itanium
names across `asm/`, so the name check can follow the vtables. `ProcessPed` needs `CTaskSimpleDuck`, `CTaskSimpleHoldEntity`
and a `CEventScanner` member of `CPedIntelligence` at `0x18c`: the first two are in another open pull request's
`TaskSecondary.h`, and `Game.cpp` declares a local `CEventScanner`, so it waits for those to land.

**Next:** `ProcessPed` once those headers are on `main`; a form of `CTaskTimer::Stop` that keeps the subtraction, which would
also unlock the other task files' `StopTimer`s. The rest of TaskGoTo.cpp, from `CTaskComplexFollowPointRoute` (`668ec0`) on,
and the head-of-file inline copies (`6677a0` to `6679b0`) are free.
