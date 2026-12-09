# 2026-11-16: tags15, dead flags, column slack and const range starts over the remaining tag sites

**Done:** went through the tag sites fm2 (#2793) and fm3 (#2800) hadn't covered, outside Automobile.cpp, Camera.cpp and
carctrl.cpp, with three checks: is an invented flag or local really a DWARF const-0 local or another local reassigned;
does a bracket's line have a fixed start, so that a `(` shows as a one-column shift; and where does a const range start.
One tag came off, one tag was widened to cover a local it had left out, and one untagged declaration took the DWARF's
form. Each change is byte-exact in try-func, the full build and `try-func --all`:

- `FindSplinePathPositionFloat` (cutscenecamera.cpp, #1766): the bracket round the last factor is the original's.
  libGTASA's 322 has its three multiplies at 21, 35 and 49. They are 14 apart, so the text is
  `TimerFraction*TimerFraction*TimerFraction*` and the line's start is fixed. The point's load is at 51, and r15c puts
  it at 50 without the bracket and at 51 with it.
- `CWeapon::DoDoomAiming` (73cdc0, #2011): the DWARF has no fRange, and the inlined operator- and Magnitude sit on
  FindObjectsInRange's line (2964), so the original passes the length straight. The local is now part of the tag (it
  was explained above the function but untagged). Passed straight, bare or bracketed, it differs. In the same
  function, BestDist is declared with Dist (2955) and its 10000 range starts right after FindObjectsInRange, on the
  row-less line 2966. So it's `float BestDist, Dist;` and `BestDist = 10000.0f;` after the call, which matches.

**Tried, tags kept** (every site and its reason: nearmiss/tags15.txt in the fleet's scratch):

- No spare DWARF local for the dead flags: #2721 (TestSphereTriangle is a mobile rewrite), #2739 (the const-0 locals
  are scoped to the crane block), #2733, #2707 (bForceFront is const 0 but set in our arms), #2787, #2116, #2712.
- #2387's fNew, fSteerMult and ComboColour (PC-only); #2397's ParseToken floats (mobile's case is a later revision).
- No rows on the line: World.cpp's four DiCo lines (merged into the `if`'s row). Mobile rewrites: hud.cpp's sites.
- The columns rule the bracket out: #628 SetClump (279's `+` is 3 after w2, no `)`), #1766 ProcessBoatControl
  (5096's `*` at 44 with the 3-tab start), #2302 (7603's gap is untagged 7594's), #2329 (6101 has no `)`).
- No fixed start: #2371 PreRender (the first arguments' text is unknown), #2749 ScanWorld.
- Const-0 starts: #2197's offsets start at the sprite block's start, Android's initialiser there, so the function-top
  declaration and the per-arm zeroing stay tagged.

**Learned:** an inlined call's DWARF call line on another statement's line shows that the original passed the
expression straight, with no local. That's how DoDoomAiming's untagged fRange showed up as invented.
