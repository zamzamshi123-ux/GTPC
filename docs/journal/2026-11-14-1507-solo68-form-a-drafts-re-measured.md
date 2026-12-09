# 2026-11-14: the drafts that waited on CVector's form A, re-measured (solo68)

**Done**
- Re-measured on main after #2473 (rank-drafts.py for cl 13, dual.py --nonmatching --diff for VC10, normalised by
  hand: jump and call targets and relocated operands masked):

  | draft | cl 13 (masked instructions) | VC10 against Steam |
  |---|---|---|
  | 4619c0 CreateRoadBlockBetween2Points | 36 | 57 bytes, 30 normalised |
  | 4629e0 GenerateRoadBlocks | 74 (the one moved chain) | 1213 bytes, about 190 normalised (the same move) |
  | 451b70 FindNextNodeWandering | equivalent | 2 bytes (+c7: the Magnitude temporary's x and y loads) |
  | 557530 CRope::Update | 10 | about 54 normalised |
  | 5f5a30 GetIsLineOfSightClear | 16 | Steam's is another source |
  | 604500 ScanForCollisionEvents | 275 | about 370 normalised |
  | 6997e0 CCover::Update | matching already (x8g's CMaths::Floor) | - |

  The other drafts whose comments name Magnitude (5ea220, 588050, 60dc50, 723750, 738b20, 563950, 554fe0) have
  remaining differences that aren't CVector's: CVector2D's squares (588050), DotProduct ranks (5ea220), registers and
  slots (60dc50). Android's MagnitudeSqr in LiesInsideBoundingBox (#454), Android's Magnitude in TakePhotograph
  (#1164) and DoDoomAiming without its brackets (#2011) are still 4 lines off each under form A.
- 451b70: the tail is now the original's shape, read off the DWARF (IsEmpty and IsRegionLoaded inlined at one line,
  2518, inside the block that holds pSourceNode) and the rows (2516:6, 2518:7, the `for` at 2524:3): `if (*pResultNode
  == OriginalNode) { if (OriginalNode.IsEmpty() || !IsRegionLoaded(OriginalNode)) return; ...`. line-diff.py has
  only a layout hunk left. Same code on cl 13 (equivalent) and VC10 (2 bytes). Android's text has the IsEmpty test
  in the outer `if`.
- 4619c0: a comment with the measurements below. No code change.

**Learned**
- 4619c0's VC10 side is Android's TowardPlayerUnit store order (x first; Steam stores it so and the line table has
  it) plus five fadd operand orders: the four `+= OurMat.GetTranslate()` and the barriers' `Point1 + ...`, where both
  compilers load the second operand first and the originals the first. In cl 13's commute log the first sort of the
  `+=` has the box first (`[$T+0]`, the reference not yet resolved), and the last has OurMat's split translation
  ($1192-$1194, numbered late as only GetTranslate() reaches it) ahead of the box ($897, $1164, $1166). With Android's
  store order cl 13 goes from 36 to 40, so the draft keeps y first.
- The original defines CVector's free operators at Vector.h 112-121 (unary -, +, -, *(f, v), *(v, f), /, ==), ahead
  of the compound operators (129-165). Moving ours there changes neither compiler's bytes for 4619c0.
- Android's `bGangRoadBlock || ModelIndex == 433` (the line table has the compare at the second operand's column)
  and its one-statement `PedsPositionForRoadBlock = DotProduct(...) >= 0.0f` are both further off: the asm tests
  ModelIndex first and branches.

**Decided:** nothing here matches or becomes dual; 451b70's text goes in as the original's, 4619c0 gets its note.

**Next:** 4619c0 and the similar `+= GetTranslate()` sums need OurMat's translation numbered earlier, or not split;
451b70's VC10 loads are the last thing between it and dual.
