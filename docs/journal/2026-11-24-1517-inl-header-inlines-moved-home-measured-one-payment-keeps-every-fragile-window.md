# 2026-11-24: #3750 (inl) header inlines moved home, measured: 79 keep their bytes, and one payment keeps every fragile window

**Asked:** measure moving home the functions our `.cpp` files define that Android has as header inlines (ord7's scratch
`hinl.py`, said to be 386), after the maintainer's rule that inlines outside their own `.h` are most likely wrong and
move the counts. Check the list, move what keeps the bytes in a scratch branch, measure the order, the count-fragile
windows and the `.bss`, and say whether one combined payment brings every fragile window back. Land nothing.

**Baseline:** main at d7b56e3c7 (#4086), `matches`. `link7.py --compare`: 295 of 11810 functions out of place in 98
objects, 0 of 16173 COMDATs taken from an object whose run of code isn't the original's, `.bss` 240 of 240 objects
laid out as the original's. ord7's scratch `sweep.py` (raw, before any reorder): 282, `.bss` out of order 0.

## The list

`hinl.py`'s rows are every matched function of a `src/Game` `.cpp` whose `Class::Name` Android has as a header inline:
3180 addresses. Its 386 aren't definitions. Most of them are rows of a static inline whose unit only calls it
(trafficlights.cpp's CTimeCycle::GetSpriteSize), and our TimeCycle.h already has it in the class. Checked one by one
(scratch `census.py`, then `mover.py` matching the parameter types against the symbol, through `llvm-undname`):

| | |
|-|-|
| in the class in our home header already | 2995 |
| `inline` after the class in our home header already | 52 |
| not home | 132 |
| of those, Android's inline is another overload (by parameter count 25, by type 12: CAutomobile's five `eDoors` door functions, CVehicle::GetDooorAngleOpenRatio(eDoors), the CMatrix copy constructor, FromMultiply(CMatrix, CVector), GetPedStatInfo(char *), GetAnimationBlock(char *), SaveDataToWorkBuffer and LoadDataFromWorkBuffer(void *, int)) | 37 |
| of those, already home in another row's overload | 5 |
| Android's explicit `virtual ~X() {}` where ours, and PC's copy, is the implicit one (no vtable store): CAEAudioHardware, CAEWeaponAudioEntity, CAEPedWeaponAudioEntity, CTaskSimpleSetCharDecisionMaker, CTaskSimpleSetCharIgnoreWeaponRangeFlag, CTaskSimpleRunNamedAnim, CTaskComplexGoToPointShooting, CTaskSimplePickUpEntity, CTaskSimplePutDownEntity | 9 |
| **really defined outside their header** | **81** |

## Moved (scratch branch inl-measure)

All 81 were moved at once into the class in Android's header (`mover.py` for the 76 out-of-line `.cpp` definitions, by
hand for the rest), each with our body:

- the task classes' virtual GetTaskType, Clone and MakeAbortable: TaskCollisionResponse.h 30, TaskBasic.h 8, TaskGoTo.h
  6, TaskAttack.h 4;
