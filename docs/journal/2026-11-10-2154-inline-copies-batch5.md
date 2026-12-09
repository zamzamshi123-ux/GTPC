# 2026-11-10: inline copies across five chunks

**Done:** 8 `sub_` copies, accepted with no source change (#150, #46, #272, #5, #29):

| Address | Name | Accepted from | Next named function, and its unit |
|---|---|---|---|
| 5329c0 | `?Remove@CPtrNodeDoubleLink@@QAEXAAVCPtrListDoubleLink@@@Z` | `Game/Core/Entity.cpp` | `ZN7CEntityC2Ev` (532a90), `Game/Core/Entity.cpp` |
| 532a50 | `?GlassObjectKeepsOwnModel@CGlass@@SA_NPAVCEntity@@@Z` | `Game/Core/Entity.cpp` | `ZN7CEntityC2Ev` (532a90), `Game/Core/Entity.cpp` |
| 454940 | `?SetIgnoresExplosions@CPhysical@@QAEX_N@Z` | `Game/Control/pickups.cpp` | `CPickup__GetPickupCoords` (4549a0), `Game/Control/pickups.cpp` |
| 454960 | `?SetCoors@CPickup@@QAEXVCVector@@@Z` | `Game/Control/pickups.cpp` | `CPickup__GetPickupCoords` (4549a0), `Game/Control/pickups.cpp` |
| 6a05a0 | `?SetExtraWheelPositions@CDoor@@QAEXMMMM@Z` | `Game/Vehicles/Automobile.cpp` | `CAutomobile__GetRearHeightAboveRoad` (6a0610), `Game/Vehicles/Automobile.cpp` |
| 6a05c0 | `?GetExtraWheelPositions@CDoor@@QAEXAAM000@Z` | `Game/Vehicles/Automobile.cpp` | `CAutomobile__GetRearHeightAboveRoad` (6a0610), `Game/Vehicles/Automobile.cpp` |
| 410660 | `?IsValidSlot@CColStore@@SA_NH@Z` | `Game/Collision/ColStore.cpp` | `ZN9CColStore7LoadColEiPKc` (410690), `Game/Collision/ColStore.cpp` |
| 5ff990 | `??0CEntityScanner@@QAE@XZ` | `Game/Peds/PedIntelligence.cpp` | `ZN14CEntityScanner5ClearEv` (5ff9d0), `Game/Peds/PedIntelligence.cpp` |

**How they were tied:** Nothing calls these addresses, as every call inlined, so the names come from where they are: each is in a run of inline copies right before (or among) the functions of the file whose object emits it in our build, which is where each file's copies are in this exe; Android's source of that file calls it; and it's the copy that object emits under that name, byte for byte with relocations masked, with no other compiled function giving the same bytes.
