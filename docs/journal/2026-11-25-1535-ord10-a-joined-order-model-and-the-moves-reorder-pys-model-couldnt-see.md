# 2026-11-25: #3750 (ord10) a joined order model, and the moves reorder.py's model couldn't see

**Asked:** join pch5's precompiled-header rule (`waits.py`) with reorder.py's model of holds on a unit's own later
functions into one predictor of each unit's emission order, check it against the units already in place, classify
ord8's ~99 "no allowed fix found", and land what's backed.

**Baseline:** 87975575d, `matches`, `link7.py --compare` 148 of 11735 in 72 objects. Mine were 93 of them: not Camera.cpp
(ord9) and not pchm's 17 units (pch6).

## Done

- **The joined model** ([symptom](../symptoms/2026-11-25-1535-a-units-emission-order-is-its-il-records-in-order-held-on-a-late-pch-inline-a-later-or-held-own-record-or-an-implicit-member-first-used-there-except-in-a-call-cycle.md)):
  every `ex` record of the unit in order (its own functions and the header inlines it parses), held on a `.pch` inline
  past its offset (pch5), on a `.pch` inline that itself waits (ord6's rule inside the `.pch`: CVector::Magnitude), or on
  a unit record not compiled yet (a later one, a held one, an implicit `??4`/`??_G` generated after its first user, a
  class template's member at the unit's end), except where the reference is in a call cycle back to the caller. The
  held ones come out at the end in passes, in definition order. Of 347 cl 13 game units, it predicts 316 objects' own
  functions exactly: 255 of the 275 in place and 61 of the 72 that aren't (283 with pch5's and reorder.py's rules alone).
- **A search under it** (`search10.py`, scratch): one function moved anywhere, every successor's offset moved by its
  record's size, implicit members moving with their first user. What it finds is compiled through a new
  `reorder.py --order FILE` candidate, which runs try-func and renames guards as for reorder.py's own.
- **Landed, same bytes (148 to 136 on the baseline; 143 to 131 on 34c06c4c2, with pch6 and ord9 merged):**

  | unit | before | after | how |
  |-|-|-|-|
  | Collision.cpp | 1 | 0 | BuildCacheOfCameraCollision first |
  | QuadTree.cpp | 1 | 0 | CQuadTreeNode::InitPool first, Android's place |
  | VehicleModelInfo.cpp | 1 | 0 | CreateInstance after SetClump, Android's order |
  | CustomCarEnvMapPipeline.cpp | 1 | 0 | DuplicateCustomEnvMapPipeMaterialData after SetFxEnvShininess, Android's order |
  | TaskGangs.cpp | 1 | 0 | CTaskGoToVehicleAndLean::DoTidyUp after MakeAbortable, Android's order |
  | TaskPolice.cpp | 2 | 0 | CTaskComplexCopInCar::CreateSubTask ahead of CTaskComplexPolicePursuit's constructor, which it calls: it waits for it, and its three callers wait for it (Android's place, after CTaskComplexCopInCar's constructor, gives 4) |
  | EventHandler.cpp | 2 | 1 | ComputePedToChaseResponse after ComputePedEnteredVehicleResponse, Android's order; both stay above 4c2610 |
  | PedIntelligence.cpp | 2 | 1 | LoadDecisionMaker(const char *, uint8, uint8) ahead of the (const char *, CDecisionMaker &) one, Android's order |
  | Weapon.cpp | 3 | 2 | ProcessLineOfSight after HasWeaponAmmoToBeUsed, Android's order |
  | Object.cpp | 1 | 0 | IsObjectPointerValid calls IsObjectPointerValid_NotInWorld through Android's declaration, as Android's text has it, instead of the pool test written out: it waits for it |
  | Pools.cpp | 1 | 0 | CheckBuildingAtomics has Android's loop over the pool (it folds away); CPool<CBuilding>::GetSlot's copy comes at the unit's end, so it waits |

  `.bss` stays 241 of 241 and COMDATs from the wrong run 0. No declaration or include moves, so no count window moves.

## The ~99, by cause

On the baseline, 93 in my units. With the model and Android's text:
- **Code-less in ours, held in the original (9):** CRange2D/CRange3D::DebugShowRange, nullsub_343, nullsub_409,
  EmptyPathFindFunction, CPathFind::CheckGrid, CAEPedSpeechAudioEntity::GetSexForSpecialPed, CWeapon::CanBeUsedFor2Player()
  (16 bytes each), CPools::CheckBuildingAtomics (done). They come out after the unit's held functions in the original,
  so the original's bodies reached something that waits, and folded away. Android's bodies are as empty, or a
  stand-in (CheckGrid's #697 there), so there's nothing backed to write.
- **Held on a precompiled inline in ours, not in the original:** the original had more of its own IL ahead.
  AnimManager.cpp's GetAnimation(uint, CAnimBlock *) is 1,342 bytes short (CAnimBlendHierarchy::GetHashKey),
  cutscenecamera.cpp's FindSplinePathPositionVector 1,409 (CVector::operator+=; 195 with Android's definition order,
  184 with Android's forms in LoadPathSplines too), Timer.cpp's UpdateVariables 7,106 (CMaths::Min), loadingscreen.cpp's
  RenderSplash 16,265 (CRect).
- **Held on a late precompiled inline in ours:** AECollisionAudioEntity.cpp's ReportWaterSplash(CPhysical *) and
  TaskCollisionResponse.cpp's SetPlayerPadJolt, both on CVector::Magnitude, which waits for MagnitudeSqr in the `.pch`.
- **Held on a header inline the unit parses, itself held:** CPlaceable::GetPosition (Automobile.cpp's ProcessControl and
  MakeTyresMuddySectorList, tag.cpp's GetTagPos, Radar.cpp's CalculateCachedSinCos), TransformIntoWorldSpace
  (StencilShadows.cpp's two), CModelInfo::GetColModel, SetPosition, CColSphere's and CTaskSimpleAbseil's constructors.
  That is ord3's lead: what the original had ahead of Placeable.h.
- **Held on an own later function or an implicit member in ours:** AudioEngine.cpp's Shutdown (the `??_G` of
  CAEGlobalWeaponAudioEntity it deletes), replay.cpp's three (CPlayerInfo's implicit `operator=`, which waits for
  CPlayerPedData's; Android has no replay code), gamelogic.cpp (CAcquaintance's `operator=`), AEStreamingChannel.cpp's
  destructor (the in-class Stop()), Wanted.cpp, pickups.cpp, VehicleModelInfo.cpp (done), TaskBasic.cpp, TaskJumpFall.cpp,
  Ped.cpp, Population.cpp, fxSystem.cpp, TaskEmergencyServices.cpp, TaskGoTo.cpp.
- **Held in both, at another place in the tail:** the rest of the EARLY ones the model holds (Events.cpp, replay.cpp's
  TriggerPlayback and PlayReplayFromHD, carctrl.cpp's DragCarToPoint, WaterLevel.cpp's RenderBoatWakes, ...).
- Population.cpp: AddToPopulation in Android's place (before AddPed) would cross the mid-file WaterLevel.h include. The
  model's other leads (WaterLevel.cpp, streaming.cpp, Population.cpp) don't compile better, and carctrl.cpp with
  Android's ThisRoadObjectCouldMove stand-in in DragCarToPoint doesn't move.

## Next

- A two-move search (`search10.py --pairs`) over the units left, then the same `reorder.py --order` check.
- The model's misses: address-taken references (cheat.cpp) and a template member not waited for (OctTree.cpp).
- Scratch (backed up to ~/.cache/gtasa-maintainer/ord10/): `gather10.py`, `model10.py` (options LCK), `classify.py`,
  `search10.py`, `why.py`, `apply.py`, `trial.sh`, `bodydiff.py`, `g0.json` (the baseline's records).
