# 2026-11-10: TaskAttack.cpp's and TaskGoTo.cpp's inline copies

**Done:** 8 `sub_` copies, accepted with no source change (#253):

| Address | Name | Accepted from | Next named function, and its unit |
|---|---|---|---|
| 61c120 | `?GetWeaponFireOffset@CWeaponInfo@@QAE?AVCVector@@XZ` | `Game/Task/TaskAttack.cpp` | `CEventVehicleDamageWeapon__ctor` (61c2e0), `Game/Task/TaskAttack.cpp` |
| 61c1a0 | `?SetBoundOffset@CBoundingBox@@QAEXABVCVector@@@Z` | `Game/Task/TaskAttack.cpp` | `CEventVehicleDamageWeapon__ctor` (61c2e0), `Game/Task/TaskAttack.cpp` |
| 61c220 | `?GetDoneFiring@CTaskSimpleUseGun@@QBE_NXZ` | `Game/Task/TaskAttack.cpp` | `CEventVehicleDamageWeapon__ctor` (61c2e0), `Game/Task/TaskAttack.cpp` |
| 61c280 | `?SetShotFiredByPlayerFlag@CTaskComplexKillPedOnFoot@@QAEX_N@Z` | `Game/Task/TaskAttack.cpp` | `CEventVehicleDamageWeapon__ctor` (61c2e0), `Game/Task/TaskAttack.cpp` |
| 667500 | `?SetTargetSideFlags@CTaskSimpleGoTo@@QAEXE@Z` | `Game/Task/TaskGoTo.cpp` | `ZN12CPatrolRouteD2Ev` (6677a0), `Game/Task/TaskGoTo.cpp` |
| 667530 | `?SetHeading@CTaskSimpleAchieveHeading@@QAEXMMM_N@Z` | `Game/Task/TaskGoTo.cpp` | `ZN12CPatrolRouteD2Ev` (6677a0), `Game/Task/TaskGoTo.cpp` |
| 667580 | `?SetTarget@CTaskComplexGoToPointAiming@@QAEXABVCVector@@MM_N@Z` | `Game/Task/TaskGoTo.cpp` | `ZN12CPatrolRouteD2Ev` (6677a0), `Game/Task/TaskGoTo.cpp` |
| 6675f0 | `?SetTargetAndHeading@CTaskComplexGoToPointAndStandStillAndAchieveHeading@@QAEXABVCVector@@MMMM_N@Z` | `Game/Task/TaskGoTo.cpp` | `ZN12CPatrolRouteD2Ev` (6677a0), `Game/Task/TaskGoTo.cpp` |

**How they were tied:** Nothing calls these addresses, as every call inlined, so the names come from where they are: each is in a run of inline copies right before (or among) the functions of the file whose object emits it in our build, which is where each file's copies are in this exe; Android's source of that file calls it; and it's the copy that object emits under that name, byte for byte with relocations masked, with no other compiled function giving the same bytes.
