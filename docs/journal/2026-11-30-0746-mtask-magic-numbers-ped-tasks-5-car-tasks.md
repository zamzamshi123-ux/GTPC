# 2026-11-30: (mtask) magic numbers: the ped tasks, part 5: the car tasks and TaskInterior (#4501, part of #4452)

## Done

- `TaskCar.h` (52 defines, 87 sites), `TaskCarAccessories.h` (25, 53), `TaskCarUtils.h` (27, 81),
  `TaskInterior.h` (34, 43): entering and leaving cars, the drive-to-point modes `DRIVE_TO_POINT_MODE_*` (switch
  cases), line-ups, bike pick-ups, the bopping, the interior house, office and shop tasks.
- `CAR_DOOR_FLAG_*` in TaskCarUtils.h: the getting-in/out door bits (1, 2, 4, 8 and their pairs), which TaskCar.cpp
  and TaskCarAccessories.cpp read through it.
- Existing names: `GETIN_ROT_STILL`, `PED_HEAD`/`PED_HANDL`/`PED_HANDR`, `PEDIK_SLOPE_PITCH`, `ABA_FLAG_USER4`,
  `CVehicleAnimGroup::ANIM_OFFSET_JACKED_LHS`/`RHS`, `STATUS_PLAYER_DISABLED` and `CAutoPilot::MISSION_CRUISE`.
- Every new name is invented and marked `// real name unknown`: Android has the literals, and libGTASA's DWARF has no
  enumerators for them.

## Decided

- `#define`s only, each the literal it replaces with the same suffix; negative values keep their minus at the use
  site or are parenthesised. The enumerators go into plain compares, case labels, array bounds and non-overloaded
  int parameters.
- `DRIVE_TO_POINT_BLOCKED_RADIUS_SCALE` (1.5) and `CAR_SET_PED_OUT_SIDE_STAND_SPEED` (0.1) stay doubles.
- Left, for their own headers: the passengers' loop bound and the alarm values (Vehicle.h), the engine status 225
  (DamageMgr.h), the vehicle anim groups' ids (no enum), the interior info types and anim blocks (Interior.h), the
  four box planes (PedGeometryAnalyser.h).
