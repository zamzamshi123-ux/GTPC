# 2026-11-30: (mveh) magic numbers: vehicles, bikes (#4498, part of #4452)

## Done

- `Vehicles/Bike.h`: `NUM_BIKE_WHEELS` (2) and `NUM_BIKE_WHEEL_LINES` (4, two suspension lines to a wheel), for CBike's
  wheel and line arrays and Bike.cpp's and Bmx.cpp's loops over them and the col lines CBike's constructor allocates.
  `BIKE_LINE_NOT_SET_UP` (99999.99f, the constructor's mark for SetupSuspensionLines), `BIKE_BURN_TIME_TO_BLOW_UP`
  (5000 ms) and `BIKE_NO_KNOCKOFF_DIRECTION` (-10, DamageKnockOffRider's direction before the driver's).
- `Vehicles/Trailer.h`: `TRAILER_NO_SUPPORTS` (-1000.0f, m_fSupportExtension for the baggage trailers, at its 10 tests
  and NoSupportRequired), `NUM_TRAILER_SUPPORTS` (2), `TRAILER_SUPPORT_LINE_LEFT/RIGHT` (4 and 5, after the four
  wheels' lines), `NUM_TRAILER_LINES` (6) and ScanForTowLink's `TRAILER_TOW_SCAN_RANGE` and
  `TRAILER_TOW_SCAN_MAX_ENTITIES`.
- MonsterTruck.cpp/.h and Trailer.cpp: the four wheels' loops, arrays and col disks are DamageMgr.h's `MAX_WHEELS`, and
  the rear wheels' tests and the wheel piece-type switch use `eWheels`' names.

About 139 literals.

## Decided

- `m_aBikeNodes[10]` stays a literal: `MAX_BIKE_NODES` (HierarchyIds.h) isn't visible where Bike.h is read by Control's
  and Core's units, and a new include could move the count-fragile functions.
- Left for their owners: the static-frame count `10` (Physical's, shared with Object.cpp and carctrl.cpp), the siren
  coronas' ids (`this + 21`, `+ 22`) and the siren's 512 ms cycle (shared with Automobile.cpp), the horn counter
  (`& 127) + 150`, `m_cHorn = 45`, shared with Automobile.cpp and carai.cpp), the collision points' 32 / 31 (Collision's
  and CWorld's), and the pad's 128 / 255 axis ranges.
- The tuning floats already have Android's static-const names in these files; the rest are one-off coefficients whose
  meaning the code doesn't state, so they keep their literals. QuadBike.cpp needed no change.
