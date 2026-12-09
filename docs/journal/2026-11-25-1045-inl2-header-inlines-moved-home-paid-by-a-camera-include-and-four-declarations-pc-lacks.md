# 2026-11-25: #3750 (inl2) the 79 header inlines moved home, paid by Android's bacamera.h include in Camera.cpp and four declarations PC lacks

**Asked:** land inl's measured change (docs/journal/2026-11-24-1517-inl-*, approved by the maintainer 2026-11-25) as one
PR on the main of the day: the 79 functions our `.cpp` files define that Android has as header inlines, moved into
Android's class with our bodies, the stale "out of line on PC" comments dropped, a payment for the count-fragile
windows, the `.bss` fixes, and `reorder.py` over the units that go out of place.

**Baseline:** main at 4091de7a9 (#4117), `matches`. `link7.py --compare`: 198 of 11810 functions out of place in 83
objects, 0 of 16173 COMDATs from an object whose run isn't the original's, `.bss` 239 of 240 (Heli.cpp's
bHeliControlsCheat and NumberOfSearchLights swapped since #4095 put GetNumberOfHeliSearchLights in Heli.h). Raw sweep
186, `.bss` out of order 1.

## Re-applied

inl's patch (d7b56e3c7..inl-measure) applied with `--3way`. Four files conflicted, all because #4095 had already landed
part of it: TaskAttack.h's CTaskSimpleFight::Shutdown and Heli.h's GetNumberOfHeliSearchLights are in their classes on
main (the two #4061 sites), so Game.cpp, Main.cpp and Heli.h keep main's text and TaskAttack.h takes main's comment
with the patch's in-class Clone and GetTaskType. Skipped as in inl's proposal: CPad::SetInputOccured and
InputHowLongAgo, the 9 implicit destructors, Android's GetHeightAboveRoad body and the 37 other-overload rows.

Stale comments dropped or reworded: Pad.h (SetMapPadOneToPadTwo), PedIntelligence.h (GetDecisionMakerTypes),
TaskBasic.h (CTaskComplexWaitAtAttractor), TaskGoTo.h (CTaskSimpleSlideToCoord), PostEffects.h/.cpp
(SpeedFXManualSpeedForThisFrame), PC_GrassRenderer.h/.cpp (GenPointInTriangle), and the comments left above moved
definitions in TaskGoTo.cpp, TaskInterior.cpp, TaskCollisionResponse.cpp and Vehicle.cpp.

## The payment moved

With inl's payment (Pad.h's UseBomb, menusystem.h's FindCarColourFromGrid and IsCarColourInGrid out) on this main,
`count-windows.py --shifts -16:15` against main's build: Camera.cpp's 51a740 and 51b850 and ControllerConfig.cpp's
52fe10 differ at 0. Since #4095's +54 wrap and #4112/#4115's reorders, Camera's four only match together at +10..+22
(`--shifts -32:31`: 518500 -7..+3 and +8..+31, 51a740 -21..-14, +3..+5 and +10..+22, 51b120 0..+31, 51b850 +5..+31).
The moves cost Camera +173 at gHandShaker (+102 at TheText); ControllerConfig +1. 52fe10 matches at -2, -1, +4..+6 and
+10..+15.

- **Camera.cpp, +18: Android's `#include "../../RWMBR/SDK/src/bacamera.h"`** (Android's Camera.cpp:94, after
  WeaponInfo.h), ours `../../RenderWare/src/bacamera.h`, the decompiled RenderWare's, at the same place. It declares
  rwCameraGlobals, _rwCameraOpen, _rwCameraClose and cameraTKList, all of which PC has. gHandShaker goes from 117525 to
  117543 and every Camera function matches. Only Camera.cpp reads it among the fragile units. (Android's other include
  there, RenderQueue.h, is mobile-only.)
- **ControllerConfig.cpp, -1: Frontend.h's `void ProcessControllerInput();` out.** It was #3499's payment: libGTASA's
  DWARF declares it (Frontend.h:452) and Android's Frontend.h:294, but no libGTASA unit or Android file defines it, no
  config row names it, no unit calls it. Frontend.h's fragile readers are Camera.cpp (+18 to +17, still in), Init_overlay
  and train (wide windows).
- **Kept from inl:** Pad.h's `bool UseBomb();` (Android's Pad.cpp:1465, a touch widget's release) and menusystem.h's
  FindCarColourFromGrid and IsCarColourInGrid (Android's MenuSystem.cpp:877, 888, for mobile-only
  COMMAND_SET_ACTIVE_MENU_ITEM_CAR_MODS). Re-checked: no config row, no caller in src/, and PC's runs leave no room
  (Pad.cpp's GetHydraulicsJump 53ff70 is followed by GetCarGunFired 53ff90, and MenuSystem.cpp's GetCarColourFromGrid
  5822b0 by Initialise 5822d0). Without the Pad.h one, Stats.cpp's 55a780 moves out of its window.

Net: +18 in Camera.cpp, -1 in Pad.h, -2 in menusystem.h, -1 in Frontend.h, no pads. The include is a positive payment
cited to Android, and the removals are negative ones (declarations of functions PC doesn't have).

## `.bss`

ord4's `bsscmp.py` against main's sweep: only Heli.cpp's name order changes, and it now matches the original's: main
had bHeliControlsCheat (c1c970) ahead of NumberOfSearchLights (c1c96c). `= false` on bHeliControlsCheat (inl's fix)
puts it back. PedIntelligence.cpp keeps main's order with inl's zero initialisers on ms_fThresholdDotProduct and
m_sDeadPedWalkingTimer, defined in Android's order. Both are #3296's class K, a zero initialiser the original's layout
requires, and their comments now say so. link7: `.bss` 240 of 240 (main 239).

## Order

- Raw sweep: 186 to 177 before reordering (Events.cpp 6 to 1, PedIntelligence.cpp 5 to 2, Init_overlay.cpp 2 to 0,
  TaskGoTo.cpp 3 to 2, script4.cpp 1 to 0; AEStreamingChannel.cpp, script.cpp and script10.cpp 0 to 1).
- `reorder.py`: script.cpp and script10.cpp back to 0. AEStreamingChannel.cpp stays at 1, with no better order: its
  destructor (4f2200) is held to the end, after Service, now that the Stop() it calls is in the class. In the original
  Stop()'s copy (4f21c0) sits just ahead of the destructor.
- `link7.py --compare`: **187 of 11735 functions out of place in 82 objects** (main 198 of 11810 in 83; the 75 moved
  functions are COMDAT copies now, not any object's own). **COMDATs from the wrong object's run: 0 of 16173.**

## Gates

`build.py` `matches`, original 23343eaae1b8ec10..., patched equals config/gta_sa_patched.sha256, `try-func.py --all`
`0 failed`, `--nonmatching --link-only` `built`, check-relocation 0 bytes with no pointer, `link7.py --nonmatching
--check` exits 0, `gen-ide.py --check` 0 (no file added or removed), `check-build-tools.py` 0 problems.

## Windows after

`count-windows.py --shifts -16:15` on the final tree: every fragile function matches at 0. Camera's four together
-7..+3 (518500 -16..+3, 51a740 -7..+5, 51b120 all, 51b850 -12..+15), with gHandShaker at 39 mod 64. The tight ones:
ControllerConfig's 52fe10 -1..0, Stats.cpp's 55a780 0 only (then +3, +4, +6..+8), PedGroup's 5f8180 -1..+4,
AEPoliceScanner's 4e6f60 -3..+3, StencilShadows' 710d50 up to +1. The rest have 7 or more either side.

## Left

- AEStreamingChannel.cpp's held destructor (1 out of place).
- Scratch: scratchpad/inl2/ (`andmiss.py`, `hdiff.py`, `nopc.py`, `undecl.py` for finding payments, `keys.sh`, the
  window maps and sweeps), backed up to ~/.cache/gtasa-maintainer/inl2/.
