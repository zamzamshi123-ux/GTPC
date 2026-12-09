# 2026-11-30: (mveh) magic numbers: vehicles, CAutomobile (#4498, part of #4452)

## Done

- `Vehicles/Automobile.h`: CAutomobile's arrays sized by the existing names (`MAX_CAR_NODES`, `MAX_DOORS`, and
  `MAX_WHEELS` for the 16 per-wheel arrays), and new defines, all marked `// real name unknown`:
  - `RHINO_NUM_SUSPENSION_LINES` (12: the four wheels' and the tracks' eight road wheels), for SetupSuspensionLines'
    line count, `aAutomobileColPoints`, and Render's and ProcessEntityCollision's ratio arrays;
  - `NUM_BOUNCING_PANELS` (3) and `NITRO_INFINITE_BOOSTS` (101);
  - `PROCCONT_EXTRA_GRIP`, `PROCCONT_MORE_GRIP`, `PROCCONT_SOFT_GROUND`, `PROCCONT_TAXI_BOOST`: ProcessControl's
    nCarFlags, which ProcessAI and DoSoftGroundResistance set;
  - `WHEELMATRIX_NO_TILT`, `_NO_STEER`, `_NO_HOVER_TILT`, `_NO_HOVER_SPRAY`: UpdateWheelMatrix's option flags (the
    rhino's 7 is the first three or'd).
- `Vehicles/Automobile.cpp`:
  - the 34 wheel loops' `4` and the local per-wheel arrays are `MAX_WHEELS`, the light loops' and LightDamage's
    `MAX_LIGHTS`;
  - the per-wheel members' literal indices `[0]` to `[3]` are eWheels' names (93 sites);
  - the dropped components' model ids 374-379 are ModelInfo.h's `MODELID_CAR_*`;
  - the door-close event is `DoorID + AUDIO_EVENT_CAR_BONNET_CLOSE`, as the file's other two door sounds have it;
  - the two sector clamps' `119` are World.h's `NUM_SECTORS_X/Y - 1`.

About 199 literals.

## Decided

- `m_aWheelAngularVelocity[1]` stays a number in the heli code: there it's the rotor's speed, not a wheel's.
- The bouncing-panel loops that run to 4 (`<= 3`, `< 4`) over a 3-panel array keep their literal, as Android's text
  has it; only the loop to 3 uses `NUM_BOUNCING_PANELS`. `m_fBasePositions[4]` has no reader, so its size stays.
- Left for the owners' headers (sibling PRs of #4498): the BombOnBoard values and fuse times and the health levels
  (Vehicle.h, #4504), the engine status levels (DamageMgr.h), the 32-point collision array's `31` (Collision), and
  the pad axes' ranges (Pad.h). Automobile.cpp can use them once those land.
- The physics tuning floats with no stated meaning (shake frequencies, burnout and friction forces) stay literals;
  most of the file's named tunables are already Android's static consts.
