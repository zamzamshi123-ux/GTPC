# 2026-11-07: TaskGoTo.cpp's wander subclasses and patrol route

**Done**: the fourth part of #52, on top of #978, #1001 and #1017. With #1020's `TaskTimer.h` (`GetTimeElapsed` testing
`m_bIsActive`), the three `CTaskTimer::Stop` drafts of the earlier parts match. Then `CTaskComplexWanderStandard`,
`CTaskComplexWanderCop`, `CTaskComplexWanderCriminal`, `CTaskComplexWanderProstitute`, the rest of `CTaskComplexWanderGang`,
`CTaskComplexWander::GetWanderTaskByPedType`'s two overloads, `CTaskComplexFollowPatrolRoute` with its `SetRoute`, and the
inline copies of `CPatrolRoute` and `CNodeRoute` the file emits: 53 new functions match, with three drafts.

**Learned**: where this binary differs from Android's source: three of the four nearby-entity loops increment the index
right after the load (`while`, not `for`); `ShouldPursuePlayer` is one `return a && b && c;` (`mov eax, 1`);
`CTaskComplexWanderCop`'s `CreateNextSubTask` and `ControlSubTask` return early for non-cops, and `ControlSubTask` returns the
new pursuit task directly; `LookForCriminals` skips the last ped chased only when it's a criminal; `CountMembersExcludingLeader()
> 0`; `CPedIntelligence::AreFriends` returns a byte type (`test al, al; setne al` in `WillChat`); the patrol route's node-route
subtask passes `CTaskComplexFollowNodeRoute`'s statics, not literals; `LookForChatPartners` calls `FromSubtract` and
`MagnitudeSqr` out of line, which tells Android's `FromSubtract` from `operator-`. `CTaskTimer::IsOutOfTime` stays out of line
in `CTaskComplexWanderCop::ControlSubTask` (the logging compiler scores it weighted=84 there, against 74).

**Decided**: `CPlayerPedData`'s members from 0x50 are copied from the world and ped PRs (#174's and #23's branches), so the
lines merge. `CTaskComplexWanderStandard` now derives from `CTaskComplexWander` with Android's inline constructor, replacing
the placeholder; TaskPartner and TaskThreatResponse still match. Labels renamed across `asm/`: the
`CEventAcquaintancePedDislike` and `CTaskComplexFollowPatrolRoute` `__getId`/`__getPriority`/`__clone` ones, and `66d4b0`,
which said `SetRoute` but is `CPatrolRoute::From`. `460c80` (`CTaskComplexWanderCop`'s constructor copy) stays in asm: it
calls the `CTaskComplexWander` constructor that this file defines and inlines.

**Next**: the drafts. `672700` (`CTaskComplexWanderProstitute::ScanForStuff`) calls an out-of-line nearby-peds accessor
(`4893e0`) that `GetNearbyPeds` never compiles to; `CTaskComplexProstituteSolicit::ControlSubTask` calls it too, so its chunk
may show which accessor it is. `670d80` needs an inlined `strcmp`'s result kept as an int, and `670e20` the original's
register for `this`.
