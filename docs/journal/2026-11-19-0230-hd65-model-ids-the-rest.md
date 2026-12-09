# 2026-11-19: hd65, the other folders' literal model IDs to ModelIds.h's names (#3350)

**Done:** 28 files outside Vehicles and Control use `MODEL_*` from Core/ModelIds.h for their literal model IDs, each
including it: Peds (Population.cpp 104, Ped.cpp 7, CopPed.cpp 5), Audio (AEVehicleAudioEntity.cpp 52,
AECollisionAudioEntity.cpp 6), Renderer (streaming.cpp 28, Shadows.cpp 21, watercannon.cpp 4, Coronas.cpp 1), Task
(TaskAnims.cpp 23, TaskCarUtils.cpp 10, TaskCar.cpp 6, TaskGangs.cpp 4, TaskJumpFall.cpp 3, TaskCarAccessories.cpp
1), Core (player.cpp 11, Physical.cpp 8, Entity.cpp 6, Renderer.cpp 6, Ropes.cpp 4, Fire.cpp 2, Wanted.cpp 1),
Objects/Object.cpp 8, FrontEnd (Radar.cpp 5, hud.cpp 4), Animation/CutsceneMgr.cpp 6 and Weapons (ProjectileInfo.cpp
3, Weapon.cpp 3). Same bytes. The rules are Vehicles' (journal 2026-11-19-0150).
- Population.cpp's comments saying its IDs are literals because the DWARF has no names for them now say the names
  are the IDE files'.

**Skipped:** Camera.cpp. With the header included, Process_DW_HeliChaseCam (51a740), one of its count-fragile
functions, no longer matches (4 bytes at 0x51ab70): the enum's 14,832 names move its symbol numbers. Its 33 IDs stay
literals. Left too: CutsceneMgr_overlay's and Object's ranges, and FileLoader_overlay's `ms_aInfoForModel[374]` to
`[381]`, IDs no IDE defines.
