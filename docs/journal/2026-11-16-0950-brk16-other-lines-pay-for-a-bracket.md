# 2026-11-16: brk16, other lines paying for tagged brackets

**Done:** swept the matched game functions with a libGTASA copy that keep a FAKEMATCH tag on a bracket, outside the
files #2815 has open. For each one, the function's other lines were checked against libGTASA's columns
(`tools/line-diff.py`, `lines.py --cols`). Lines where the columns back another form were changed, and then the
function was tried again without the bracket.

- `CCamera::ImproveNearClip` (516b20), #1855: the tag is gone. Row 17271 has the standing-ped clip angle's multiply
  and divide at one column (70, where Sin's argument starts). That makes it a macro, Android's own `DEGTORAD(ang)`.
  Its brackets give the count that the bracket round the first lone Magnitude call stood in for. Without either, the
  DotProducts in the loop multiply x and z the other way round (26 bytes). With the macro and no bracket, the function
  matches. The DWARF's `dist` (17181) backs the plain local. This was #1855's last site.
- `CPlane::PreRender` (6c94a0), #2371: five lines now follow libGTASA's factor orders, and all of them are still
  exact. The three skirt blends put `fRate` first, as Android's text does (rows 1376/1388/1398: the first multiply is
  5 columns after the right-hand side starts). fAveWheelZ's divisor puts `0.5f` first (1392). The flap offset is
  `PLANE_FLAPS_MOVE_FLAP_DIST * max.y * (1.0f - fExtendFlapsMult)` (1071). These are all products. Without the
  propeller bracket the function is still 8 bytes off, at the hydraulics test's load order. The column-backed factor
  order `fRotationDirn * 2.0f * m_fPropellerAngle` with a tagged bracket is 11-20 bytes off. The tag stays, and so do
  the ten unused ints.

**Read, nothing to change** (no `-`, `/` or compare line whose columns give another order): ProcessAIHeli (#2302),
ProcessPlayerJet (#2329), CAESoundManager::Service (#2340), GeneratePedCreationCoors (#1766), SetClump (#628),
ScanWorld (#2749) and CreateRoadBlockBetween2Points (#2751). Most of their column differences are spelling: name
lengths, `0` against `0.0f`, or casts. Not reached: ProcessColModels (line-diff can't compile it) and ProcessBuoyancy.
Process_Editor was held (fm3).

**Learned:** fm3's "other lines pay for the bracket" isn't limited to operand orders. Any column-backed form elsewhere
in the function that adds the same count works, and the cheapest one to find is a macro. List libGTASA rows where two
or more float operators share one column (`onecol.py` in the kit), then look at our text on those lines for arithmetic
written out where the original had a macro. A macro's own brackets count like #1706's.
