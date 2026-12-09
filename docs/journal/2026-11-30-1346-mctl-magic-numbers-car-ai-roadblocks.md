# 2026-11-30: (mctl) magic numbers: the car AI, road blocks and traffic lights (#4545, part of #4452)

## Done

- `Control/carai.h`: 126 `CARAI_*` defines: the police's speeds, distances and wanted-level odds, the leave-car and
  drive-by timers, the heli and plane missions' distances, the stuck and reverse checks, the predator's gunner offset.
- `Control/autopilot.h`: 8 `AUTOPILOT_*` defaults for CAutoPilot's constructor and ModifySpeed's least speed.
- `Control/roadblocks.h`: 45 `ROADBLOCK_*` defines: the road block counts, distances, cars' and peds' placing, the
  scripted road blocks' fire and the cops' tasks.
- `Control/trafficlights.h`: 25 `TRAFFIC_LIGHT_*` defines (the underscore because `CBrightLight::TRAFFICLIGHT_*` are
  enumerators): the lights' shadow, corona and flash tuning, the ped signs' range.
- Existing names used: ModelIds.h's `MODEL_SWAT`, `MODEL_FBI`, `MODEL_ARMY`; PedType.h's `NUM_GANGS`; TaskGoTo.h's
  `WANDER_NUM_DIRS`; `CShinyText::HANDMAN` for RegisterOne's type (Android's specialfx.cpp has case 1 as HANDMAN).

All new defines are invented, marked `// real name unknown`: Android's carai, autopilot and roadblocks have the
literals, and its traffic-light names were already in PC's trafficlights.cpp.

## Decided

- The unit conversions (`1000.0f / 60.0f`, `m_fMaxFlatVelocity * 60.0f`, `1000.0f / ActualSpeed`) are left for one
  name in Timer or handling.
- roadblocks.cpp's barrier rotation and jitter lines stay as written (their comments tie the text to libGTASA's
  columns).
- Node `Width / 16.0f` in roadblocks.cpp is pathfind's `PF_HALF_WIDTH_SCALE` (#4545's first PR); left for a follow-up.
