# 2026-11-30: (mobj) magic numbers: objects (#4525, part of #4452)

## Done

- `Objects/Object.h`, all marked `// real name unknown`:
  - `MAX_TEMP_OBJECTS` (150) and `MAX_TEMP_OBJECTS_FOR_TOWELS` (145): CObject::nNoTempObjects' caps, which
    ProcObjects.cpp uses here and the vehicles', tasks' and water's code can use (#4498 asked for them);
  - `NUM_TEMP_OBJECTS_TO_FREE` (5): what CObject::Create frees when the pool is full;
  - `OBJECT_HEALTH_FULL`, `OBJECT_ANGLE_NOT_SET` (-1001) and `OBJECT_ANGLE_SET_ABOVE` (-1000) for a door's
    m_fOriginalAngle, `OBJECT_FADE_OUT_STEP`, `COVER_OBJECT_MIN/MAX_HEIGHT`;
  - ObjectDamage's `OBJECT_DAMAGE_IMPULSE` (150) and `OBJECT_FX_HIT_IMPULSE` (30), the fx offset's
    `OBJECT_FX_AT_HIT_POINT_BELOW` (-500), and `OBJECT_BURN_TIME` (3000 ms);
  - the SAM sites' `SAMSITE_*` (carrier side, northern limit, turn speeds, range, aim tolerance, fire interval) and the
    train crossings' `TRAINCROSSING_*` (train range, path-light range, barrier speed and open angle).
- `Objects/ObjectData.h`: `NUM_OBJECT_INFOS` (160), m_fxMode's `OBJECT_FX_NONE/ON_HIT/ON_DESTROY/ON_HIT_AND_DESTROY`,
  `OBJECT_INFINITE_MASS` (99999) and `OBJECT_INFINITE_MASS_MIN` (99998).
- `Objects/ProcObjects.h`: `MAX_PROC_SURFACE_INFOS` (128), `MAX_PROC_ENTITY_ITEMS` (512),
  `MAX_PROC_ALIGNED_OBJECTS` (200, the matrices), `MAX_PROC_OBJECT_DIST` (80).
- `Objects/BreakObject.h`: `MAX_BREAK_OBJECTS` (64). `Objects/CutsceneObject.h`: `NUM_WANTED_CS_VEHICLES` (6).
- Object.cpp's car-part and body-part range 374-381 is ModelInfo.h's `MODELID_CAR_DOOR`..`MODELID_BODYPART_2`.

About 67 literals.

## Decided

- Android has every one of these as a literal and libGTASA's DWARF names none, so every new name is ours.
- Left: physics tuning with no stated meaning (the static-speed test, buoyancy damping, the collision-step sizes, the
  break groups' spin and timers), the explosion's and shadow's arguments (their owners' parameters), the ropes' 32
  segments and 20000 ms (ropes.h), Physical's static-frame 10, and CObjectData::Initialise's 99999 in
  FileLoader_overlay.cpp.
