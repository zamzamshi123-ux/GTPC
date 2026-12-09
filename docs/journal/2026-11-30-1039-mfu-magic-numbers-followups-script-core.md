# 2026-11-30: (mfu) magic numbers, follow-ups: script, control, core and renderer (#4537, part of #4452)

## Done

The subsystem PRs named these values in their own headers and left other subsystems' call sites as literals until both
were in main. These are the script's, the other Control files', Core's, the renderer's and the save game's call sites,
switched to the merged names:

- Fire.h (#4526): `MAX_NUM_FIRES` in the scripts' `ActualIndex < 60` (script3 twice, script9, script12);
  `FIRE_DEFAULT_SIZE` in StartScriptFire's 0.8f (script3, script4 twice) and World.cpp's three StartFire calls;
  `FIRE_ENTITY_BURN_TIME` in World.cpp's two entity StartFires; `FIRE_DEFAULT_GENERATIONS` in World.cpp's two 100s.
- fxSystem.h (#4527): `FX_NO_ZROT`, `FX_LIGHT_MULT_FULL` and `FX_LIGHT_MULT_LIMIT` in the AddParticle calls of
  Fire.cpp (its steam), watercannon, weather, garages and script12 (12 calls).
- DamageMgr.h (#4510): `DT_ENGINE_ON_FIRE` for the engine status 225 in Fire.cpp twice, script6 and player.cpp.
- Ped.h (#4528): `NUM_WEAPON_SLOTS` in the `< 13` loops over m_WeaponSlots (script2, script6 twice, gamelogic).
- Vehicle.h (#4504): `MAX_PASSENGERS` in the passenger loops of gangwars, carctrl (twice) and savegame_overlay.
- ColPoint.h (#4534): `MAX_COLLISION_POINTS` for the `[32]` col point arrays in script5, World.cpp (CWorld's
  m_aTempColPts and gaTempSphereColPoints) and Physical.cpp (three), and World.cpp's `FilledColPointIndex < 32`.
- Frontend.h (#4535): `CONTROL_METHOD_MOUSE_KEYBOARD` and `CONTROL_METHOD_JOYPAD` for m_ControlMethod's 0 and 1 in
  ControllerConfig.cpp (nine) and osw.cpp (one).

About 75 literals. No new define and no new `#include`: every file already reached the header through its own
include lines before the use.

## Decided

- A name is used only where the value is the same quantity:
  - World.cpp's place fire (`StartFire(pos, 0.8f, true, NULL, 7000, 100, true)`) keeps its 7000: there it's a place's
    burn time, not an entity's (`FIRE_ENTITY_BURN_TIME`).
  - Fire.cpp's `SetEngineStatus(215)` stays: it's a level under DT_ENGINE_ON_FIRE that has no name.
  - script.cpp's `m_nMaxGenerationsAllowed = 99999` stays: `FIRE_NO_GENERATIONS_LIMIT` is 999999.
  - The StartFire generations 0, 1 and 2 stay literals.
- World.h's `m_aTempColPts[32]` and `gaTempSphereColPoints[32]` declarations stay literals: World.h doesn't include
  ColPoint.h (CColPoint is only declared there), and adding the include could change the copy order.
- Long calls are re-wrapped at 120 columns.
