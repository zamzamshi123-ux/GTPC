# 2026-11-11: Physical.cpp and World.cpp drafts, parentheses

## Done

- Matched with redundant parentheses (#1706's technique): `CPhysical::ApplySpringCollisionAlt` (543d60,
  `(1.0f - fCompressionRatio)`), `CPhysical::ApplySpringDampening` (543e90, round a lone `DotProduct`: FAKEMATCH #1713),
  `CWorld::RemoveFallenPeds` (565cb0) and `RemoveFallenCars` (565e80) (parentheses round each coordinate in
  `CPathNode::GetCoors()`), `CWorld::ProcessLineOfSightSectorList` (566ee0, round fDotProdHit's `DotProduct`: FAKEMATCH
  #1719) and `CWorld::ProcessVerticalLineSectorList_FillGlobeColPoints` (5636a0, round the z difference in its three
  tests).
- `CPhysical::ApplySpringDampeningOld` (544100) now gives the original's 0x180 bytes in full, but functions.csv splits it
  in two (544100 and sub_544144), so it stays a draft until the rows are merged.
- `ApplyFriction(CPhysical *)` (545980) went from 140 to 70 bytes with parentheses round its dot products and magnitudes.
- `PlayAnimScriptCommand` (470150, filed under Physical.cpp, matched in script11.cpp) is `dual`.

## Learned

- A greedy search over single-line right-hand sides finds most of these in a few minutes; a test's sum
  (`(a - b) > 0.0f`) or a call's argument has to be tried by hand, and a header inline's (`GetCoors`) too.
- `ApplyCollision(CPhysical *)` (548680) is only 24 instructions off once stack offsets are ignored: three dot products'
  x terms (the #1153 locals-count tie: two valued dead locals make it 18) and MassMultB with two bools sitting 12 bytes
  lower in the frame than the original's. Neither parentheses nor dot operand orders move the frame.
- `ApplySoftCollision(CPhysical *)` (54a2c0): the third branch's two `ReportCollision` calls and `return true` are the
  same instructions as the last branch's up to the epilogue, where ours schedules `mov al, 1` before the pops as for any
  non-final return; the original jumps to the last branch's copy. Sharing the tail in the source is 0x59 bytes short.
- `TestSphereAgainstSectorList` (566140): all 24 declaration orders of its four objects, and their names, give the same
  frame.

## Next

- 548680/54a2c0: the frame layout. 566140: the frame order of OurMat and OurColData. 5693f0: which locals cl puts in
  the dead argument slots. 563950: the dead stores the original keeps. 56a490/56ba00: the diagonal walk's registers.
