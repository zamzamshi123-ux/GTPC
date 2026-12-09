# 2026-11-08: carctrl.cpp's steering helpers and inline copies (#27, part 4)

**Done:** on top of #966, #1034 and #1072 (and #1085 for the non-matching build), 19 more of carctrl.cpp's functions
match: the 15 inline copies at the start of the range (`CEventAcquaintancePedHate`'s five, `SetMoveState`,
`GetTaskManager`, `GetTaskActive`, the recording's `GetSpeedX`/`GetSpeedY`, `IsCutsceneRunning`,
`CTaskComplexLeaveAnyCar`'s constructor and the `CColPoint`/`CNodeAddress`/`CLinkAddress` constructors),
`SteerAICarWithPhysicsHeadingForTarget`, both parking functions and `SteerAICarWithPhysicsFollowPreRecordedPath` (one
FAKEMATCH, #1084). Six are drafts: `..._TryingToBlockTarget`, `..._TryingToBlockTarget_Stop`,
`SteerAICarTowardsPointInEscort`, `UpdateCarOnRails`, `SteerAICarWithPhysics`, `SteerAICarWithPhysics_OnlyMission`.
The placeholders took Android's names by their callers and Android's calls at the same places.

**Learned:** see this time's symptoms. Four of the drafts share one unsolved pattern (the x term of a squared distance),
which two earlier drafts of this file have too: solving it would likely close six. PC's `UpdateCarOnRails` adds the link's
whole 16-bit address to `RandomSeed` and compares the times as 64-bit integers.

**Decided:** stopped after the steering helpers: the rest (`GenerateCarCreationCoors2`, `GenerateOneRandomCar`, the
`PickNextNode*` drivers, `SteerAICarWithPhysicsFollowPath` and `_Racing`, `DealWithBend_Racing`, `DragCarToPoint`) are
2-8 KB each and use the same distance shapes.

**Next:** the x-term pattern first; then `DragCarToPoint` (PC multiplies by 1/CarLength once, Android divides each time)
and the `PickNextNode*` functions.
