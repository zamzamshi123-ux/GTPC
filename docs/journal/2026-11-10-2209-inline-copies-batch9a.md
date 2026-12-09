# 2026-11-10: inline copies among their files' other copies

**Done:** 12 `sub_` copies, accepted with no source change (#286, #272, #59):

| Address | Name | Accepted from | Next named function, and its unit |
|---|---|---|---|
| 6e5200 | `??0CRenPar@@QAE@MMMMM@Z` | `Game/Vehicles/WaterLevel.cpp` | `CWaterManager__AddWaterPolyToZone` (6e5750), `Game/Vehicles/WaterCreatures.cpp` |
| 6e53c0 | `?GetFlowX@CRenPar@@QAEMXZ` | `Game/Vehicles/WaterLevel.cpp` | `CWaterManager__AddWaterPolyToZone` (6e5750), `Game/Vehicles/WaterCreatures.cpp` |
| 6e53e0 | `?GetFlowY@CRenPar@@QAEMXZ` | `Game/Vehicles/WaterLevel.cpp` | `CWaterManager__AddWaterPolyToZone` (6e5750), `Game/Vehicles/WaterCreatures.cpp` |
| 6a0520 | `??0CDoor@@QAE@XZ` | `Game/Vehicles/Automobile.cpp` | `CAutomobile__GetRearHeightAboveRoad` (6a0610), `Game/Vehicles/Automobile.cpp` |
| 46a310 | `?SetCanBeDamaged@CVehicle@@QAEX_N@Z` | `Game/Control/script10.cpp` | `0CTaskSimpleSetCharDecisionMaker__QAE_I_Z` (46a470), `Game/Objects/Object.cpp` |
| 46a3a0 | `?From@CAnimNameDescriptor@@AAEXABV1@@Z` | `Game/Control/script10.cpp` | `0CTaskSimpleSetCharDecisionMaker__QAE_I_Z` (46a470), `Game/Objects/Object.cpp` |
| 46a400 | `?SetInformRespectedFriends@CPedIntelligence@@QAEXMH@Z` | `Game/Control/script10.cpp` | `0CTaskSimpleSetCharDecisionMaker__QAE_I_Z` (46a470), `Game/Objects/Object.cpp` |
| 46a420 | `?AddTaskSecondaryAttack@CPedIntelligence@@QAEXPAVCTask@@@Z` | `Game/Control/script10.cpp` | `0CTaskSimpleSetCharDecisionMaker__QAE_I_Z` (46a470), `Game/Objects/Object.cpp` |
| 46a440 | `?AddTaskSecondaryPartialAnim@CPedIntelligence@@QAEXPAVCTask@@@Z` | `Game/Control/script10.cpp` | `0CTaskSimpleSetCharDecisionMaker__QAE_I_Z` (46a470), `Game/Objects/Object.cpp` |
| 46a570 | `?RequestScript@CStreaming@@SAXHH@Z` | `Game/Control/script10.cpp` | `process_CEntitySeekPosCalculator__UAEXIPAVCEntity__PAURwV3D` (46a5f0), `Game/Objects/Object.cpp` |
| 46a720 | `?GetIsCodeGlass@CAtomicModelInfo@@QBEIXZ` | `Game/Control/script10.cpp` | `CEntity__isBreakable` (46a760), `Game/Core/Entity.cpp` |
| 46a740 | `?GetIsArtistGlass@CAtomicModelInfo@@QBEIXZ` | `Game/Control/script10.cpp` | `CEntity__isBreakable` (46a760), `Game/Core/Entity.cpp` |

**How they were tied:** Nothing calls these addresses, as every call inlined, so the names come from where they are. Each sits in a run of inline copies that the file it's accepted from already has matched copies in, next to copies of the same class or the same kind: 6e5200, 6e53c0 and 6e53e0 among WaterLevel.cpp's `CRenPar` constructors (6e51f0, 6e5250) and `CWaterVertex`'s (6e5420); 6a0520 with the `CDoor` accessors at 6a05a0 and 6a05c0 that Automobile.cpp emits; the script10.cpp eight around its `CObject::IsObjectDamaged` (46a2f0), `CTaskSimpleSetCharDecisionMaker` and `CTaskComplexClimb` copies (46a470 to 46a6e0), with `CAnimNameDescriptor::From` next to that class's destructor (46a380). Each is the copy that file's object emits under that name, byte for byte with relocations masked, with no other compiled function giving the same bytes, so the file's own source reaches it.
