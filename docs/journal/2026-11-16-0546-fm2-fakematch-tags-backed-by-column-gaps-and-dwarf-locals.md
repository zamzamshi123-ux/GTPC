# 2026-11-16: fm2, FAKEMATCH tags taken off where libGTASA's column gaps, line numbers or DWARF locals back the form

**Done:** carried fm1's cleanup (#2777) on. Re-ran `tools/line-diff.py --drafts --fakematch` on main's 295 tagged sites,
then went through the invented locals, dead flag blocks and bracket sites fm1 hadn't reached with three levers: column
gaps (a candidate line compiled with r15c until its gaps are the original's), line numbers between braces, and the
DWARF's locals and location lists. About 40 sites in 30 functions tried; 7 tags off, each byte-exact in try-func, the
full build and `try-func --all`:

- `CSkidmarks::Render` (720640, #2732): `vert2` is the DWARF's one `vert` reassigned (the second vertex's rows are laid
  out as the first's, with a row-less line for the assignment). The dead block stays.
- `CCollisionEventScanner::ScanForCollisionEvents` (604500, #2755): the door arm's `vol = 40.0f;` first is the
  original's order (the time's store is the second line between the braces, 3667); the invented `bDebug` is Android's
  and the DWARF's `uint16 nForceStep = 0;` (const 0). The arm's reader keeps its tag.
- `CRoadBlocks::CreateRoadBlockBetween2Points` (4619c0, #2751): the barrier's RandomRot is `0.003f * ((((...)) & 255) -
  128.0f))`, constant first and the bracket placement the column slack holds; the four car arms' brackets and the dead
  block stay.
- `CLoadingScreen::GetClockTime` (590280, #1766): the bracket is the original's (one character before the call), and
  `time = time - m_PauseTime`.
- `CPhysical::ApplySpringCollisionAlt` (543d60, #1766): `(1.0f - fCompressionRatio)` is the original's, as in
  ApplySpringCollision (543c90), which gets the bracket too (bytes unchanged).
- `CTaskSimpleGangDriveBy::AimGun` (628350, #2397): `fFrontAngle` is the DWARF's `fSideAngle` reassigned, each step on
  its own line as the rows have them.

Forms changed with their tags kept: `CShadows::CastShadowEntityXY` (7086b0, #2735) has the plane z products in the
original's operand order, and Points[0]'s two brackets, untagged before, are tagged #2735 (2535 bytes off without them;
the columns are Android's); `CBrightLights::Render` (7241c0, #2206) has Size first in both products, as the columns
show, with the tagged bracket moved from X's whole right-hand side to its Sin call.

Tags: 7 removed (#2732 1, #2755 2, #2751 1, #1766 2, #2397 1), 1 added (#2735). No issue empties.

**Tried, tags kept** (the details are on the issues): #2735's other brackets (the original brackets all 72 products of
the 36 lerps; with them, 74 bytes off), #2751's car arms (no rows: merged into RotateZ), #2707 (nothing between 1853
and 1855), #1067 (pEntity's list is the NULL initialiser only), #2396 door (the rows' tests reuse the register; no
local), #2387 pNew (pDstData's list starts at New()'s result, Android's form), #2397 Coronas (the rows are Android's
text), #2038 (the DWARF's x and y only), #2679 (a depth-2 `return -1;` at 2522 with ten row-less lines after it, the
condition unknown), #2758 (ClosestCandidate has no location), #1766's DiCo lines (the divide is merged into the `if`'s
row), 6dbce0's TurnResistance line, 44e790's TestDistSqr and 61d0b0's mass (the columns have no room for the bracket),
#2748 (no DWARF: PC-only), #2721 (mobile rewrite).

**Learned:** two symptom files: a line's column gaps give its operand order and the brackets its slack holds; a DWARF
local reassigned, or const 0, stands where a tag invented one.

**Next:** the same column-slack check on the tagged sites whose files don't compile in Android's unit under
line-diff (Camera.cpp, World.cpp, hud.cpp, carctrl.cpp, Automobile.cpp), read off `lines.py --cols` by hand.
