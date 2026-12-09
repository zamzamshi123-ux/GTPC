# 2026-11-30: (mveh) magic numbers: vehicles, water, handling, damage and the rest (#4498, part of #4452)

## Done

- `Vehicles/WaterLevel.h`: the water's grid (`NUM_WATER_BLOCKS_X/Y` 12, `WATER_BLOCK_SIZE` 500, `WATER_WORLD_EDGE`
  3000, each also as the float the code writes), CWaterLevel's arrays (triangles, quads, vertices, the blocks' list,
  the outside-world blocks, the water fog's patches), a list entry's `QUADSTRIS_TYPE_SHIFT` / `QUADSTRIS_INDEX_MASK`,
  `WATER_INTERIOR_HEIGHT`, `WATER_SEABED_DEPTH` and `BEACH_TOY_LIFETIME`. WaterLevel.cpp's block loops, bounds, clamps
  and entry tests use them, and `WATER_BLOCK_COORD` divides by `WATER_BLOCK_SIZE_F`. IsLocationOutOfWorldBounds_WS's
  `120`s are World.h's `NUM_SECTORS_X/Y`.
- `Vehicles/cargen.h`: `NUM_CAR_GENERATORS` (500) and the generators' coordinate and heading scales, no-remap and
  generate-forever values, night hours, parked-car limits, delays, ranges and interior height. cargen.cpp's vehicle
  list test is carctrl.h's `CARRATING_BIG`, and the hot dog seller is `MODEL_BMOCHIL`.
- `Vehicles/DamageMgr.h`: Android's `DAMAGE_COMPONENT_NONE`, the engine's status levels (`DT_ENGINE_SMOKING`,
  `DT_ENGINE_HEAVY_SMOKE`, `DT_ENGINE_ON_FIRE`, `DT_ENGINE_MAX`), and how m_Lights and m_Panels pack the statuses
  (`DT_*_STATUS_BITS` / `_MASK`). m_Wheel and m_Door are sized by `MAX_WHEELS` and `MAX_DOORS`, G_aComponentDamage by
  `CG_MAX`, and the aeroplane components count from `PLANE_STATIC_PROP`.
- `Vehicles/WaterCreatures.h`: the pool's size, a group's largest size, and Update's timings, distances and chances.
- `Vehicles/handlingMgr.h`: m_aHandlingData is sized by `VT_MAX`; the bike, flying and boat data sizes and
  `HANDLING_COLLISION_DAMAGE_MASS` are new.
- `Vehicles/VehicleAnimGroupData.h`: m_specialFlags' bits (`VAG_SPECIAL_*`), `NUM_VEHICLE_ANIM_GROUPS`, and the inline
  loops over `MAX_INOUT` and `MAX_DOOR_TIMES`.
- `Vehicles/Transmission.h` `NUM_GEAR_RATIOS`; `Vehicles/door.h` the turn speed's bounces off the open and closed
  angles.

78 defines, about 260 literals.

## Decided

- A negative literal is a unary minus on a positive one, so `-3000.0f` becomes `-WATER_WORLD_EDGE_F` with the same
  tokens. The grid has int and float forms (`* 500 + -3000.0f` and `* 500.0f - 3000.0f`) because a float form would
  change the int multiplies.
- The engine status levels are defined in DamageMgr.h. Automobile.cpp, Vehicle.cpp, Fire.cpp, player.cpp and others
  are left to their owners. `215` and `275` (Fire's and the garages' settings) aren't named.
- Not named here: the gravity `0.008f` (door.cpp, handlingMgr.cpp; it belongs to CPhysical), `nNoTempObjects`'s 150
  and 145 (CObject's), Floater's per-boat tuning tables, the waves' periods and lengths (int and float pairs inside the
  scheduler-sensitive sine expressions), the wake's fades, and `CreateCarGenerator`'s model range `400 to 630` (630 is
  no vehicle bound).
