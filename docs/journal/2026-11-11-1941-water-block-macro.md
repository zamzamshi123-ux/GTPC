# Water block macro, and DotProduct's return

## Done

- #1679: `CWaterLevel::ScanThroughBlocks` (6e6d10) matches with a macro for the water block formula,
  `WATER_BLOCK_COORD(a)`, in place of its doubled parentheses. `TestLineAgainstWater` (6e61b0) and
  `GetWaterLevelNoWaves` (6e8580) take it too and still match.

## Learned

- DotProduct's return in parentheses (Vector.h) matches the five `(DotProduct(...))` FAKEMATCHes and RayPolyPOP with
  no parentheses at the calls, but flips ProcessBikeWheel (a y/z term swap), IsPointBehindOccluder,
  CAutomobile::ProcessControl and ProcessSuspension. Commented on #1092, #1713, #1719, #1763, #1776 and #1782.
- No single RenderWare inline limit fits baframe.c (#1752): at /d2inlS300 RwFrameCreate and RwFrameInit break.

## Left

- The other cleanup issues tried are commented on.
