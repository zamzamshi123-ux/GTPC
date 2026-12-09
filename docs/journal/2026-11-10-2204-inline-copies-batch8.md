# 2026-11-10: inline copies placed in another file's run

**Done:** 12 `sub_` copies, accepted with no source change (#4, #151, #16, #170, #86, #88, #9, #234, #240, #67, #65):

| Address | Name | Accepted from | Next named function, and its unit |
|---|---|---|---|
| 536c50 | `?Remove@CEntryInfoNode@@QAEXAAVCEntryInfoList@@@Z` | `Game/Core/EntryInfoList.cpp` | `CPool_CEntryInfoNode__allocate` (536d10), `Game/Core/Entity.cpp` |
| 536f50 | `?Set@CColTriangle@@QAEXHHHEE@Z` | `Game/Core/FileLoader.cpp` | `ZN11CFileLoader8LoadLineEi` (536f80), `Game/Core/FileLoader_overlay.cpp` |
| 411d20 | `?SetIsVisible@CEntity@@QAEX_N@Z` | `Game/Animation/CutsceneMgr_overlay.cpp` | `ZN10CCollision6UpdateEv` (411e20), `Game/Collision/Collision.cpp` |
| 55f470 | `?GetMinutesSinceMidnight@CClock@@SAMXZ` | `Game/Pipes/CustomBuildingRenderer.cpp` | `ZN10CColourSetC2Eii` (55f4b0), `Game/Core/TimeCycle.cpp` |
| 4abbe0 | `?SetIsStanding@CPed@@QAEX_N@Z` | `Game/Core/Physical.cpp` | `ZNK6CEvent17TakesPriorityOverERKS` (4abc30), `Game/Event/Events.cpp` |
| 4abc00 | `?SetWasStanding@CPed@@QAEX_N@Z` | `Game/Core/Physical.cpp` | `ZNK6CEvent17TakesPriorityOverERKS` (4abc30), `Game/Event/Events.cpp` |
| 4c42f0 | `?SetHasBeenPreRendered@CBaseModelInfo@@QAEXI@Z` | `Game/Core/Renderer.cpp` | `ZN16CAtomicModelInfo9SetAtomicEP8RpAtomic` (4c4360), `Game/ModelInfo/AtomicModelInfo.cpp` |
| 4083a0 | `?GetBoundRadius@CEntity@@QBEMXZ` | `Game/Control/carctrl.cpp` | `ZN10CStreaming13InitImageListEv` (4083c0), `Game/Renderer/streaming.cpp` |
| 5de7a0 | `?Initialise@CAcquaintance@@QAEXXZ` | `Game/Peds/Ped.cpp` | `getPedStat` (5de7c0), `Game/Peds/Gangs.cpp` |
| 5fecc0 | `?AddTaskSecondaryDuck@CPedIntelligence@@QAEXPAVCTask@@@Z` | `Game/Task/TaskBasic.cpp` | `CEventPedCollisionWithPlayer__ctor` (5fed40), `Game/Peds/PedIntelligence.cpp` |
| 48b540 | `?SetUsesCollisionRecords@CPhysical@@QAEX_N@Z` | `Game/Peds/Ped.cpp` | `ZN14CRunningScript25ProcessCommands1200To1299Ei` (48b590), `Game/Control/script7.cpp` |
| 481050 | `?SetWeaponLockOnTarget@CPed@@QAEXPAVCEntity@@@Z` | `Game/Control/script4.cpp` | `CPed__setMaintainPositionWhenAttacked` (481090), `Game/Peds/Ped.cpp` |

**How they were tied:** Nothing calls these addresses, as every call inlined, so the names come from where they are. Each is in the run of inline copies right before the file in the last column, which is where each file's copies are in this exe (FileLoader.cpp's `LoadLine`, which functions.csv files under FileLoader_overlay.cpp, for 536f50; script7.cpp's `ProcessCommands1200To1299` for 48b540; script4.cpp's, after script3.cpp's last function, for 481050; EntryInfoList.cpp's `Flush` for 536c50), and Android's source of that file calls it. Most of those files don't emit it in our build yet, as their users are still in asm, so it's accepted from a file that does: it's the copy that object emits under that name, byte for byte with relocations masked, with no other compiled function giving the same bytes.
