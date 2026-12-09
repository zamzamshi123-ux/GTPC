# solo18: FAKEMATCH tags from 2026-11-13/14 against the original's debug info

**Done:** read ten open game FAKEMATCH tags against libGTASA.so's DWARF and line table (Android project's `tools/locals.py`,
`tools/lines.py --cols`, location lists, r15c clang for candidate lines). None could be closed. Each got a comment:

- #2371 `CPlane::PreRender`: line 1150's columns say the propeller product was `fRotationDirn*2.0f*m_fPropellerAngle`,
  not Android's (docs/symptoms/2026-11-14-0412-*). In cl that form, with or without a bracket, keeps the 8 bytes at the
  hydraulics test, and so do five spellings of fNozzleAngle (whose line is also not Android's shape). The DWARF has no
  local we lack. Tag stays.
- #2345 `CBike::ProcessControl`: the DWARF has `float fMoveSpeedMag` (no location) and a wheelie-arm `fSpeedMag`.
  fMoveSpeedMag bare (Android's form) counts nothing; given a value it counts one of the eight (7 ints match). fSpeedMag
  gives the function a new stack slot (the PC code computes the magnitude twice). Tag stays.
- #2155 (same function): the original's product is on one line, in the order `fSpeedSteerFrac * 4 * fAdhesiveScalar *
  GetAdhesiveLimit(...)`. That order matches in cl too, but the columns can't settle which variable it goes into: the
  name length they imply depends on the indentation, and the enclosing if's columns contradict both names.
- #2344 `ProcessColModels`, #2323 `CTrain::ProcessControl`, #2104 `PickNextNodeToFollowPath`, #2101
  `DoTrainGenerationAndRemoval`: the original's text there is Android's (written-out products; both WagonLength calls on
  one line, with no reference local); the DWARF has no extra symbol. Brackets don't show in the line table.
- #2197 `CHud::DrawCrossHairs`: mobile's function differs from PC's (extra locals); line 1033 shows the scale went through
  a macro, and ch_pos_x's subtracted operand leaves no row.
- #2194 `CPad::GetWeapon`: mobile's is the touch version (bShoulderPossible is a parameter), so it says nothing.
- #2129 `GenerateCarCreationCoors2`: CurrentNode/NewNode have no location lists, so the copy's place can't be read.

**Skipped:** #2351, #2340, #2335, #2329 and #2302 (script handlers and audio, zyqvolt's area), RenderWare tags (no DWARF),
pads, #2181 (zsrv's two readings cover it), #2387 and #2390 (solo17's and solo19's).

**Learned:** with a constant factor folded, the one multiply row left sits at the operator before the last operand, so a
three-factor product's order can be read off (symptoms file). Function statics show in the DWARF as locals with no
location; check the PC asm (a .data address) before counting them.

**Next:** #2345 and #2371 need PC-only symbols the mobile DWARF can't show; #2155's variable might be settled by working
out the indentation of the whole block from more of its rows.
