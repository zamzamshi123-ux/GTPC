# 2026-11-30: (mfu2) magic numbers, wave 2 follow-ups: vehicles and objects (#4605, part of #4452)

## Done

Wave 2's subsystem PRs named these values in their own headers and left other subsystems' call sites as literals.
These are the vehicles' and objects' call sites, switched to the merged names:

- Physical.h (#4573): `PHYSICAL_GRAVITY` for the 0.008f gravity in the buoyancy tests and constants (Automobile, Bike,
  boat, train, Vehicle), the planes', helis' and RC vehicles' lift and thrust forces (Vehicle.cpp), the door's and
  the breaking objects' fall, Bmx's sprint boost and Bike's player boost (34 literals). `PHYSICAL_MAX_STATIC_FRAMES`
  for the `> 10` / `= 10` static-frame caps in Object.cpp and Bike.cpp.
- Pad.h (#4573): `PAD_STICK_RANGE` for the `/ 128.0f` stick scales in Automobile, Bike, Bmx, boat, Heli, Planes,
  QuadBike and Vehicle (41 literals, `1.0f / 128.0f` included).
- Coronas.h (#4582): `CORONA_DEFAULT_PULL_TOWARDS_CAM` and `CORONA_DEFAULT_FADE_SPEED` in the RegisterCorona calls,
  switched by argument place: Automobile ×5, Heli, Vehicle (Bike's two keep their 30.0f fade; Vehicle's three with a
  0.3f/0.5f pull keep it and name the fade).
- Shadows.h (#4582): `SHADOW_DEFAULT_DEPTH` in Heli's explosion-light StoreShadowToBeRendered.

100 literals in 12 files. No new define and no new `#include`: every file already reached the header through its own
include lines before the use.

## Decided

- A name is used only where the value is the same quantity: Automobile's `GEARCHANGE_MULT = -0.008f` stays, and so do
  the 128.0f that aren't a stick (brightness scales, compressed collision vectors).
- handlingMgr.cpp's `fMass * 0.008f * 100.0f / nPercentSubmerged` stays a literal: the unit doesn't reach Physical.h.
- Long calls are re-wrapped at 120 columns.
