# 2026-11-30: (mctl) magic numbers: garages, game logic, gang wars, rampages and cheats (#4545, part of #4452)

## Done

- `Control/garages.h`: 77 defines: the garage and stored-car array sizes, `GARAGE_FLAG_*` for AddOne's flags, door
  speeds and heights, CGarage::Update's distances, the respray and bomb shop prices, stats and smoke, the car checks
  and the message layout. Vehicle.h's `NUM_VEHICLE_UPGRADES`, `VEHICLE_HEALTH_FULL` and `VEHICLE_HEALTH_EXTINGUISHED`
  are used where they fit.
- `Control/gamelogic.h`: 47 defines: the death and arrest timers and fades, hospital and police fees, the two-player
  game's distances and timers, mission skip and the forbidden territories. Ped.h's `NUM_WEAPON_SLOTS` for the saved
  weapons' loops.
- `Control/restart.h`: `RESTART_OTHER_LEVEL_DIST_MULT`.
- `Control/gangwars.h`: 103 defines: the gangs a war is about (`GANGWAR_BALLAS`, `_FAMILIES`, `_VAGOS`, and the 4th and
  5th gangs' indices), the specific zones and ratings, the states' timers, wave sizes and weapons, the attack and
  defend rings, the provocation and the home zone. `NUM_GANGS`, `POP_INTERIOR_MIN_Z`, `CARRATING_GANG1`,
  `DRIVEBY_AI_ALL_DIRN`, `PICKUP_ONCE_TIMEOUT_SLOW` and ModelIds.h's weapon models are used.
- `Control/darkel.h`: 24 defines: RegisteredKills' size, the rampage's message times, layout and "any" model kinds.
  hud.h's `HUD_RIGHT_MARGIN` for its right edge.
- `Control/cheat.h`: 35 defines: the cheat string's length, the weapon sets' ammo, the cheats' timers and tuning;
  ModelIds.h's `MODEL_*` for the cheat cars and peds.

All new defines are invented and marked `// real name unknown`: Android has only the literals.

## Decided

- gamelogic.cpp's `(rvs)` note counts our source columns with the literal 3000; it now says so.
- Map coordinates, the "nothing found yet" sentinels, PassTime's clock arithmetic, CPad::Mode's cases, the bomb shops'
  0..19 indices and cheat.h's `[92]` arrays (NUM_CHEATS is declared later in the class) stay as literals.

## Next

- savegame_overlay.cpp's CGarages::Save/Load loops (`4`, `20`) could use `NUM_CAR_TYPES_COLLECTED`,
  `MAX_STORED_CARS_IN_SAFEHOUSE` and `NUM_SAFEHOUSES`; Stats.cpp's `3` over GangRatings `GANGWAR_NUM_GANG_RATINGS`.
- Pad.h (the 256 keys) and Streaming.h (the 8 random ped slots, -2 empty) would own the names cheat.cpp needs.
