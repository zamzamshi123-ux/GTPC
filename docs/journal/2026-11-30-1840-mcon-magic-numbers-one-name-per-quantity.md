# 2026-11-30: (mcon) magic numbers: one name per quantity, part A (#4621, part of #4452)

## Why

About 20 agents did #4452 in three waves at once, and each one named constants in its own subsystem's header. So some
quantities ended up with several names. A scanner (the agent's private `scan.py`) listed every numeric `#define` that
the #4452 commits added and grouped them by value. It found 279 values with more than one name. Most of those are
different quantities that happen to share a value, such as the many `8`s and `0.5f`s, and those stay separate. Only names
whose uses show the same quantity are merged here. The kept name lives in the most fundamental header that owns it.
Every use switches to it where its file already reaches that header through its own include lines (checked with
`sees.py`). An alias with no users left is dropped. No `#include` and no enumerator is added, and the bytes stay the
same.

## Done

- **The world's half width, `WORLD_HALF_SIZE` (World.h).** ColStore's and entryexits' quad-tree boxes, WaterLevel's
  float edge, Radar.cpp's tile origin and BulletInfo's flight limit all used their own copy of it, and those uses switch
  to it. `COLSTORE_WORLD_HALF_SIZE`, `ENTRYEXIT_WORLD_HALF_SIZE`, `WATER_WORLD_EDGE_F` and `BULLET_WORLD_LIMIT` are
  dropped.
  - Three names stay, each with a `// same as WORLD_HALF_SIZE (World.h)` comment:
    - `RADAR_MAP_HALF_WIDTH`, for Frontend.cpp, which doesn't reach World.h.
    - `GRIDREF_MAP_HALF_WIDTH`, because gridref.cpp doesn't reach World.h.
    - pathfind.h's `PATH_MAP_HALF_WIDTH`, which is Android's own name.
  - `WATER_WORLD_EDGE` (the integer form) stays, because a float name would change the integer code.
- **An interior's height, `WORLD_INTERIOR_MIN_Z` 950.0f (new in World.h).** The interiors are built high above the map.
  Six headers named the height above which the player, a car generator, a water quad or the camera counts as inside:
  `CARGEN_INTERIOR_HEIGHT`, `GAMELOGIC_INTERIOR_MIN_Z`, `GARAGE_INTERIOR_MIN_Z`, `POP_INTERIOR_MIN_Z`,
  `WATER_INTERIOR_HEIGHT` and `WEATHER_NO_CHANGE_HEIGHT`. Every user reaches World.h, so all six names go. Ped.cpp's
  attack-wave test `z > 950.0f` is named too.
  - The 900.0f heights stay: `PF_INTERIOR_MIN_Z`, `POP_INTERIOR_POPULATE_MIN_Z` and `WEATHER_NO_RAIN_HEIGHT`. They're
    a lower margin, a different quantity.
- **MakePlayerSafe's range, `PLAYER_SAFE_EXTINGUISH_RANGE` 10000.0f (new in player.h, next to CPlayerInfo).** It
  replaces `PHONE_EXTINGUISH_RANGE`, `RESTART_EXTINGUISH_RANGE` and `CUTSCENE_PLAYER_SAFE_EXTINGUISH_RANGE`, and
  script6.cpp's and script.cpp's literals. script2.cpp's 10.0f is a different range.
- **Time steps a second, `TIMER_STEPS_PER_SECOND` 50.0f (new in Timer.h).** The time step is a 50th of a second, and
  both `SCRIPT_SPEED_SCALE` (script3/4/8/9/11) and `STUNTJUMP_SPEED_SCALE` turned a per-step speed into a per-second
  one. Both are dropped. Timer.h's own four `/ 50.0f` (GetTimeElapsedInMilliseconds, GetTimeStepInSeconds and their
  NonClipped forms) use the name too. One of those inline bodies now wraps over 4 lines, with the same tokens.
- **A closest-node search at any distance, `PF_HUGE_DIST` (pathfind.h).** script/3/4/7/9's
  `SCRIPT_NODE_SEARCH_ANY_DISTANCE` uses switch to it, and the script.h name is dropped. script.cpp's two sites were
  done after #4620 merged.
- **The wander task's directions, `WANDER_NUM_DIRS` (TaskGoTo.h):** gangwars' `GANGWAR_WANDER_NUM_DIRS` is dropped
  (part B does the Task/ copies).
- **Comment only:** script.h's `ATTACHED_ANIM_GROUP_NAME_LENGTH` is AnimManager.h's `ANIM_GROUP_NAME_LENGTH`, which
  script.h doesn't reach.
- **Leftovers:**
  - script13.cpp's `DisablePlayerControls & 0x20` → `DISABLE_CONTROLS_SCRIPT` (Pad.h).
  - The `LookAt` calls in script8, script9 and conversations: speed 0.25f and blend time 500 →
    `LOOK_AT_DEFAULT_SPEED`/`_BLEND_TIME`, by argument position. Their priorities are 6 and 8, so they stay literals.
  - script8/9's `CTaskSimpleTriggerLookAt` calls: speed and priority 3 → `LOOK_AT_DEFAULT_SPEED`/`_PRIORITY`. Their
    blend time is 1000, which isn't the usual value.

## Kept apart (equal values, different quantities)

Some names share a value but measure different things, so they stay separate:
- the many small counts, masks and times;
- the 999999.9f sentinels that aren't path cutoffs (`GANGWAR_NO_GROUP_COORS`, `REPLAY_TEMP_OBJECT_CLEAR_RADIUS`);
- the car plate and road sign fonts' cell sizes;
- the 8-character text fields (script labels, menu keys, cutscene keys, mission names);
- tasks' own tuning that happens to match, such as the seek times and periods, the pistol ammo, the burst length and
  the move-blend acceleration.

The full decision table is in the PR body.
