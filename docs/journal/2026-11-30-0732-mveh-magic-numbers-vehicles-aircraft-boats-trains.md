# 2026-11-30: (mveh) magic numbers: vehicles, helis, planes, boats and trains (#4498, part of #4452)

## Done

- `Vehicles/Heli.h` (47 defines): the random helis (`NUM_RANDOM_HELIS`), the search lights a frame draws, the SWAT
  ropes and their times, the search light's target history, ranges, night hours and the gun's per-wanted-level waits,
  damage and fire interval; the rotor's speeds (spin up, flying, spin down, the "wooop" window); GenerateHeli's and
  UpdateHelis' distances, heights, Mount Chiliad's spot, cruise speeds and timer. GenerateHeli's `488`/`497` are
  `MODEL_VCNMAV`/`MODEL_POLMAV`, the wheel loop is `MAX_WHEELS`.
- `Vehicles/Planes.h` (22 defines): a plane's default heights and removal range, the Hydra's nozzles, its fire's time,
  FindPlaneCreationCoors' distances and heights, and DoPlaneGenerationAndRemoval's count, timers, removal ranges and
  cruise speed. The doors' `Init(.., 3, 1, 16)` use door.h's `DOOR_*` (as Android has them), `nComp == 19` is
  `PLANE_AILERON_L`, the wheel loops are `MAX_WHEELS`, and the generated heli's rotor is `HELI_ROTOR_MAX_SPEED`.
- `Vehicles/Boat.h` (11 defines): the unlocked-heading sentinel, the wake's points, boats and quadrants, and the damage
  impulse, smoke, fx range and blow-up time. The flying propeller's `379` is ModelInfo.h's `MODELID_CAR_WHEEL`.
- `Vehicles/train.h` (26 defines): the stations, the train configurations and carriages, the track file's buffer, a
  station stop's times and distances, and DoTrainGenerationAndRemoval's times, ranges and speeds. TrainConfigs' model
  ids are `MODEL_FREIGHT`, `MODEL_STREAK`, `MODEL_FREIFLAT`, `MODEL_STREAKC` and `MODEL_TRAM`; `Door[6]` is
  `MAX_DOORS`, the node loop `MAX_TRAIN_NODES`, and the sector clamps World.h's `NUM_SECTORS_X/Y - 1`.

About 255 literals.

## Decided

- Floats are named only as whole tokens; derived integer forms are `NUM_HELI_SEARCHLIGHT_SAMPLES - 2` and
  `NUM_BOAT_WAKE_POINTS - 1`. The search light cone's 40 segments (`PI / 20.0f`, `i == 10`, `82` vertices) stay, since
  naming them would rewrite float expressions.
- InitHelis' second loop clears only 2 of the 4 search lights with a bare `2`: it isn't the heli count, so it isn't
  `NUM_RANDOM_HELIS`.
- Left as literals: the zones' and places' coordinates (AreWeInNoPlaneZone, AreWeInNoBigPlaneZone, the slow train
  section) where nothing says what they are; the shared vehicle values (250 health, the `+ 3000` removal range timer,
  the blow-up's havoc and stat, `-9999.99f` in FlyingControl, DoVehicleLights' flags, the 8 passengers, BouncingPanels'
  3), which belong to Vehicle.h or Automobile.h; Boat.h's `m_aBoatNodes[12]` and train.h's `m_aTrainNodes[17]`, since
  neither header sees HierarchyIds.h's `MAX_BOAT_NODES`/`MAX_TRAIN_NODES` and a new include could move symbols.

## Learned

- train.cpp's comment on GenTrain_TrainConfig says libGTASA's line table has a 26-character constant name for the
  tram configuration's `8`: `FIRST_SF_TRAM_TRAIN_CONFIG` is that long (the real name is still unknown).