- CAutomobile's five `uint32` door functions and GetRearHeightAboveRoad, CVehicleModelInfo's Init, GetModelType and
  GetAnimFileIndex, CEventInteriorUseInfo's constructor and five virtuals (TaskInterior.cpp), CAudioEngine's
  constructor and destructor, CAEStreamingChannel's Stop() and SynchPlayback, CBug's and CColourSet's constructors,
  ~CHudColours, GenPointInTriangle, SpeedFXManualSpeedForThisFrame, CPad's SetMapPadOneToPadTwo and SetDebugCamPC,
  GetDecisionMakerTypes (ord7's);
- the three a `.cpp` defined `inline` (Game.cpp's CTaskSimpleFight::Shutdown and Main.cpp's
  CHeli::GetNumberOfHeliSearchLights, both FAKEMATCH #4061, and Vehicle.cpp's CVehicle::GetHeightAboveRoad), and
  TaskGangs.cpp's in-file class CTaskLeanOnVehicle, moved to TaskGangs.h ahead of CTaskComplexPassObject, where Android
  has it.

**Evidence against, 2 (left out):** CPad::SetInputOccured and InputHowLongAgo. In the class, Pad.obj emits no copy
(every call inlines). The only copies are TaskPlayer.obj's and pickups.obj's, but PC's (53f200, 53f210) are in
Pad.cpp's run. So PC had them out of line, as Pad.h's comment says. GetHeightAboveRoad keeps our body: Android's
`-CModelInfo::GetColModel(m_nModelIndex).GetBoundBoxMin().z` changes its 7 bytes.

**The other 79 keep every function's bytes.** The build differs only in count-fragile functions. 74 of the moves broke
4c2610, 51a740, 52fe10, 55a780 and 5f8180, and all 79 together break only 51a740 (4 bytes) and 52fe10 (3).
CEventInteriorUseInfo's constructor in the class leaves TaskInterior.cpp's code as it is, and the TaskCollisionResponse
Clones in the class leave EventHandler.cpp's as it is, apart from its fragile 4c2610. The comments that said otherwise
(EventHandler, TaskInterior) were about the count.

## Measured (79 moves, with the payment and `.bss` fixes below)

- `link7.py --compare`: **284 of 11735 functions out of place in 99 objects** (main: 295 of 11810 in 98; the 75
  moved functions are COMDAT copies now, not counted as any object's own). **COMDATs from the wrong object's run: still
  0 of 16173.** LINK keeps every moved inline from an object whose run is where the original has it, which fits each
  one having been a header inline that the first object to call it emitted.
- Raw sweep (before any reorder): 282 to 271. Events.cpp 8 to 3, PedIntelligence.cpp 7 to 4, Init_overlay.cpp 2 to 0,
  AudioEngine.cpp 2 to 1, CustomCarEnvMapPipeline.cpp 2 to 1, TaskGoTo.cpp 8 to 7, script4.cpp 1 to 0. Worse:
  AEStreamingChannel.cpp, script.cpp and script10.cpp 0 to 1, still to reorder.
- `.bss`, ord4's `bsscmp.py` against main's sweep: two units change. Heli.cpp puts NumberOfSearchLights after
  bHeliControlsCheat, because the in-class GetNumberOfHeliSearchLights touches it first. PedIntelligence.cpp puts
  m_pPedDecisionTypes last (ord7's finding). Fixed the 0731 way: `= false` on bHeliControlsCheat, and `= 0` on
  ms_fThresholdDotProduct and m_sDeadPedWalkingTimer, defined in Android's order (ms_fThresholdDotProduct first). After
  that, every unit has main's name order and link7 has `.bss` 240 of 240.
- Count-fragile windows (`count-windows.py --shifts -16:15` with the moves, against main's build): every function
  matches at 0 except two:

| function | matches at | off by |
|-|-|-|
| 51a740 (Camera) | -3..-1, +4..+15; with 518500 -7..+15, 51b120 -6..+15, 51b850 -1..+15, Camera's four together at -1 or +4..+15 | 1 too many, or 4 too few |
| 52fe10 (ControllerConfig) | -2, -1, +2, +4..+15 | 1 too many, or 2 too few |

  The rest are as they were, with room at 0. The tight ones: 5f8180 -2..+3, 4e6f60 0..+6, 55a780 0, +1, +4, +5, +6,
  +8.

## The combined payment exists

The two units that differ share Pad.h. A -1 in Pad.h fixes both, as does +4, +5, +6 or +8 (pad externs, probe only).
But each of those also moves Stats.cpp's 55a780, whose Pad.h is #28 of its includes: its window then needs a further
±1 or ±2 of its own. Stats.h's `usingRespectCheat` (-1) is read by Camera.cpp too and breaks 51b850. menusystem.h is
read by no other fragile unit. All three of these are negative payments, declarations of functions PC doesn't have:

- Pad.h `bool UseBomb();` (Android's Pad.cpp:1465). PC's Pad.cpp run goes GetHydraulicsJump, GetCarGunFired.
- menusystem.h `FindCarColourFromGrid` and `IsCarColourInGrid` (Android's MenuSystem.cpp:877, 888). PC's run goes
  GetCarColourFromGrid (5822b0), then Initialise (5822d0), with no room between. No unit references them.

With these three gone, all 79 moves, and the `.bss` fixes, on d7b56e3c7: `build.py` `matches`, both hashes right,
try-func `0 failed`, `--nonmatching --link-only` `built`, check-relocation 0 bytes, `link7.py --nonmatching --check`
exits 0, `gen-ide.py --check` 0.

## Proposal

- **All at once**, as measured: the 79 moves, the three removals as the payment, the two `.bss` fixes, and then
  `reorder.py` over the units whose order changed (AEStreamingChannel.cpp, script.cpp and script10.cpp each went 0 to
  1). Two FAKEMATCH #4061 sites go with it (Game.cpp's Shutdown, Main.cpp's GetNumberOfHeliSearchLights), and so do the
  stale header comments that say PC has these out of line. In batches, each batch would need its own payment, because
  the windows move with the total. Only this combination has been checked.
- **Skip:** SetInputOccured and InputHowLongAgo (PC's are out of line), the 9 implicit destructors, Android's
  GetHeightAboveRoad body, and the 37 other-overload rows.
- The zero initialisers are a form (#3296's class K), not a declaration. They're on main already elsewhere, but say so
  in the PR.

## Left

- The PR itself, if the maintainer wants it (the branch was kept local).
- Re-measure on the main of the day: #4091 and anything after it can move the windows.
- Scratch: scratchpad/inl/ (`census.py`, `mover.py`, `objscan.py`, `andonly.py`, `keys.sh`, `notes.md`, the sweeps and
  window maps), backed up to ~/.cache/gtasa-maintainer/inl/ with the whole diff as `inl-all.patch`.
