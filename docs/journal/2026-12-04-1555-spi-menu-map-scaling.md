# 2026-12-04: the map screen's cursor and the menus' line wraps scale to the resolution (GTA_FIXES, from SilentPatch, spI, #5007)

**Done.** SilentPatch's "the boundaries of the cursor on the Map screen, and the cursor itself now scale to resolution
correctly" (contributed there by Wesser) and the menu part of its "fixed most line wraps not scaling to resolution"
(SilentPatch for GTA SA, MIT, by Silent, used with his permission), rewritten as plain source under `GTA_FIXES` in
`CRadar::DrawBlips` (Radar.cpp), `CMenuManager::PrintMap` and `CMenuManager::DrawStandardMenus` (Frontend.cpp).

**Causes, in our source.**

- The map screen's cursor: in the map's options mode `DrawBlips` turns the picked point into `screenPt` with
  `TransformRadarPointToScreenSpace`, which on the map screen gives a point on the 640 x 448 screen, then clamps it with
  `LimitToMap` and scales it with `SCALE_HUD_X`/`SCALE_HUD_Y` to draw the yellow cross. `LimitToMap`'s bounds are on the
  real screen (`(MAP_OFFSET_X - limit) * HUD_MULT_X`), as its other callers (`ShowRadarTrace`, the blips) scale their
  point first. So at any resolution but 640 x 448 the bounds and the point don't agree, and the clamp moved the cross
  off the place picked (at 1920 wide, to the right of the screen). The cross's lines were 2 pixels wide at every
  resolution.
- The menus' wraps: `DrawStandardMenus` sets `SetWrapx(screenWidth - 10)` and `SetRightJustifyWrap(10)` (40 at the right
  under a subtitle), and `PrintMap` the same for its legend (`- 40`, `84`) and on the way out, all in pixels, where
  everything else in the menus is laid out on the 640-wide screen and stretched (`StretchX`). `PrintMap` wraps the area
  name at `DEFAULT_HUD_WIDTH`, x 640 in pixels.

**The changes.** Under `#if defined(GTA_FIXES)`: `DrawBlips` scales the point before `LimitToMap` and draws the cross
from it, its half width `SCALE_HUD_X(1.0f)`/`SCALE_HUD_Y(1.0f)` (SilentPatch scales the point for the call and back
after it, which comes to the same). The menus' margins go through `StretchX` (`screenWidth - StretchX(10.0f)`,
`StretchX(10.0f)` and so on), as SilentPatch scales them by the menu's scale, and the area name wraps at the screen's
width. At 640 wide nothing changes but the cross's height on a 480-high screen.

**Next.** The HUD and sprites group of #5007's resolution scaling.
