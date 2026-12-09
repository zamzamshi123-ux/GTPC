# 2026-11-07: TaskGangs.cpp, the gang leader, follower, fine go-to and XYOffset seek

**Done:** the third part of #259, on #1027's branch: `CTaskComplexGangLeader` (with `ScanForStuff`, `ShouldLoadGangAnims`,
the two speech helpers and `TryToPassObject`), `CTaskComplexGangFollower` (with `CalculateOffsetPosition` and
`SetFollowLeader`), `CTaskSimpleGoToPointFine` (with `Finish`, `BaseRatio` and `SetBlendedMoveAnim`), the
`CTaskComplexSeekEntity<CEntitySeekPosCalculatorXYOffset>` instance at 86fbb4 and its helpers, and the file's inline
copies at 65dae0-65dec0 (both events', the XYOffset calculator's, `SetHadEnough`, `GetMovingOffSet`, `GetTargetRadius`).
Most of these were in #258's range, which Almamu released. 73 functions match; the seek's `CreateNextSubTask` and
`ControlSubTask` are drafts.

**Learned (PC against Android):**

- The follower's seek takes the XYOffset seek's `ms_fTargetRadius * 0.5f`, its own `ms_fTargetSlowDownDist` (86f830) and
  the seek's `ms_fFollowNodeThresholdHeightChange`, not Android's `0.5f, 5.0f, 2.0f`; it signals at the leader with an
  initial pause of -1.
- `SetBlendedMoveAnim` compares the blend ratio with doubles (`1.0`, `2.0`, `3.0`) and stores `PEDMOVE_STILL` into
  `m_eMoveState` directly; the leader's `ControlSubTask` has nothing left of Android's no-path-node wander but the
  `GetTaskType` call (FAKEMATCH #1036, symptom file).
- `CTaskSimpleGoTo`'s `HasCircledTarget`, `SetUpIK` and `QuitIK` are 667a10, 667ad0 and 667ca0, after its constructor
  and destructor as in Android's TaskGoTo.cpp.
- An explicit instantiation of `ComputeSeekPos` changed the inlining in `CreateSubTask`, so `ControlSubTask` stays compiled
  as a draft to emit its copy (symptom file).

**Decided:** 65da70 (`CPhysical::ApplyTurnForce`'s copy) stays in asm: only the ProstituteSolicit draft uses it, so the
matching build doesn't emit it.

**Next:** `CTaskGangHassleVehicle::ControlSubTask` once #947 and #952 land, the four drafts, and 6672f0-6674a0, which look
like the next file's inline copies.
