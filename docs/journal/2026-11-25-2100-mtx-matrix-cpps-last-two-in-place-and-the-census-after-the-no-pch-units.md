# 2026-11-25: #3750 (mtx) Matrix.cpp's last two in place, and the census after the no-PCH units

**Asked:** after #4153 (14 units built without the precompiled header, 121 to 89), put Matrix.cpp's last two in place
by definition order: `SetRotate(const CQuaternion &)`, which only matched in Android's place while the `.pch` held it,
and `SetUnity`, which comes out late. Then take a fresh census of what's left, apply whatever definition-order or
include-order moves the model finds, and record the rest per unit on #3750.

**Answer:** Matrix.cpp is at 0, so the game's functions out of place go from 89 to **87** of 11735, in 45 objects (46).
Nothing else moves under the model: ord10's single and paired search, Android's whole order (ord11's `andall.sh`) and
ord8's include search all leave every other unit as it is. The 87 are listed by cause below.

**Baseline:** 30fc2cf90, `matches`; `link7.py --compare` 89 of 11735 in 46 objects.

## Done

- **SetUnity** (59ae70) inlined `ResetOrientation`, which is defined below it, so cl held it to the unit's end. The
  original has it in place, ahead of ResetOrientation (59aea0). libGTASA's rows show why: every one of SetUnity's
  instructions is on its own lines, Matrix.cpp 216 to 219, with stores at :5 and :27 on each. None are on
  ResetOrientation's lines (222 to 227), and there's no inlined ResetOrientation. So the original wrote the twelve stores
  out, three to a line. Android's call to ResetOrientation gives the same bytes on both platforms, but its rows are
  wrong (Almamu/gtasa-android-matching#2713). Ours now writes the stores out. Same bytes, now in place.
- **SetRotate(const CQuaternion &)** (59bbf0) is in the original's held tail: Update, UpdateRW, operator=, SetRotate,
  the copy constructor, Attach, AttachRW, Invert(m), operator*, operator+ and the RwMatrix constructor. Without the
  `.pch`, nothing in the unit holds it at Android's place (after SetRotate(float, float, float)). It reaches only
  GetRight, GetForward and GetUp, which the unit now parses ahead of it. So it came out in the first pass. Moving only
  SetRotate doesn't help. At the file's end it comes out right after CompressFromFullMatrix, ahead of the held Update,
  so 1 is still out of place.
  - So Update, UpdateRW, operator= and SetRotate(const CQuaternion &) are now defined after CompressFromFullMatrix, in
    their address order, each one after the functions it calls. None of them waits now. The first pass ends with
    them, and the held constructors, Attach, AttachRW, Invert(m), operator* and operator+ still come out after them,
    as in the original.
  - `reorder.py --order` (scratch matrix.ord), 1 to 0. reorder.py's own search found the full address order (also 0,
    but 40 functions moved). These four are the fewest moves that give 0.
  - libGTASA defines all four higher up (Matrix.cpp 118, 146, 175, 344), so this is the original PC file's order only
    as its addresses give it. A comment at the moved block says so.
- **Gates** on the final tree: `matches`, 23343eaae1b8ec10, the patched sha256, try-func 0 failed,
  `--nonmatching --link-only` built, check-relocation 0 unexplained, `link7.py --nonmatching --check` 0,
  `gen-ide.py --check`, check-build-tools 0 problems. `.bss` 241 of 241, `.rdata` 304 of 333, `.data` 215 of 216, as
  on main. Matrix.cpp has no count-fragile function and no `.bss`.

## The census (87 in 45 objects, on this tree)

I re-ran ord8's `census.py` over every unit and ord10's `gather10.py`/`model10.py` (LCK, mix) on all 368 cl 13 game
units. The model predicts 320 of 347 units exactly. Each unit out of place, with the cause `classify.py` gives:

| unit | out | cause |
|-|-|-|
| Camera.cpp | 14 | count-fragile sides (ord9): 5 held on Placeable's GetPosition in ours, 8 held in the original, CalculateDerivedValues on CalculateFrustumPlanes |
| replay.cpp | 5 | the implicit `CPlayerInfo::operator=` generated after its first user (3 late in a chain), TriggerPlayback and PlayReplayFromHD held in the original |
| World.cpp | 4 | TriggerExplosionSectorList on GetBoundRadius, with TriggerExplosion behind it; TestForBuildingsOnTopOfEachOther held in the original; CameraToIgnoreThisObject (model puts it in place) |
| Radar.cpp | 4 | ClearActualBlip, nullsub_343 and AddBlipToLegendList held in the original; CalculateCachedSinCos on GetPosition (model inexact) |
| TaskCollisionResponse.cpp | 4 | CPointRoute's `??_G`, Magnitude, GetColModel, SetPosition: header inlines held in ours |
| carctrl.cpp | 3 | the two SteerAIBoat functions and DragCarToPoint held in the original |
| pathfind.cpp | 3 | EmptyPathFindFunction, CheckGrid, Shutdown held in the original (empty or almost empty bodies) |
| PlayerPed.cpp | 3 | nullsub_409 and MakeChangesForNewWeapon held in the original; TellGroupToStartFollowingPlayer (model in place) |
| TaskBasic.cpp | 3 | CTaskComplexUseEffectRunning's ctor and CTaskComplexSequence::DeRegister defined after their users (model inexact, 15) |
| FileLoader_overlay.cpp | 2 | LoadPedObject and LoadCdDirectory held in the original (model inexact) |
| loadingscreen.cpp | 2 | RenderSplash held on the `.pch`'s CRect ctor (16,267 B short), StartFading held in the original |
| Ped.cpp | 2 | CanBeDeleted inlines the later CanBeDeletedEvenInVehicle, Dress the later SetPedState; both in place in the original |
| Population.cpp | 2 | PedMICanBeCreatedAtThisAttractor on the later IsFemale; AddToPopulation (its move crosses the mid-file WaterLevel.h include, ord10) |
| StencilShadows.cpp | 2 | both GetStencilShadowDistSq on Placeable's TransformIntoWorldSpace |
| text.cpp | 2 | CKeyArray::Unload and CData::Unload held in the original |
| WaterLevel.cpp | 2 | RenderWakeSegment and RenderBoatWakes held in the original (model inexact) |
| Weapon.cpp | 2 | CanBeUsedFor2Player held in the original; StopWeaponEffect (model in place) |
| AnimManager.cpp | 1 | GetAnimation on the `.pch`'s GetHashKey, 1,344 B short |
| Timer.cpp | 1 | UpdateVariables on the `.pch`'s CMaths::Min, 7,106 B short |
| cutscenecamera.cpp | 1 | FindSplinePathPositionVector on the `.pch`'s CVector::operator+=, 1,409 B short |
| font.cpp | 1 | PrintChar on the `.pch`'s CRect ctor, 19,864 B short (its `.bss` proves `/Yu`) |
| TxdLoad.cpp | 1 | CreateTxdImageForVideoCard held in the original (its `.bss` proves `/Yu`) |
| AECollisionAudioEntity.cpp | 1 | ReportWaterSplash on Magnitude |
| AEStreamingChannel.cpp | 1 | the destructor on the in-class Stop |
| AudioEngine.cpp | 1 | Shutdown a pass later than the original's (on ReportFrontendAudioEvent, which libGTASA's Shutdown calls too) |
| gamelogic.cpp | 1 | the implicit `CAcquaintance::operator=` |
| fxSystem.cpp | 1 | ~FxSystem_c on the implicit ~CAEFireAudioEntity |
| Wanted.cpp | 1 | WorkOutPolicePresence on CPool<CPed>::GetSize, a template member generated at the end |
| TaskEmergencyServices.cpp | 1 | CreateSubTask on CTaskSimpleAbseil's ctor (model inexact) |
| TaskGoTo.cpp | 1 | ComputeDetourTarget on CColSphere's implicit ctor (ord11) |
| AEAudioHardwarePC.cpp, AEPedSpeechAudioEntity.cpp, AEWeatherAudioEntity.cpp, Range2D.cpp, Range3D.cpp, Shadows.cpp, glass.cpp, TaskAnims.cpp, TaskCar.cpp, TaskCarUtils.cpp, TaskSecondary.cpp | 1 each | held in the original, with nothing in ours (or Android's text) that would hold it |
| Events.cpp, PedIntelligence.cpp, streaming.cpp | 1 each | held in the original; the model would hold it in ours too, and cl doesn't (streaming: model inexact, 15) |
| EventHandler.cpp | 1 | IsKillTaskAppropriate late, where the model puts it in place |

By kind, outside Camera.cpp's 14:
- 38 come out early: held in the original, and nothing in ours holds them. For 10 of them, the model would hold them
  and cl doesn't.
- 5 wait on the `.pch` by a measured deficit.
- 10 wait on a header inline the unit parses (2 of them on Magnitude).
- 16 wait on the unit's own later or implicit members.
- 4 come out late where the model puts them in place.

## Searched, nothing found

- `search10.py --pairs` (150 s a unit, 44 units, not Camera): no unit improves where the model is exact, except
  Population.cpp (2 to 1, AddToPopulation after AddPed), which ord10 rejected because the move crosses the mid-file
  WaterLevel.h include. The inexact units' predicted gains (streaming 15 to 3, TaskEmergencyServices 8 to 2,
  WaterLevel 6 to 4, TaskGoTo 2 to 1) only reach the actual count or less.
