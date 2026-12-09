# 2026-11-09: four more of Events.cpp's overrides (#36)

**Done:** `CEventPedCollisionWithPed::TakesPriorityOver` (4acad0), `CEventPotentialWalkIntoPed::TakesPriorityOver` (4ae950), `CEventLeaderExitedCarAsDriver::AffectsPedGroup` (4b0f80) and `CEventStuckInAir::AffectsPed` (4b1580) match as Android has them. `CEventStuckInAir` reads `m_stuckChecker` as a friend of `CPedIntelligence`, as `CTaskComplexStuckInAir` does, rather than through Android's inline `IsPedStuckInAir`. The class's comment says an inline member there flips `ComputePotentialPedCollideResponse`. The extra friend didn't.

**Learned:** a `friend` declaration doesn't count toward the header flips in `*a-header-flips-two-reloads*` here, at least not this one.

**Next:** the rest of #36.
