# 2026-12-04: (num5) the peds', events', bikes' and population's numbers (#4452)

## Done

- `Bike.h`, invented: `BIKE_PROCCONT_HELD_UPRIGHT` (2: ridden or driven, so ProcessControl holds the bike upright)
  and `BIKE_PROCCONT_BOGGED_DOWN` (4: the wheels are bogged down in sand), the bits ProcessAI and
  DoSoftGroundResistance add to nBikePCFlags; Bike.cpp and Bmx.cpp use them. Bike's lights take Vehicle.h's
  `VEHICLE_LIGHTS_IGNORE_DAMAGE`.
- Ped.cpp, invented: `ATTACHED_PED_WEAPON_AMMO` (30000: AttachPedToEntity's ammo).
- PedGroup.cpp: TaskGangs.h's `GANG_HASSLE_ATTACK`, `GANG_HASSLE_ABUSE` and `GANG_HASSLE_EYE_UP` for the three
  CTaskGangHasslePed types, and a comment for the members' subscripts and task arguments.
- Population.cpp: `MAX_PEDS_LOADED` for the two loops over CStreaming::ms_pedsLoaded, `ET_PEDQUEUE` for
  GetRandom2dEffect's type.

## Decided

- Comments next to num1's tuning ones for each file's ints: random chances and ranges, frame staggers, one-off
  durations, counts and colours (EventHandler.cpp's notes PC's 0xe0ff/0x967f ducks too), Bike.cpp's wheel line
  layout and siren cycle; and pNearEntities' 512.
- `#define`s and existing names only, no new includes. EventHandler.cpp only gets a comment (its count window).
  Same bytes.

`tools/bare-literals.py`: Ped.cpp 313 → 311, PedGroup.cpp 96 (its hassle types are 0-2), Bike.cpp 270 → 265, Population.cpp 134 → 131, EventHandler.cpp 140
(comment only).
