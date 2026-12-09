# Camera.cpp's three pins centred with the original's own top-of-file declarations

Folded into docs/decompiling.md#count-fragile-functions on 2026-11-15.

Family: locals

**Symptom:** on main at 2acb37659, Camera.cpp's pinned symbols sat near their windows' edges: `gHandShaker` at 58 (needs
21-63, for `Process_DW_CamManCam`, 51b120), `gHCM` at 15 (needs 7-19, for `Process_DW_HeliChaseCam`, 51a740), the
`BUSTED` string at 54 with `TheText` at 53 (`ProcessArrestCamOne`, 518500). With N declarations ahead of every include
(which moves all four) the file matched from 8 fewer to 4 more.

**Seen** (libGTASA's DWARF for the Camera.cpp unit, `llvm-dwarfdump --debug-info=0x009154f2 -c`, and `tools/il-dump.py`):
- The original declares `gbFirstPersonRunThisFrame` and `gHandShaker` at Camera.cpp:153 and 155, ahead of every
  function; ours had gHandShaker after 45 CCamera functions. Both `extern`s right after the includes: gHandShaker 58 to
  38 (149 symbols fewer), nothing else moves.
- The original defines `class CHeliCamSettings` (Camera.cpp:17533) just ahead of `gHCM` (17637); ours had a forward
  declaration ahead of the `extern` and the class 6,000 lines further down. The class ahead of the `extern`: +51, gHCM
  15 to 2, BUSTED 54 to 41.
- The original's top-of-file declarations without an initialiser that ours had further down (`gTargetCoordsForLookingBehind`
  (+4, a CVector), `bDidWeProcessAnyCinemaCam`, `DrunkRotation`, `gCinematicModeSwitchDir`, `gDWLastModeForCineyCam`,
  `AvoidTheWallsFraction` and `...Speed`, and the gbFirstPersonRunThisFrame `extern`) in the top block: +11, gHCM 13,
  BUSTED 52. The initialised ones (`fRangePlayerRadius`/`fCloseNearClipLimit` +2, `ZOOM_*_DISTANCE` +3,
  `Zm*AlphaOffset` +3, the 14 `HELI_CAM_*` +14) would take gHCM past 19, so they stay by their functions.
- Windows after, measured by compiling Camera.cpp alone for each count and comparing every matching function in it:
  everything moved together matches from 6 fewer to 6 more (also 11-13 fewer, gHCM's 0-2); the string alone (pads
  after gHCM's `extern`) from 44 fewer to 10 more, and 12 more (it breaks at 63 and 1-7 with TheText at 53); gHandShaker
  alone has 17 fewer to 25 more, from its number (not swept).
- Camera.h's DWARF members still left out (CCam's three bump statics, now beside `CAM_BUMPED_SWING_PERIOD` as the
  DWARF's Camera.h:259-262 puts them, and the `PED_MAX_ZOOM_IN`/`OUT` enums) are +10 to all four, and take TheText to
  63: ProcessArrestCamOne then only matches with the string at 0 or 63, whatever Camera.cpp declares. TheText moves only
  with what's declared ahead of text.h, so they need another of the headers ahead of it to change too.
- Moving `gTargetCoordsForLookingBehind` and the class renumbers the function-static guards (`$S15` to `$S17`, ...):
  the build's undefined references are the new names, which go in config/aliases/Game/Core/Camera.csv beside the old.

**Try:** when a pinned `extern` is near an edge, look for the original's declaration line in the DWARF before moving
anything else: placing it where the original has it, and the original's own neighbours with it, is often all the room
there is. An `il-dump.py` per group says each one's count, so the set can be chosen without sweeping.
