# 2026-11-07: TaskBasic.cpp, CTaskComplexObserveTrafficLights to CTaskComplexHitByGunResponse

**Done:** the third part of #239 (`Game/Task/TaskBasic.cpp`), built on the first two (#969, #988):
`CTaskComplexObserveTrafficLights` (`CTask_86DF98`), `CTaskComplexObserveTrafficLightsAndAchieveHeading`,
`CTaskComplexCrossRoadLookAndAchieveHeading`, `CTaskSimpleTurn180`, `CTaskComplexHitResponse` and
`CTaskComplexHitByGunResponse` (`631790`..`631f80`, their clones at `636410`..`6366a0`, the deleting destructors and
virtuals at `637f60`..`638180`, and `639990`). All 55 match, from Android's source except for the two heading tasks' `TASK_FINISHED` step.

**Learned:** see this time's files in `docs/symptoms/`: PC's two heading tasks end their subtask chain with
`TASK_FINISHED`, and a `__ctor` label naming the wrong class passes the name check. The placeholders in the range are
Android's: `dummy_631990` and `dummy_631B60` are the two `CreateSubTask`s (called by the `CreateNextSubTask` and
`CreateFirstSubTask` of their class), `sub_637FE0` is `CTaskSimpleTurn180::StartAnim` (it sets
`FinishAnimTurn180CB`, and `ProcessPed` at `639990` inlines the same code). PC calls the eight `CTaskSimpleHit*From*`
constructors out of line where Android's header says they're inlined, so `TaskAnims.h` only declares them.

**Decided:**
- `CTaskComplexHitResponse__clone` and `__getId` were renamed across `asm/` to Itanium names, as they failed the name
  check. The wrong `CTaskSimpleHitByGunFromRear__ctor` label (`62ee70`, really `FromFront`'s) is under #219's file and was
  left alone.
- `CPed` gets `m_fHeadingChangeRate` at 0x560, copied from #52/#23, and Android's inline `SetHeadingRate`.

**Next:** the rest of the chunk is free: `CTaskComplexSunbathe` (`631f80`) on, its clones from `6366a0` and virtuals from
`638180` (except `639990`), and `5f6710`..`5f6930`.
