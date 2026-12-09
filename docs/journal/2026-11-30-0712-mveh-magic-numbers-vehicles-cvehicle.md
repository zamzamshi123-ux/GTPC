# 2026-11-30: (mveh) magic numbers: vehicles, CVehicle (#4498, part of #4452)

## Done

- `Vehicles/Vehicle.h` gains, next to CVehicle:
  - `MAX_PASSENGERS` (8), `NUM_VEHICLE_UPGRADES` (15) and `NUM_SPECIAL_COL_MODELS` (4), for pPassengers, m_upgrades
    and the three special collision arrays, and Vehicle.cpp's loops over them;
  - m_nHealth's levels: `VEHICLE_HEALTH_FULL` (1000), `VEHICLE_HEALTH_EXTINGUISHED` (300), `VEHICLE_HEALTH_SMOKING`
    (650) and `VEHICLE_HEALTH_ON_FIRE` (250);
  - BombOnBoard's values `CARBOMB_NONE` to `CARBOMB_ONIGNITION_ACTIVE` (0 to 5), and the armed bombs' fuses
    `CARBOMB_TIMED_FUSE` (7000 ms) and `CARBOMB_ONIGNITION_FUSE` (1000 ms);
  - DoVehicleLights' flags `VEHICLE_LIGHTS_TWIN` (1), `VEHICLE_LIGHTS_IGNORE_DAMAGE` (4),
    `VEHICLE_LIGHTS_DISABLE_FRONT` (16) and `VEHICLE_LIGHTS_DISABLE_REAR` (32);
  - CarAlarmState's `CAR_ALARM_FITTED` (0xffff) and `CAR_ALARM_DURATION` (15000 ms);
  - FlyingControl's `FLYING_CONTROL_FROM_PAD` (-9999.99f).
- Vehicle.cpp also uses existing names: `MODELID_CAR_DOOR`..`MODELID_BODYPART_2` for 374..381, `FRONT_LEFT_WHEEL` /
  `FRONT_RIGHT_WHEEL`, World.h's `NUM_SECTORS_X/Y`, Stats.h's `DRIVING_SKILL` (160), and the vehicle animation groups
  `ANIM_VEH_VAN` to `ANIM_VEH_KART` for `ANIM_VEH_STD + 13` to `+ 18`.

About 81 literals.

## Decided

- Only Vehicle.cpp uses the new names here. Automobile.cpp, the bikes, Heli, Planes, train, garages, World.cpp,
  Physical.cpp, cargen and the car tasks have the same literals (bombs, health, light flags, alarm, the flying-control
  sentinel); they're for those files' own passes.
- DoVehicleLights' flags 2 and 8 have no reader in Vehicle.cpp (Automobile passes 3), so they stay unnamed.
- Left as they are: the rope and corona ids made from `this` plus an offset (Ropes', Coronas' and Shadows' sets), the
  pad axes' 128 and 255 (Pad's), the engine status values 215 and 225 (DamageMgr's), the guns' per-model rates of fire
  (each case already names its model), and the physics and particle tuning floats, whose meaning the code doesn't
  state.
- The sector clamp keeps its 120 (one past the last sector) as `NUM_SECTORS_X` / `NUM_SECTORS_Y`, as the original has
  it.
