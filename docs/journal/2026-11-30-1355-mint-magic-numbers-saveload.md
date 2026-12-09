# 2026-11-30: (mint) magic numbers: save and load (#4544, part of #4452)

## Done

- `SaveLoad/GenericGameStorage.h` gains `NUM_SAVE_SLOTS` (8), `SAVE_SLOT_DATE_LENGTH` (70), `SAVE_FILE_NAME_LENGTH`
  (100), `SAVE_MISSION_NAME_LENGTH` (24), `SAVE_BLOCK_TAG_LENGTH` (5), `SAVE_CHECKSUM_SIZE` (4),
  `NUM_SAVED_RADIO_POSITIONS` (11), `SAVE_PLAYER_HEALTH_CAP` (200) and `SAVE_TIME_PASSED` (360), all marked
  `// real name unknown`. The 260-byte file names are windows.h's `MAX_PATH`.
- `savegame_overlay.cpp`:
  - every `SaveDataToWorkBuffer` / `LoadDataFromWorkBuffer` of one variable with a literal size (1, 2, 4 or 8) now
    passes `sizeof` of the variable (about 160 calls);
  - CTheScripts::Save and Load use script.h's `NUM_SCRIPT_BRAINS`, `NUM_BUILDING_SWAPS`, `NUM_INVISIBILITY_SETTINGS`,
    `NUM_VEHICLE_MODELS_BLOCKED_BY_SCRIPT`, `NUM_CONNECT_LODS_OBJECTS`, `NUM_ATTACHED_ANIM_GROUPS`, `MAX_STACK_DEPTH`
    and `SCRIPT_TEXT_LABEL_LENGTH`, and `SAVE_WORK_BUFFER_SIZE` for ScriptSpace's 51200-byte pieces;
  - the script's entity codes are local defines `SAVED_ENTITY_NONE/UNUSED/BUILDING/OBJECT/DUMMY`, and CStreaming::Save's
    0xff is `SAVED_STREAMING_NOT_LOADED`;
  - the other owners' names: `NUM_WEAPON_SLOTS`, `MAX_PASSENGERS`, Pool.h's `POOL_INDEX_SHIFT`, `NUM_CAR_GENERATORS`,
    `NUM_GANGS` and `NUM_ENTRY_EXITS`.
- `GenericGameStorage_overlap.cpp` and `PCSave.cpp` use the new names, `MAX_PATH` (and `MAX_PATH - 1` for the 259s) and
  `sizeof(TopLineEmptyFile) - 1` for the empty-file test.

About 260 literals.

## Decided

- `sizeof` in a work-buffer call gives the same constant: a variable whose size wasn't the literal's would have
  changed the build, and it matched. The ports read and write PC's format (#4421), and none of these variables is
  pointer-sized.
- pcsave.h keeps `DefaultPCSaveFileName[260]`: it includes only dma.h, so `MAX_PATH` may not be there.

## Next

- For other owners: the IPL save's 256 is ColAccel.h's `MAX_IPLDEFS`, which this file doesn't include. The garages'
  `aCarsInSafeHouse[20][4]` and `CarTypesCollected[4]` (garages.h), Stats.h's `StatMessage[128]`, the radio track
  manager's history sizes (`[14][8]`, `[14][40]`, `[14][15]`, AERadioTrackManager.h) and specialfx.h's
  `ms_user3dMarkers[5]` have no names yet; their save loops will use them once they do.
- Left: the months' `case 1` to `12`, SetShootingAccuracy(100), the mission name's 22 and 18 (commented), and
  ScriptSpace[3] (the global variables' size after the first GOTO).
