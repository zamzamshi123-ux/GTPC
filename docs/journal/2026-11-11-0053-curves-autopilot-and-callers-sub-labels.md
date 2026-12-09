# 2026-11-11: CCurves, CAutoPilot and other sub_ labels that compiled code already calls

**Done.** Went through the alias rows that map a name to a `sub_` label still in asm, and wrote those functions from
Android's source (or from this binary, for the PC-only ones):

- conversations.cpp (#33): this binary has Android's curves.cpp right after `CConversations::Update`. `TestCurves`,
  `DistForLineToCrossOtherLine`, `CalcSpeedVariationInBend`, `CalcSpeedScaleFactor` and `CalcCorrectedDist` match;
  `CalcCurvePoint` (43c900) is a draft.
- Route.cpp (#20): `CAutoPilot::RemoveOnePathNode` matches; `ModifySpeed` (41b980) is a draft, 13 bytes off.
- ColStore.cpp (#5): `CColTrianglePlane::Set` (411660) is a draft, 37 bytes off.
- EventHandler.cpp (#36's addresses): `ComputePlayerCollisionWithPedResponse` (4b8ce0) and
  `ComputeObjectCollisionResponse` (4b92b0) match. They come right after the inline copies EventHandler.cpp emits, so
  they're in that file, not Events.cpp.
- Pad.cpp (#38): the PC-only `sub_540dc0` and `sub_540e20`, the stick the player walks with while aiming in first person,
  match.

**Learned.**

- `CalcSpeedScaleFactor` and `CalcCurvePoint` store their zeros to `StraightDist1` and `StraightDist2` only in the arm
  that has no straight parts: Android's initialisation at the declaration put the stores ahead of the branch (the same
  family as [a constant at a join](../decompiling.md#registers-locals-and-the-stack-frame-locals)).
  In `CalcCurvePoint` the stores come at the end of that arm, and only there did the frame come out the original's size.
- `CalcCorrectedDist` works out `*pInterPol` before `CorrectedDist`, with `Total / TWOPI` as one factor.
- A condition that tests one value again after a failed `&&` is an `if`/`else` assigning the comparisons
  ([symptom](../symptoms/2026-11-11-0053-a-value-tested-again-after-a-failed-and-is-an-if-else.md)).
- In `ModifySpeed` parentheses round `DirXb * 0.01f` keep cl from multiplying by the `Int8` first, as with other
  [parenthesised products](../decompiling.md#floats-floats). What's left is the
  scheduling of one integer load.
- In `CColTrianglePlane::Set` the original reads the normal back from its compressed form before working out the plane's
  offset and principal axis.

**Decided.** The drafts' includes (curves.h and Maths.h in Route.cpp, ColTriangle.h and Maths.h in ColStore.cpp) are under
`#ifdef NONMATCHING`. autopilot.h gained `class CEntity;`, as Route.cpp now includes it first.

**Next.** The inline copies these alias rows also name (`CColPoint::operator=`, `CPhysical::ApplyMoveForce`,
`CMatrix::Scale` and others) aren't emitted by any compiled file yet, and `CPathNode::GetCoors`,
`CEntity::IsInCurrentArea`, `CWorld::AdvanceCurrentScanCode` and `CEntity::TreatAsPlayerForCollisions` differ from
their files' copies by a few bytes.
