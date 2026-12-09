# 2026-11-30: (mfx) magic numbers: fire (#4514, part of #4452)

## Done

- `Core/Fire.h`: `MAX_NUM_FIRES` (60) for `m_Fires`, Update's `bFireUsed`, every loop over the fires and ProcessFire's
  random fire. StartFire's usual arguments `FIRE_DEFAULT_SIZE` (0.8f), `FIRE_ENTITY_BURN_TIME` (7000) and
  `FIRE_DEFAULT_GENERATIONS` (100, also CFire::Initialise's), Init's `FIRE_NO_GENERATIONS_LIMIT` (999999) and
  Initialise's `FIRE_REMOVAL_DIST` (60).
- The strength levels (`FIRE_MAX_STRENGTH`, `FIRE_STRENGTH_GROWTH`, `FIRE_LEVEL_BURN_TIME`, `FIRE_FADE_TIME`),
  StartFire's burn times, PlentyFiresAvailable's count, the water's rate, ProcessFire's catch, damage and spreading
  distances, Update's riot fires and fire groups, and CCreepingFire's grid shift and burn time.
- ReturnFloatMax's `3.402823466e+38f` is `FLT_MAX` (float.h's, the same float).

About 75 literals, all names invented and marked `// real name unknown`: Android has the literals.

## Left

- The engine status `225` / `215` (StartFire, StartScriptFire): mveh's `DT_ENGINE_ON_FIRE` in DamageMgr.h (#4510)
  names 225; switch once that merges.
- The steam's particles in ExtinguishPointWithWater, the coronas' and the glow shadow's arguments in Update, and the
  random chances (`& 31`, `& 127`, ...).
- Other owners' calls with Fire.h's values: Weapons' `StartFire(…, 0.8f, 1, 7000, 100)` (BulletInfo, ShotInfo; after
  #4506), World.cpp's, the vehicles' and roadblocks' `0.8f` / `7000`, Explosion.cpp's `TryToStartFireAtCoors(…, 10.0f)`,
  and the scripts' `ActualIndex < 60` checks (script3, script9, script12).
