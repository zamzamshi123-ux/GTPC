# 2026-11-30: (mw3a) magic numbers, wave 3: other folders' uses of Control's names (#4609, part of #4452)

## Done

The Control agent (#4545) named these in Control's headers, and left the call sites in other folders as literals.
They switch here:

- garages.h's `NUM_CAR_TYPES_COLLECTED`, `MAX_STORED_CARS_IN_SAFEHOUSE` and `NUM_SAFEHOUSES` in savegame_overlay.cpp's
  CGarages::Save/Load loops over `CarTypesCollected[4]` and `aCarsInSafeHouse[20][4]` (6 literals). The names already
  size those arrays in garages.h, so no new name was needed.
- carctrl.h's `CAR_MAX_EXTENDED_REMOVAL_RANGE` for cargen.cpp's two `ExtendedRemovalRange = 255`, and
  `CAR_PASSENGERS_NO_LIMIT` for its SetUpDriverAndPassengersForVehicle(..., 99).
- carctrl.h's `CARRATING_*` for Population.cpp's vehicle lists: PickRiotRoadBlockCar's `!= 5/7/8`
  (BIG, MOPED, MOTORBIKE) and PickRandomCar's normal cars `case 0/1/2/8` (NORMAL, POORFAMILY, RICHFAMILY, MOTORBIKE).
- pathfind.h's `PF_HUGE_DIST` for the no-cutoff `999999.9f` of four FindNodeClosestToCoors calls: World.cpp's fallen
  peds and cars, and Ped.cpp's PositionPedOutOfCollision.
- onsctime.h's `NUM_ONSCREEN_COUNTERS` for hud.cpp's per-counter arrays (`CounterOnLastFrame[4]`,
  `CounterFlashTimer[4]`) and its three loops over them.

28 literals in 6 files. No new define and no new `#include`: every file already reaches the header through its own
include lines ahead of the use.

## Decided

- Other `999999.9f`s stay: they start a search for the closest thing that isn't a path search (record.cpp, pickups.cpp,
  boat.cpp, formation.cpp, Object.cpp's tree distance), or already have their own name (script.h, replay.h,
  TaskCarAccessories.h, gangwars.h). Duplicate names are left for a later pass.
- CopPed.cpp's `ExtendedRemovalRange = 255`, and Stats.cpp's and conversations.cpp's vehicle-list switches, stay:
  those units don't reach carctrl.h through their own includes.
- Stats.cpp has no `3` loop over the gang ratings any more. Its STRONGEST_GANG cases index GangRatings by the stat.
- garages.cpp's four `CarTypesCollected[n] = 0` stores are unrolled, and stay as they are.
