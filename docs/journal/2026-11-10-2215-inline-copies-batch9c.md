# 2026-11-10: inline copies next to their classes' other copies

**Done:** 10 `sub_` copies, accepted with no source change (#240, #254, #31, #278, #330):

| Address | Name | Accepted from | Next named function, and its unit |
|---|---|---|---|
| 5fe900 | `?Tick@CTickCounter@@QAE_NXZ` | `Game/Peds/PedIntelligence.cpp` | `0Iostream_init__QAE_XZ_1` (5feb90), `Game/Peds/PedIK.cpp` |
| 5feac0 | `?ResetTimer@CVehiclePotentialCollisionScanner@@QAEXXZ` | `Game/Peds/PedIntelligence.cpp` | `0Iostream_init__QAE_XZ_1` (5feb90), `Game/Peds/PedIK.cpp` |
| 5feb20 | `??0CPedAcquaintanceScanner@@QAE@_N00@Z` | `Game/Peds/PedIntelligence.cpp` | `0Iostream_init__QAE_XZ_1` (5feb90), `Game/Peds/PedIK.cpp` |
| 5fec40 | `??0CDecisionSimple@@QAE@XZ` | `Game/Peds/PedIntelligence.cpp` | `CEventPedCollisionWithPlayer__ctor` (5fed40), `Game/Peds/PedIntelligence.cpp` |
| 62eba0 | `?GetTimeElapsed@CTaskTimer@@QBEHXZ` | `Game/Task/TaskBasic.cpp` | `CTask_86DB48__constructor2` (62ec10), `Game/Task/TaskAttack.cpp` |
| 62ebc0 | `?Stop@CTaskTimer@@QAEXXZ` | `Game/Task/TaskBasic.cpp` | `CTask_86DB48__constructor2` (62ec10), `Game/Task/TaskAttack.cpp` |
| 421280 | `?GetIsTree@CAtomicModelInfo@@QBEIXZ` | `Game/Control/carctrl.cpp` | `ZN8CCarCtrl4InitEv` (4212e0), `Game/Control/carctrl.cpp` |
| 4212a0 | `?GetIsPalmTree@CAtomicModelInfo@@QBEIXZ` | `Game/Control/carctrl.cpp` | `ZN8CCarCtrl4InitEv` (4212e0), `Game/Control/carctrl.cpp` |
| 6c8e00 | `?ShockButtonRJustDown@CPad@@QAE_NXZ` | `Game/Vehicles/Planes.cpp` | `ZN6CPlaneC2Eih` (6c8e20), `Game/Vehicles/Planes.cpp` |
| 73a260 | `?GetWeaponFiringRate@CWeaponInfo@@QAEHXZ` | `Game/Weapons/Weapon.cpp` | `CWeaponInfo__weaponAimRelated` (73a2b0), `Game/Weapons/WeaponInfo.cpp` |

**How they were tied:** Nothing calls these addresses, as every call inlined, so the names come from where they are. Each sits in a run of inline copies next to matched copies of the same class or from the same file: 5fe900, 5feac0, 5feb20 and 5fec40 in the run of PedIntelligence.cpp's copies after PedIK.cpp's functions (5fe960, 5fe9c0 `CPedType::IsGangType`, and 5febe0, 5fece0 and 5fed10 in #1573); 62eba0 and 62ebc0 right after `CTaskTimer::GetTimeLeft` (62eb80, from TaskBasic.cpp); 421280 and 4212a0 right before `CAtomicModelInfo::GetIsAnyTree` (4212c0, from carctrl.cpp) and `CCarCtrl::Init`; 6c8e00 right before `CPlane::CPlane` (6c8e20), Planes.cpp's first function; 73a260 right before `CWeaponInfo::GetReloadSampleTimeA` (73a280) and `GetReloadSampleTimeB` (73a2b0), Weapon.cpp's copies. Each is byte for byte, relocations masked, the copy the listed file's object emits under that name, with no other compiled function giving the same bytes.
