# 2026-11-25: #3750 (ord11) five units in Android's order, and why Placeable.h's inlines are held

**Asked:** #3750, continuing ord10 (docs/journal/2026-11-25-1535-ord10-* and -1555-ord10-*): run its search
(`search10.py`, one move and then `--pairs`) on the 14 units it didn't finish, compile what it finds with
`reorder.py --order` and land what passes; work out why Placeable.h's header inlines (CPlaceable::GetPosition,
TransformIntoWorldSpace) are held, and whether an allowed header change frees them game-wide.

**Baseline:** e0a58c026 (#4140 and #4141 in), `matches`, `link7.py --compare` 130 of 11735 out of place, in 63 objects.

## Done

- **The searches** (ord10's model10 with options LCK, `--pairs`, 1,100 seconds a unit), on Ped, streaming, TaskAnims,
  TaskBasic, TaskCar, TaskCarUtils, TaskCollisionResponse, TaskEmergencyServices, TaskGoTo, TaskJumpFall, TaskSecondary,
  text, Automobile and WaterLevel. Leads in Automobile, TaskGoTo and TaskJumpFall; nothing in the others, where the
  model is exact but no one or two moves fix the unit (streaming and WaterLevel aside, where the model isn't exact:
  15 predicted against 1, 6 against 2).
- **Android's whole order, scored by the model:** each remaining unit's definitions in Android's order (reorder.py's
  `android_order`, under its declaration constraints and past them), and each out-of-place function moved alone to
  just after its Android predecessor. That found gangwars.cpp. tag.cpp's Android order came out by hand:
  `android_order` pairs overloads by address, so it swaps tag.cpp's two SetAlpha and two GetAlpha.
- **Landed, same bytes (130 to 121):**

  | unit | before | after | how |
  |-|-|-|-|
  | Automobile.cpp | 3 | 0 | ProcessControl right after SetDoorDamage, and DeadPedMakesTyresBloody then MakeTyresMuddySectorList right after ScanForCrimes, as in Android; ProcessCarWheelPair right after DoSoftGroundResistance (Android has the held ProcessSuspension between them). Its `#pragma optimize("", off)` region is kept around ProcessCarWheelPair alone: reorder.py's writer gives the closing pragma to the next function |
  | TaskJumpFall.cpp | 3 | 0 | CTaskComplexStuckInAir::CreateSubTask after its destructor, as in Android, not at the top of the file |
  | TaskGoTo.cpp | 2 | 1 | CTaskComplexGoToPointAnyMeans::CreateFirstSubTask right after CreateNextSubTask, as in Android |
  | tag.cpp | 1 | 0 | Android's order. GetTagPos third, held on CPlaceable::GetPosition, heads the held tail. SetAlpha(CEntity *) and GetAlpha(CEntity *) ahead of their RpAtomic overloads wait for them. That is the original's order exactly (EmptyTagFunction, which Android lacks, stays first) |
  | gangwars.cpp | 1 | 0 | Android's order; GANG_FOR_GROUP's macro and its comment stay right before CreateAttackWave, its only user |

  No declaration or include moves, so no count window moves. `.rdata` 303 of 333, `.data` 215 of 216 and `.bss` 241
  of 241 are unchanged.

## Placeable.h's held inlines

- **What holds them:** CPlaceable::GetPosition (both) inlines CMatrix::GetTranslate, at 0x4c3f in the `.pch`.
  TransformIntoWorldSpace(RwV3d &, const RwV3d &) reaches CVector's CVector(const RwV3d &). Placeable.h's inlines are
  bodies the unit parses itself, so they sit near the start of its `ex`. GetPosition is at 0x13ec in Automobile.cpp and
  Camera.cpp, 0x16b2 in tag.cpp and 0x2a38 in Radar.cpp, and past 0x4c3f only in units that parse more headers
  before Placeable.h (0x4c57, 24 bytes past, in World.cpp, script.cpp, CopPed.cpp and EmergencyPed.cpp). Under pch5's
  rule (docs/symptoms/2026-11-25-1428-*), GetPosition is held in 208 of the 285 units that parse it. The own functions
  that inline it wait for it, so they go to the held tail.
- **The original holds them too.** In those 208 units, 395 own functions wait for GetPosition directly, and 383 are
  where the original has them. With GetPosition's `.pch` references taken away in the model (as if it reached
  nothing precompiled), those units go from 159 predicted out of place to 355. Moving every record from Placeable.h's
  first inline on by -4096 to +4096 bytes (more or less IL ahead of the header) never predicts fewer than 159, and
  costs from -24 or +4096 (scratch `whatif.py`). Freeing TransformIntoWorldSpace takes its 3 to 4. So no declaration
  order in Placeable.h, or in the headers ahead of it, frees anything game-wide: the hold is the original's.
- **The ~12 that looked held on them:** most were definition order. Automobile.cpp's ProcessControl and
  MakeTyresMuddySectorList and tag.cpp's GetTagPos are now in the original's places (above). What's left: TaskGoTo.cpp's
  CTaskComplexAvoidEntity::ComputeDetourTarget(const CPed &) comes out one pass late. It waits for CColSphere's in-class
  constructor (PC's, as ProcessColModels' static arrays show), which waits for CSphere's implicit one, generated after
  it. StencilShadows.cpp's two GetStencilShadowDistSq copies (PC only, no Android text) also inline CVector::Magnitude,
  which holds them on its own. Radar.cpp's CalculateCachedSinCos, replay.cpp, Events.cpp, WaterLevel.cpp and
  TaskCollisionResponse.cpp's ComputeRouteRoundBigCar (on SetPosition) have no backed move found.

## Left

- 121 of 11735 out of place, in 59 objects. Without Camera.cpp and pchm's 17 units, the ones left are mostly the
  classes ord10 named: functions held in the original with Android's bodies as plain as ours (text.cpp's two Unload,
  TaskCar.cpp's StartBopping, TaskCarUtils.cpp's GetPositionToOpenCarDoor, TaskSecondary.cpp's ChoosePutDownHeight,
  TaskAnims.cpp's CTaskComplexPlayHandSignalAnim destructor), functions held one pass more or less than in the original
  (TaskCollisionResponse.cpp's CTaskComplexWalkRoundBuildingAttempt destructor waits for CPointRoute's `??_G`, generated
  after it), and the model's misses (streaming.cpp, WaterLevel.cpp).
- Scratch, backed up to ~/.cache/gtasa-maintainer/ord11/: `score.py` (the model's count for a given order or moves),
  `cand.sh` and `actual.sh` (a candidate's try-func and its compiled order), `andord.py`, `andmove.py`, `andall.sh` and
  `andscan.sh` (Android's order as candidates), `plac.py`, `plac2.py`, `whatif.py` and `free.py` (the Placeable.h
  measurements), and `g1.json` (every unit's records on the baseline).
