# 2026-11-30: (mctl) magic numbers: the paths and the car control (#4545, part of #4452)

## Done

- `Control/pathfind.h`: 49 `PF_*` defines for pathfind.cpp: the eighths the nodes' coordinates and widths are stored in,
  the highest node density, the searches' distances (no cutoff, no path, the closest-node start), DoPathSearch's list
  margin, FindNextNodeWandering's compass octants, the ped creation's tries, radii and ground probe, the closest-node
  weights and rings, the permanent node switches, the streaming period and ranges, and the interiors' ranges and groups.
- `Control/pedpath.h`: the ped path grid (40 x 40 cells), its cell size, step costs and buckets; pedpath.cpp's four
  sector conversions now use World.h's `SECTOR_FROM_COORD` and `NUM_SECTORS_X/Y - 1`.
- `Control/curves.h`: the curves' speed and distance tuning.
- `Control/carctrl.h`: Android's `CARRATING_RICHFAMILY`, `_MOPED`, `_MOTORBIKE`, `_LEISUREBOAT`, `_WORKERBOAT` and
  `_BICYCLE` (2, 7-11), and 228 invented defines in commented groups: the car counts and timers, creation and removal
  distances, the police, ambulance and fire truck dispatch, the follow-path, chase, ram, block, escort, park and racing
  tuning, the plane and heli missions' distances and heights, the train and recording speeds, and the extended removal
  range and passenger limit.
- carctrl.cpp: about 450 literal sites. Existing names used: World.h's `SECTOR_FROM_COORD`/`NUM_SECTORS_*`, ModelIds.h's
  `MODEL_PREDATOR`, `_COACH`, `_BUS`, `_FBIRANCH`, `_ENFORCER`, `_BARRACKS`, `_RHINO`, population.h's
  `NUM_LOADED_GANG_CAR_GROUPS`, `MAX_CARS_IN_CAR_GROUP` and `POP_INTERIOR_MIN_Z`, PedType.h's `NUM_GANGS`, pathfind.h's new
  `PF_HUGE_DIST`, `PF_MAX_DENSITY` and `PF_HALF_WIDTH_SCALE`, script.h's `SCRIPT_FIND_GROUND_Z` and DamageMgr.h's
  `REAR_RIGHT_WHEEL`.

All invented names are marked `// real name unknown`: Android's Control files have only the literals (apart from the
names PC already had), and libGTASA's DWARF has no enumerator for them.

## Decided

- pathfind.h only gains defines: its own inlines' `8.0f` and `apHashTable[512]` stay.
- ComputeRoute's `pathNodes[8]` is CNodeRoute's `MAX_NUM_ROUTE_ELEMENTS`, but that enum is private to CNodeRoute.
- pedpath's diagonal offsets (±39, ±41) aren't rewritten as `PEDPATH_GRID_SIZE ∓ 1`.
- carctrl's steering, pedal and flight-control gains inside the control loops, the random-number masks, the percentage
  draws and the "nothing found yet" sentinels stay as literals.

## Next

- cargen.cpp and CopPed.cpp set `ExtendedRemovalRange = 255` and pass `99` passengers: carctrl.h's
  `CAR_MAX_EXTENDED_REMOVAL_RANGE` and `CAR_PASSENGERS_NO_LIMIT` fit (their owners').
- Other files' 999999.9f path cutoffs could use `PF_HUGE_DIST`.
