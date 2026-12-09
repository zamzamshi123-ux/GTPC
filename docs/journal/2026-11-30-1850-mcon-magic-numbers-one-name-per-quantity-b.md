# 2026-11-30: (mcon) magic numbers: one name per quantity, part B (#4621, part of #4452)

## Done

Part A (#4622) explains the method. In short, it starts from a scan of the numeric `#define`s that the #4452 commits
added, grouped by value. Names merge only where their uses show the same quantity. Each use switches to the owning
header's name where its file already reaches that header. An alias left with no users is dropped. No `#include` is
added.

- **The wander task's directions, `WANDER_NUM_DIRS` (TaskGoTo.h).** CTaskComplexWander's 8 compass directions.
  `FLEE_WANDER_NUM_DIRS`, `MEDIC_WANDER_NUM_DIRS` and `INTERIOR_SHOP_NUM_WANDER_DIRS` are dropped. Part A took
  gangwars' copy.
- **The pad stick's range, `PAD_STICK_RANGE` (Pad.h).** `QUIT_CAR_ENTER_STICK_RANGE` is dropped.
- **A burning vehicle's health, `VEHICLE_HEALTH_ON_FIRE` (Vehicle.h).** CTaskGangHassleVehicle's peds flee once the car
  falls under 250 health, which is when it catches fire. `GANG_HASSLE_VEHICLE_FLEE_HEALTH` is dropped.
- **An entry exit's door search, `ENTRYEXIT_DOOR_RANGE` (entryexits.h).** CTaskComplexUseEntryExit made the same
  `FindNearestDoor` call with its own copy, `USE_ENTRY_EXIT_DOOR_RANGE`, which is dropped.
- **StoreStaticShadow's usual draw distance, `STATIC_SHADOW_DEFAULT_DRAW_DIST` (Shadows.h), by argument position.**
  `BLOOD_POOL_DRAW_DIST` (TaskBasic) and `TRAFFIC_LIGHT_SHADOW_RANGE` are dropped.
- **RegisterCorona's usual pull and fade speed, `CORONA_DEFAULT_PULL_TOWARDS_CAM` and `CORONA_DEFAULT_FADE_SPEED`
  (Coronas.h), by argument position.** `TRAFFIC_LIGHT_CORONA_PULL_TOWARDS_CAM` and `_FADE_SPEED` are dropped.
- **The largest ExtendedRemovalRange, `CAR_MAX_EXTENDED_REMOVAL_RANGE` (carctrl.h).** `KILL_CRIMINAL_CAR_EXTENDED_REMOVAL_RANGE`
  (TaskPolice) and `PLANE_EXTENDED_REMOVAL_RANGE` are dropped.
- **A closest-node search at any distance, `PF_HUGE_DIST` (pathfind.h).** `CREATE_CAR_NODE_SEARCH_RANGE` is dropped.
- **A vehicle's full health, `VEHICLE_HEALTH_FULL` (Vehicle.h).** The replay keeps health up to full before it packs
  it. `REPLAY_VEHICLE_HEALTH_MAX` is dropped.
- **A plate's characters, `CARPLATE_NUM_CHARS` (CustomCarPlateMgr.h).** VehicleModelInfo.cpp's `strncpy` uses it.
  VehicleModelInfo.h's `CARPLATE_TEXT_LENGTH` stays for its array: the header doesn't reach CustomCarPlateMgr.h, and
  its comment already says so.
- **A surface's plants, `PLANTSURFPROP_NUM_PLANTS` (PlantSurfPropMgr.h).** PC_PlantsMgr.cpp's and
  PC_PlantsMgr_overlay.cpp's loops use it. PC_PlantsMgr.h's `NUM_PLANTS_PER_LOCTRI` stays for its arrays, with a
  `same as` comment.
- **Comments only:**
  - record.h's `VEHICLE_RECORDING_MATRIX_SCALE` (Android's name) is `COMPRESSED_MATRIX_SCALE` (matrix.h).
  - 2DEffect.h's `ENTRYEXIT_TITLE_LENGTH` and `ENTRYEXIT_OPEN_ALL_DAY_SHUT_TIME` are also defined, identically, in
    entryexits.h. Neither header reaches the other, so both definitions stay.

No `#include`, no enumerator and no new name: every name kept here already existed.

## Kept apart

These share a value but are each task's own tuning, so they stay separate:
- the seek tasks' 50000/1000 time and period (ATTACK_, INVESTIGATE_, PROSTITUTE_, SCRIPT_, WALK_ALONGSIDE_,
  GANG_FOLLOWER_, SEEK_ENTITY_);
- the pistol's 1000 ammo (KILL_CRIMINAL_, KILL_PED_);
- the burst of 3 (FLEE_, GOTO_SHOOTING_BURST_LENGTH);
- the 0.07f move-blend acceleration (JETPACK_, PLAYER_);
- the 5000 wander minimum (GANGWAR_, GANG_);
- the 12-second beep (DARKEL_, ONSCREEN_TIMER_BEEP_SECS).

These are different arrays or fonts:
- InteriorGroup's and InteriorManager's 16 peds;
- the car plate and road sign fonts' 8x16 cells.
