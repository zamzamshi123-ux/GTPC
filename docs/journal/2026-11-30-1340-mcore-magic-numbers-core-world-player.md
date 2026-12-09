# 2026-11-30: (mcore) magic numbers: the world, the entities, the renderer lists, the player, the wanted level and the ropes (#4543, part of #4452)

## Done

- `Core/World.h`: `WORLD_HALF_SIZE` (3000, CEntity::Add/Remove's clip), Process's `WORLD_NUM_COLLISION_PASSES` (4), the
  ground and roof tests' `WORLD_LINE_TEST_TOP_Z`/`_BOTTOM_Z` (±1000) and `WORLD_DEFAULT_GROUND_Z` (20), and
  RemoveFallenPeds/Cars' `WORLD_FALLEN_Z` (-100) and `WORLD_FALLEN_PED_RESET_Z` (-95). World.cpp's sector loops and
  clamps now use mgc's `NUM_SECTORS_X/Y`, `NUM_LOD_SECTORS_X/Y` and `NUM_REPEAT_SECTORS_X/Y` (the 14400, 900 and 256
  as products), and it also uses `NUM_MODEL_INFOS`, `CARBOMB_REMOTE`/`CARBOMB_NONE` and Camera.h's
  `CAM_COL_VARS_FOLLOW_CAR_NEAR_RANGE`.
- `Core/Entity.cpp`: entryexits.h's `EEFLAG_ENABLED`, `EEFLAG_IN_USE`, `EEFLAG_DELETE_AFTER_USE` and
  `EEFLAG_RANDOMLY_CLOSED` (the 2d effect's extra flags are the high byte), and the world clip.
- `Core/Renderer.h`: the render lists' sizes `MAX_VISIBLE_ENTITY_PTRS` (1000), `MAX_VISIBLE_LOD_PTRS` (1000),
  `MAX_VISIBLE_SUPERLOD_PTRS` (50) and `MAX_INVISIBLE_ENTITY_PTRS` (150). Renderer.cpp also uses zonecull.h's
  `ATTRZONE_TUNNEL`/`_TUNNELTRANSITION` and the sector grid sizes.
- `Core/player.h`: `PLAYER_SKIN_NAME_LEN` (32), `PLAYER_MAX_SCORE` (999999999), the stunt records'
  `PLAYER_STUNT_GRACE_TIME` (500) and shortest two-wheel/wheelie/stoppie (2000/5000/2000), hunger's
  `PLAYER_HUNGRY_HOURS` (48), `PLAYER_HUNGRY_MUSCLE_DELAY_HOURS` (24) and `PLAYER_HUNGRY_STAT_LOSS` (25), and
  `PLAYER_MAX_UPSIDE_DOWN_CHECKS` (6; the car's health then drops to `VEHICLE_HEALTH_ON_FIRE - 1`).
- `Core/Wanted.h`: the stars' points `WANTED_POINTS_LEVEL1`-`6` (50 to 4600), SetWantedLevel's
  `WANTED_POINTS_SET_MARGIN` (20, its 70 to 4620 written as level + margin), the maximum levels' caps
  `WANTED_POINTS_MAX_LEVEL1`-`6` (115 to 6900) and `WANTED_POINTS_MAX` (9200).
- `Core/ropes.h`: `ROPE_NUM_POINTS` (32) and `MAX_ROPES` (8), with Ropes.cpp's loops, the line count (2 * (points - 1))
  and the middle point.

About 150 literals. Every new name is invented (`// real name unknown`): Android has the literals.

## Decided

- The written-out sector maths (`/ 50.0f + 60.0f`, `(x - 60) * 50.0f`) stays, as in mgc's streaming entry; only the
  clamps and loop bounds are named.
- The explosion tuning in TriggerExplosion, the fire's place burn time 7000 (mfu's call), the closest-distance seeds
  (9999.9f) and the path searches' 999999.9f stay.
- Ropes.cpp's float segment maths (`/ 31.0f`, `* 31.0f`) stays: an int name there would change the expression's type.

## Next

- Init_overlay, FileLoader(_overlay), Stats, TimeCycle, Main/Game and the small units (#4543).
