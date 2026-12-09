# 2026-11-10: inline copies across eight chunks

**Done:** 8 `sub_` copies, accepted with no source change (#55, #72, #155, #2, #239, #246, #290, #331):

| Address | Name | Accepted from | Next named function, and its unit |
|---|---|---|---|
| 6082f0 | `?IsVacant@CPedScriptedTaskRecordData@@QBE_NXZ` | `Game/Peds/PedTaskRecord.cpp` | `ZN26CPedScriptedTaskRecordDataC2Ev` (608330), `Game/Peds/PedTaskRecord.cpp` |
| 49cc20 | `?GetIsTag@CAtomicModelInfo@@QBEIXZ` | `Game/Control/tag.cpp` | `ZN11CTagManager4InitEv` (49cc50), `Game/Control/tag.cpp` |
| 53bad0 | `?GetCurrentTimeInMilleseconds@CTimer@@SAIXZ` | `Game/Core/Game.cpp` | `ZN5CGame22InitialiseOnceBeforeRWEv` (53bb50), `Game/Core/Game.cpp` |
| 403dc0 | `?SetUsesCollision@CEntity@@QAEX_N@Z` | `Game/Buildings/Building.cpp` | `ZN9CBuildingC2Ev` (403e00), `Game/Buildings/Building.cpp` |
| 5f6930 | `??0CPedGroupMembership@@QAE@XZ` | `Game/Peds/PedGroup.cpp` | `ZN19CPedGroupMembership21GetObjectForPedToHoldEv` (5f6950), `Game/Peds/PedGroup.cpp` |
| 617830 | `?AddTaskSecondaryIK@CPedIntelligence@@QAEXPAVCTask@@@Z` | `Game/Ragdoll/IKChain.cpp` | `ZN9IKChain_cC2Ev` (617850), `Game/Ragdoll/IKChain.cpp` |
| 6f54b0 | `?GetLengthFromStart@CTrainNode@@QAEMXZ` | `Game/Vehicles/train.cpp` | `ZN6CTrainD2Ev` (6f54d0), `Game/Vehicles/train.cpp` |
| 73a2e0 | `?SetIsStealthMode@CEventDamage@@QAEX_N@Z` | `Game/Weapons/Weapon.cpp` | `ZN7CWeapon17InitialiseWeaponsEv` (73a300), `Game/Weapons/Weapon.cpp` |

**How they were tied:** Nothing calls these addresses, as every call inlined, so the names come from where they are: each is in a run of inline copies right before (or among) the functions of the file whose object emits it in our build, which is where each file's copies are in this exe; Android's source of that file calls it; and it's the copy that object emits under that name, byte for byte with relocations masked, with no other compiled function giving the same bytes.
