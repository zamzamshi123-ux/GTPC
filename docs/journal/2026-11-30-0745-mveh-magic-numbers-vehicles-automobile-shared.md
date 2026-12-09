# 2026-11-30: (mveh) magic numbers: vehicles, CAutomobile's shared levels (#4498, part of #4452)

## Done

- Automobile.cpp uses the names its sibling PRs added to the owners' headers:
  - Vehicle.h (#4504): `VEHICLE_HEALTH_ON_FIRE` for the four `250.0f` health tests; `CARBOMB_*` for BombOnBoard's
    values and `CARBOMB_TIMED_FUSE` / `CARBOMB_ONIGNITION_FUSE` for the two fuses; `FLYING_CONTROL_FROM_PAD` for the
    flying-cars cheat's four `-9999.99f`s;
  - DamageMgr.h (#4510): `DT_ENGINE_SMOKING`, `DT_ENGINE_HEAVY_SMOKE` and `DT_ENGINE_ON_FIRE` for the engine status
    levels.

About 22 literals.

## Decided

- Stacked on #4507 (CAutomobile), #4504 (CVehicle) and #4510 (DamageMgr): it merges those branches, so it lands after
  them, and its own change is this commit's Automobile.cpp.
- DoVehicleLights' `0` and `3` stay numbers: #4504 names flags 1, 4, 16 and 32, and nothing says what 2 is.
