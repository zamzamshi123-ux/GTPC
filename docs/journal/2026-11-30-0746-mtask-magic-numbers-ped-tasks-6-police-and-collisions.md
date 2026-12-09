# 2026-11-30: (mtask) magic numbers: the ped tasks, part 6: TaskPolice, TaskCollisionResponse and TaskSecondary (#4501, part of #4452)

## Done

- `TaskPolice.h`: 42 defines (arrests, pursuits, killing criminals, cops in cars); about 115 sites.
- `TaskCollisionResponse.h`: 40 defines (a car hitting a ped, the pad jolt, the bonnet, walking round cars, objects
  and buildings); about 70 sites.
- `TaskSecondary.h`: 3 defines for the facial tasks; their case labels and arguments now use the existing
  `CTaskSimpleFacial::FACIAL_*`. 18 sites.
- Existing names: `CAutoPilot::MISSION_*` and `DRIVINGMODE_AVOIDCARS`, `CDecisionMakerTypes::DECISION_MAKER_PED_*`,
  `STATUS_PLAYER_DISABLED`, and `CAR_DOOR_RF`/`CAR_DOOR_LF` (TaskPolice.cpp now reads HierarchyIds.h, which holds only
  enums and defines).
- Every new name is invented and marked `// real name unknown`: Android has the literals, and libGTASA's DWARF has no
  enumerators for them.

## Decided

- `#define`s only, each the literal it replaces with the same suffix; negative values keep their minus at the use
  site or are parenthesised. The enumerators go into plain compares, case labels, array bounds and non-overloaded
  int parameters.
- Left: the seeks' 50000/1000 and the wander directions (other headers' values); the `5` criminals
  (copped.h's `m_aCriminalsImAfter`); the hit sides 0..3 (PedGeometryAnalyser's, no enum); the `* 60.0f` and
  `* 50.0f` unit conversions; the rest of TaskSecondary.cpp (duck, hold, pick up, put down).
