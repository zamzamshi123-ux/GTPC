# 2026-11-07: PedIntelligence.cpp part two

**Done:** 46 of #55's functions, from Android's `Code/Peds/PedIntelligence.cpp`, on top of part one (#963):

- the rest of `CPedIntelligence` from `ProcessAfterProcCol` to `IsPedGoingForCarDoor` (without `ProcessFirst`, `Process`,
  `ProcessStaticCounter` and the constructor, further on), and `TestForStealthKill`;
- `CInterestingEvents`' constructor, destructor, `Add`, `GetInterestingEvent`, `InvalidateEvent` and
  `InvalidateNonVisibleEvents`;
- `CEntityScanner`'s destructor, `CAttractorScanner`'s constructor, `ScanForAttractorsInPtrList` and
  `GetNearestPedNotUsingAttractor`; `CPedAcquaintanceScanner::IsScanPermitted` and `CanJoinLARiot`;
  `CSexyPedScanner::ScanForSexyPedEvents`, `CNearbyFireScanner::ScanForNearbyFires` and
  `CVehiclePotentialCollisionScanner::ScanForVehiclePotentialCollisionEvents`;
- `CDecision`'s constructor and `MakeDecision`, `CDecisionSimple::SetDefault`, `CDecisionMakerTypes`' `HasResponse`,
  `RemoveDecisionMaker`, `FlushDecisionMakerEventResponse` and `AddEventResponse`, and the out-of-line copies of
  `CDecisionMaker`'s `FlushDecision`, `AddEventResponse`, `HasResponse` and `CPedIntelligence::GetClosestVehicleInRange`.

**Learned (PC against Android):**

- Labels that aren't what they say: `CMentalState_Process` (`603bf0`) is `CSexyPedScanner::ScanForSexyPedEvents`,
  `sub_603720` is the vehicle potential-collision scanner, `g_decisionMakers` is `CDecisionMakerTypes::m_types` (renamed),
  and `CBike__bikeAnimFixIsHere` is `CBike::FixHandsToBars` (second label added, as `functions.csv` names it).
- `CAttractorScanner::GetNearestPedNotUsingAttractor` is static on PC.
- `CPedIntelligence` is laid out to its end (0x294): the event fields at 0xd0, the collision scanner and stuck checker at
  0x260, the static counter's position and the interesting entities. `CInterestingEvents` is 0x158 bytes.
- Several functions have small PC-only forms (statement orders, plane equations, an `else` for a flag's true): each has a
  comment in the source. Three findings are in `docs/symptoms/`.

**Left:** `TestPedStuck` (`602c00`, 0x880, PC-specific flow and many unmapped `CPed` fields); the inline copies at
`602a70`/`602a90` (`CPool`'s, they come with `operator new(size_t, int)` at `6074b0`) and `602ae0`
(`CDecisionMaker::AddDecision`, with `LoadDecisionMaker` at `6076b0`). The rest of #55 from `604500` on is free.