- Android's whole order, with its declarations and past them (`andall.sh`): never better than the current order.
- ord8's `incsearch.py` (two rounds) on the 13 units held on a header inline or a `.pch` inline (Wanted, StencilShadows,
  Radar, World, TaskCollisionResponse, gamelogic, fxSystem, TaskEmergencyServices, TaskGoTo, AnimManager,
  cutscenecamera, Timer, AECollisionAudioEntity): no include move improves any of them.

## For the maintainer

- No other unit looks like a no-PCH candidate. Of the 5 held on the `.pch` by a deficit, font.cpp and TxdLoad.cpp have
  `.bss` that proves `/Yu` (pchm2). AnimManager.cpp, Timer.cpp, cutscenecamera.cpp and loadingscreen.cpp read headers
  with `.bss` (Timer.cpp's own `.bss` broke when Timer.h's bodies were left out of the `.pch`: pchx). Each would need
  the npch measurements before it could be listed, and I haven't made them.
- The SetUnity kind is worth checking wherever a function inlines a later-defined one of its own unit and the
  original has it in place: libGTASA's rows tell a body written out from a call. CPed::CanBeDeleted is one: its rows
  (Ped.cpp 6130 to 6148) are its own switch, not CanBeDeletedEvenInVehicle's (6153). But Ped.cpp's comment records that
  the switch written out doesn't give the original's code, so it stays.

## Next

- Camera.cpp's 14 stay with its count-fragile windows (ord9).
- The "held in the original" kind (38) is ord3's and ord10's open question: what the original's units had ahead
  of these functions.
- Scratch: scratchpad/mtx/ (census0.txt, class0.txt, g0.json, srch/, andall.txt, inc/), backed up to
  ~/.cache/gtasa-maintainer/mtx/ without g0.json.
