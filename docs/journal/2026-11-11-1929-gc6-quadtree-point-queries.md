# gc6: the quad tree's point queries (#166)

**Done:** `CQuadTreeNode::GetAllMatching(const CVector2D &, ...)` (552930) and `ForAllMatching(const CVector2D &, ...)`
(5529f0) match. Both were drafts because cl inlined `FindSector(const CVector2D &)` (weighted 66 against inlT 74) where
the original calls it. With the walk over the node's list written as a `while` in place of Android's `for`, the call
stays a call and nothing else changes, as docs/symptoms/2026-11-11-0425 found for `diPadInit`.

**Decided:** no FAKEMATCH tag, as a `while` over the list reads no worse than the `for` (the brief's rule for new code);
the comments and the PR say it differs from Android and why.

**Next:** other drafts whose only difference is a small inline after a loop are worth the same try first.
