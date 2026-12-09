# 2026-11-07: savegame_overlay (part)

**Done:** 44 of #219's functions, from Android's `Code/SaveLoad/savegame_overlay.cpp`, in
`src/Game/SaveLoad/savegame_overlay.cpp`, with `SaveStructures.h` for the save structures:

- `Save` and `Load` of `CPools`, `CPlayerInfo`, `CObject`, `CStreaming`, `CTheZones`, `CGameLogic`, `CPickups`, `CRestart`,
  `CTheCarGenerators`, `CGangs`, `CStats`, `CSetPieces`, `CPedType`, `CTagManager`, `CShopping`, `CIplStore`, `CGangWars`,
  `CStuntJumpManager`, `CEntryExitManager` and `CRadar`;
- `C3dMarkers`' user markers;
- `CGangWarsSaveStructure::Construct` and `Extract`.

**Learned (PC against Android):**

- `CPools::Save` and `Load` only do the ped and object pools, and stop if the peds fail.
- `CTagManager::Load` calls `SaveDataToWorkBuffer` for the tag count, where Android loads it.
- The entry-exit pool has 400 entries, where Android's has 455.
- The radar always has 175 traces, with no version check, and drops a blip's tracking whether or not it's a mission
  save.
- `CGangWarsSaveStructure` is 0x58 bytes. It ends with a float from the global the asm calls
  `PctTerritoriesOwnedsBeforeWar`, where Android's goes on to the difficulty and the training mission.
- `CIplStore::Save` loops to the constant 256, where Android loops to the local it saved.
- PC's `Load`s call `_LoadDataFromWorkBuffer` directly: `GenericGameStorage.h`'s template already does that.

**Left:**
- `CAERadioTrackManager::Save` and `Load` need #214's radio header (PR #936).
- `CPathFind`, `CGarages` and `CSaveGarage`, the simple-variables, object, vehicle, ped and player-info save structures,
  the pools' vehicle, ped and object `Save`/`Load`, and `CTheScripts::Save`/`Load` need class layouts that `src/`
  doesn't have yet.
- The task classes the issue lists from `5f65a0` on aren't savegame code.

**Next:** the radio once #936 is in, then the save structures as their classes get declared.
