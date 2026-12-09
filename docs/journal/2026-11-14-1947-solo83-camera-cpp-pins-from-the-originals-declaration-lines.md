# 2026-11-14: Camera.cpp's three pins centred with the original's declaration lines (solo83)

For #2103 and #26: after #2502 there were no pads left in Camera.cpp, but `gHCM` (for `Process_DW_HeliChaseCam`,
51a740) was at 15 of 7-19 and `gHandShaker` (`Process_DW_CamManCam`, 51b120) at 58 of 21-63.

**Read:** libGTASA's DWARF for the Camera.cpp unit (`decl_line` of each file-scope declaration). The original declares
`gbFirstPersonRunThisFrame` and `gHandShaker` at lines 153 and 155, ahead of every function, then the rest of its
top-of-file globals (157-384), `CIdleCam` (387), and, near the end, `class CHeliCamSettings` (17533) just ahead of
`gHCM` (17637).

**Done** (Camera.cpp only; no pad, no function body changed):
- `extern`s of gbFirstPersonRunThisFrame and gHandShaker right after the includes, as the original has them.
- CHeliCamSettings's class body moved from by its methods to just ahead of gHCM's `extern`, in place of the forward
  declaration.
- The original's top-of-file declarations without an initialiser (`gTargetCoordsForLookingBehind`,
  `bDidWeProcessAnyCinemaCam`, `DrunkRotation`, `AvoidTheWallsFraction`/`Speed`, and `extern`s of
  `gCinematicModeSwitchDir` and `gDWLastModeForCineyCam`) moved into Camera.cpp's top block.
- Nine guard aliases in config/aliases/Game/Core/Camera.csv for the function statics' renumbered guards.

Numbers (il-dump): gHandShaker 58 to 38, gHCM 15 to 13, BUSTED 54 to 52, TheText 53 unchanged. All-move window (pads
ahead of the includes, Camera.cpp compiled alone, every matching function in it compared): main 8 fewer to 4 more,
now 6 fewer to 6 more (both swept). BUSTED alone, which needs 8-62 or 0 with TheText at 53 (swept now): main 46 fewer
to 8 more, now 44 fewer to 10 more. gHandShaker alone, from its number: main 37 fewer to 5 more, now 17 fewer to 25
more.

**Not done:** CCam's bump statics and the `PED_MAX_ZOOM` enums out of `#ifdef NONMATCHING` (+10 in Camera.h). They take
TheText to 63, where ProcessArrestCamOne only matches with the string at 0 or 63: nothing in Camera.cpp can move TheText.
The initialised top-of-file globals (`fRangePlayerRadius`, `ZOOM_*_DISTANCE`, `Zm*AlphaOffset`, the `HELI_CAM_*`
constants) would put gHCM past its window, so they stay by their functions.

**Next:** the bump statics wait for a header ahead of text.h to grow (or shrink) by a DWARF-backed amount that keeps
TheText off 63 and 1-7. Gates: `build.py` matches, `try-func.py --all` 0 failed, `--nonmatching --link-only` built.
