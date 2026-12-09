# 2026-11-30: (mfu) magic numbers, follow-ups: vehicles and objects (#4537, part of #4452)

## Done

The subsystem PRs named these values in their own headers and left other subsystems' call sites as literals until both
were in main. These are the vehicles' and objects' call sites, switched to the merged names:

- Fire.h (#4526): `FIRE_DEFAULT_SIZE` and `FIRE_ENTITY_BURN_TIME` in the blow-ups' `StartFire(this, …, 0.8f, true,
  7000, 0)` (Automobile.cpp twice, Heli.cpp, Planes.cpp).
- fxSystem.h (#4527): `FX_NO_ZROT`, `FX_LIGHT_MULT_FULL` and `FX_LIGHT_MULT_LIMIT` in the AddParticle calls of
  Automobile, Vehicle, Planes, Floater, Object and BreakObject (29 calls). Each argument is switched by its place, so a
  call with `m_lightingFromCollision` or an `angle` keeps that and names the rest.
- Vehicle.h (#4504): `VEHICLE_HEALTH_ON_FIRE` for the 250.0f tests in Heli, Planes, boat and Bike, `MAX_PASSENGERS` for
  Planes' passenger loop, `FLYING_CONTROL_FROM_PAD` for boat.cpp's eight -9999.99f.
- Automobile.h (#4507): `NUM_BOUNCING_PANELS` in Planes' `i <= 3` loop, the original's overrun. The comment that
  explains the overrun moves above the loop to keep the line under 120 columns.
- Object.h (#4532): `MAX_TEMP_OBJECTS` in Automobile, WaterCreatures and WaterLevel, and `MAX_TEMP_OBJECTS_FOR_TOWELS`
  in WaterLevel's beach towels.
- ColPoint.h (#4534): `MAX_COLLISION_POINTS` for Bike's `aPedColPoints[32]`, and `MAX_COLLISION_POINTS - 1` for the
  `< 31` caps in Automobile and Bike.
- ColTriangle.h (#4534): `COL_LIGHTING_DEFAULT` in Vehicle.cpp's `SetCollisionLighting(0x48)`.

About 103 literals. No new define and no new `#include`: every file already reached the header through its own
include lines before the use.

## Decided

- A name is used only where the value is the same quantity: the burn time is FIRE_ENTITY_BURN_TIME only in the entity
  form of StartFire, and the generations `0` stays a literal.
- Long calls are re-wrapped at 120 columns.
