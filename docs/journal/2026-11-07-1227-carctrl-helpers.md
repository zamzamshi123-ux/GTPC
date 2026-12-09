# 2026-11-07: CCarCtrl's helpers from carctrl.cpp

**Done:** 39 of the 45 functions claimed on #27 match: Init and ReInit, GetNewVehicleDependingOnCarModel (with its
funclet), the sequence and model-choice helpers, SetUpDriverAndPassengersForVehicle, the vehicle-of-interest list,
the path helpers (ThisVehicleShouldTryNotToTurn, FindPathDirection, SwitchBetweenPhysicsAndGhost, FindGhostRoadHeight,
FindSpeedMultiplier, StopCarIfNodesAreInvalid, FindIntersection2Lines, FindMaxSteerAngle), the pool walks
(IsPoliceVehicleInPursuit, RemoveDistantCars, RemoveCarsIfThePoolGetsFull and the vehicle pool's GetIsFree,
GetNoOfUsedSpaces and GetNoOfFreeSpaces copies), PickNextNodeAccordingStrategy, JoinCarWithRoadAccordingToMission and
GenerateRandomCars. Two are drafts: FindPercDependingOnDistToLink (x87 scheduling in one term) and IsAnyoneParking (moved
by the protection). Four are left in asm: `dummy_4217B0`, `CPool_CVehicle__handleOf` and the two `CNodeAddress`-like
constructor copies at `4241a0`/`4241b0`, which no code here emits.

**Learned:** carctrl's PC order isn't Android's: the plane and heli AI sits between the path helpers and the
vehicle-of-interest list, and the placeholders were named from their callers and bodies. `FindGhostRoadHeight` and
`FindPathDirection` matched only with one `if (...) return` per node test, the lever already in the `locals` table for
`COccluder::ProcessOneOccluder`. PC passes `true` where Android passes `false` to JoinCarWithRoadSystemGotoCoors in
JoinCarWithRoadAccordingToMission, and RemoveDistantCars has 54.5 where Android has 75.5.

**Decided:** InitSequence keeps a byte cast as FAKEMATCH #964. The header lines open PRs add (chunk-58's
RemoveFromInterestingVehicleList, chunk-273's SwitchVehicleToRealPhysics, chunk-25's CPathNode and IsRegionLoaded) were
copied exactly.

**Next:** the rest of the chunk (the plane and heli AI from `421a50` to `423940`, GenerateCarCreationCoors2,
PossiblyRemoveVehicle, the PickNextNode drivers and the SteerAI* functions) is free.
