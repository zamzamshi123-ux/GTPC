# 2026-12-04: (num3) Collision's, Fire's and fxLoad's numbers named (#4452)

The last three files num1 listed as not simple tuning.

## Done

- `DamageMgr.h`: `DT_ENGINE_FIRE_OUT` (215), where a burning engine's status drops when the fire is put out
  (CFireManager::StartScriptFire's burning car, CVehicle::ExtinguishCarFire), invented and marked `real name unknown`. Vehicle.cpp's two
  225s become the existing `DT_ENGINE_ON_FIRE`.
- Collision.cpp: World.h's `SECTOR_FROM_COORD` for BuildCacheOfCameraCollision's sector bounds (the same
  expansion, `Floor(x / 50.0f + 60.0f)`), Automobile.h's `MAX_WHEELS` and Bike.h's `NUM_BIKE_WHEEL_LINES` for
  IsThisVehicleSittingOnMe's ground pointers. The outcode masks already had their comment; 1.0e24f gets one.
- Fire.cpp: comments for the steam's random offset and the fires' glow colour. The fire's coronas' arguments are named
  in the ids PR.
- fxLoad.cpp: one comment for effects.fxp's version tests (the format's own numbers, 100 to 109, and the info blocks'
  0.7) and the text buffers.

`tools/bare-literals.py`: Collision.cpp 66 → 56, Fire.cpp 45 → 44, Vehicle.cpp 644 → 641; fxLoad.cpp's 68 stay
counted (the comment covers them).

## Decided

- The version numbers stay bare: they're the file format's, one test each, as Android writes them.
- `#define`s and existing names only, no new includes. Same bytes.
