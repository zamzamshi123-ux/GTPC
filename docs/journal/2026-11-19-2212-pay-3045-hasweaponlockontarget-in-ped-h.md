# 2026-11-19: pay, CPed::HasWeaponLockOnTarget in Ped.h, paid by three header declarations Android doesn't have (#3045)

**Done:**
- `CPed::HasWeaponLockOnTarget` now has its body in the class in Ped.h, next to Android's `GetWeaponLockOnTarget`.
  Camera.cpp's inline copy at the end of the file and its FAKEMATCH tag are gone. That was #3045's last site:
  `DisableControlsShortCut` (#3448) and `GetVehicleMouseLook` (#3496) were already in Pad.h.
- What pays for it: three free-function declarations that Android's header doesn't have, taken out. Each one's own
  .cpp defines it, and that's where libGTASA's DWARF defines it too (`defsites.py`). Nothing else calls any of them,
  so their definitions declare them:
  - Ped.h: `SetAtomicVisibilityCB` (Ped.cpp:6104 in libGTASA);
  - font.h: `GxtCharOvrStr`, `GxtCharMakeUpperCase` and `MakeLowerCase` (font.cpp:514, 547, 588);
  - handy.h: `RwIm2DRenderTriangle_BUGFIX`. Android's handy.h declares the other three `_BUGFIX` functions but not
    this one.

**Learned** (on c9df14536, with count-windows.py and try-func, then the full build):
- The body is +2 in all eleven fragile units, since they all read Ped.h. Taking out `SetAtomicVisibilityCB` (3)
  makes that -1.
  - At -1, PedGroup's 5f8180 (-4..+1) and the police unit (-5..+3) are fine.
  - Camera.cpp isn't fine at -1. After #3496 its windows are main-relative -7..-5 and 0..+7, but not +1 (51b850).
    The handy.h removal is -6 in Camera and Init_overlay only, which puts Camera at -7.
  - The font.h removal is -9 in ControllerConfig, Stats and Init_overlay only. That puts ControllerConfig's 52fe10
    and Stats' 55a780 back in their windows: with -1 alone, 52fe10 fails.
- try-func compares against build/gta_sa_original.exe. After a build that doesn't match, it compares against that
  build's own bytes: 51a740 showed `matches` while the link had two loads swapped. Copying deps/compact's exe over
  build/gta_sa_original.exe first makes try-func's verdicts right again.
- Pool still unused, for the next payment: Ped.h's `RemoveAnimsFromAnimationBlock` (3) and
  `PlayRandomAnimationsFromAnimBlock` (5), Placeable.h's two `TransformVector` (3, 4), and handy.h's
  `RpClumpConvertGeometryToTL`/`TS`, `SetFilterModeOnClumpsTextures` and `SkinGet`/`SetBonePositions`. Each is
  absent from Android's header, and only its own .cpp uses it.

**Next:** #3051 and #3053.
