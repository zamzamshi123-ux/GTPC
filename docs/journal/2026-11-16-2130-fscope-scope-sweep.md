# 2026-11-16: the function-scope sweep (fscope)

**Done**
- Swept the game drafts for #2896's rule (cl 13 gives a function-scope local's loads every later store through a pointer
  as a successor, a block-scope one's none): each block-scope local of 4c4570, 4c8e60, 42de80, 457410, 4dfe30, 575130,
  5d9900, 5dad00, 5f1fa0, 60dc50, 6513a0, 6e1a60 and 745920 declared at the function's top one at a time (multiple
  declarators split), and each function-scope local declared once in the innermost block holding its uses. None moved
  a scheduler hunk. 527fa0 (held), 629920 (held) and 4629e0 (held) weren't tried.
- Compared every local's scope with libGTASA's DWARF lexical blocks in the functions with FAKEMATCH tags (164) and in
  the matched functions with CVector-like locals (1331). Tags it settles: none come off (the DWARF's scope is already
  ours wherever a tag stands in for an order). Two untagged scopes that contradict the DWARF are now tagged:
  `CPedStuckChecker::TestPedStuck`'s function-scope pEntity (#1067, 6 masked off in the DWARF's else block) and
  `CVehicle::DoSunGlare`'s CenterCoors (#2933, 242 bytes off with Coors).
- Kit: build/fscope/ in the worktree (scope.py compares scopes, vary.py moves declarations and scores each variant,
  scanall.py runs scope.py in parallel); the sites are in nearmiss/fscope.txt.

**Learned**
- 5f1fa0's MainVecPerp (`fld; fchs; fstp` ahead of the ABS tests in the original) doesn't move with MainVec,
  MainVecPerp, HigherPoint, LowerPoint or the Offset floats at function scope, alone or together: the ABS selects
  aren't crossed by a scope change.
- 60dc50's spray-can `CVector vecDiff = a - b;` written as `CVector vecDiff; vecDiff = a - b;` (anywhere: its block,
  the loop's or the function's) fixes the tag's square-sum order (93 -> 89 bytes, masked 23 -> 19). It's the
  declaration's form, not its scope (`CVector vecDiff(a - b);` stays at 93). Not applied: the draft was named by
  another agent at 19:13Z.
- `CPopulation::ChooseCivilianCoupleOccupations` (613180) matches as well with Android's else written as an early
  return, which is the form the DWARF's function-level pMaleModelInfo/pFemaleModelInfo (2571/2572) imply. Not changed.

**Next**
- The scan found 213 scope differences from the DWARF in 80 matched functions (56 of CVector-like locals). Tried at the
  DWARF's scope, 24 aggregate ones give the same bytes (so the DWARF's scope could be taken, untagged), and five break
  (43fdb0 posn, 493e30 vecSearchLightSource, 563500 Diff, 585b20 playerPosn, 6eb810 CenterPos): untagged deviations
  to try at the DWARF's exact line and then tag. The list is in the sweep's notes (nearmiss/fscope.txt).
