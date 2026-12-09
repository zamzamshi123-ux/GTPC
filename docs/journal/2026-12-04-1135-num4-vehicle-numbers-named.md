# 2026-12-04: (num4) the vehicle's numbers named (#4452)

Vehicle.cpp's floats are tuning and already covered by the file's comment from #4974-#4978. This PR takes its masks,
timers and ids.

## Done

- Existing names where it's the same quantity: Vehicle.h's `RANDOM_VEHICLE`, `MISSION_VEHICLE`, `PARKED_VEHICLE` and
  `PERMANENT_VEHICLE` (CanBeDeleted's switch on VehicleCreatedBy), carctrl.h's `CARRATING_GANG1` and
  `CARRATING_GANG10` (SetupPassenger's gang car ratings) and Pad.h's `PAD_HORN_HISTORY_SIZE` (the siren's horn history,
  `+ 4` and `+ 3` written as `+ PAD_HORN_HISTORY_SIZE - 1` and `- 2`, the frame before and the one before that).

## Decided

- Comments in place of names: the stored collision lightings (four, two from each stored poly), the delayed
  explosion's 1-3 s, the plane guns' rate of fire per model, FirePlaneGuns' pad shakes and ammo, the lights' hours and
  weather test, the headlight beam's fan of four triangles, the alarm's 256 ms flashing and the clump's fade steps.
- `#define`s and existing enums only, no new includes. Same bytes.

`tools/bare-literals.py`: Vehicle.cpp 626 → 615 counted literals.
