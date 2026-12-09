# 2026-11-08: carctrl.cpp's slow-down and weave helpers, road joining and script cars (#27, part 3)

**Done:** on top of #966 and #1034, 32 more functions of carctrl.cpp: `ChooseModel`, the slow-down helpers
(`FindMaximumSpeedForThisCarInTraffic`, `ScanForPedDanger`, `SlowCarOnRailsDownForTrafficAndLights`, the peds', cars' and
objects' sector lists and the per-entity tests, the two moving-rectangle tests), the weave helpers
(`FindAngleToWeaveThroughTraffic`, the three sector lists and the three `WeaveFor*`), the road joining
(`JoinCarWithRoadSystem`, `JoinCarWithRoadSystemGotoCoors`, `FindLinksToGoWithTheseNodes`, `FindNodesThisCarIsNearestTo`,
`ReconsiderRoute`, `IsThisAnAppropriateNode`), the emergency services, `CreatePoliceChase`, `CreateConvoy`,
`CreateCarForScript`, `SetCoordsOfScriptCar` and `PossiblyRemoveVehicle`. 23 match, 9 are drafts. The placeholders took
Android's names by their callers (each sector list is called only by its driver, the drivers by the steering functions,
`ScanForPedDanger` by the vehicles' `ProcessControl`, `ReconsiderRoute` by `CAutomobile::ProcessAI`). `pathfind.h` is
#1056's (part 3 of #25) with `CNodeAddress::operator<` added; `StreamFireEngineAndFireman`'s label is renamed to its
Itanium name for the name check.

**Learned:** see the symptoms of this time. Android's `WeaveFor*` are inline but PC has them out of line; PC's code stores
the autopilot's fields in its own order (two statements for the lanes, Mission first in `CreateCarForScript`), compares
with `> 4` and `<= -1` where Android has `>= 5` and `< 0`, drops Android's `== true`s, and tests a speed against 0 twice
in `SlowCarOnRailsDownForTrafficAndLights`. A draft wrapped in `#ifdef NONMATCHING` can stop another function of the file
matching in the full build, so three drafts stay compiled.

**Decided:** the drafts whose only difference is a stack slot, one scheduled instruction or a tail-merge survivor
(`JoinCarWithRoadSystem`, `FindLinksToGoWithTheseNodes`, `FindNodesThisCarIsNearestTo`, `PossiblyRemoveVehicle`,
`TestCollisionBetween2MovingRects`, `SlowCarDownForOtherCar`) were left after 3 to 10 tries each, with what was tried in
their comments. `ScriptGenerateOneEmergencyServicesCar` differs only at a 5-byte `push 0` the protection moved.

**Next:** still free in #27: GenerateCarCreationCoors2, GenerateOneRandomCar, the PickNextNode* and SteerAICar*
drivers, UpdateCarOnRails, the dummies, the CEvent/CTask inline copies at the start of the range, and the drafts of all
three parts.
