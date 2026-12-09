# A split member is numbered at its first direct read in the caller's IL, and reads through inline operators don't count

Family: locals

**Symptom:** a sum or product of a vector's members loads them in the wrong order, the commute log shows the split
members' `$n` numbers on the wrong side of another operand's, and the members are already used earlier in the
function, through `-=`, `*` or another CVector operator. So it looks as if the earlier use should have numbered them.
A dead block that reads them is what matched (#2739, CRope::Update 557530; #2748, CReplay::ProcessLookAroundCam
45d760).

**Try:** count only direct member reads in the function's own text. cl 13 numbers a split member at its first
reference in the caller's IL ([11-15-2350](2026-11-15-2350-a-dead-flag-block-renumbers-split-members-and-late-temps.md)),
and a read inside an inlined operator's body doesn't count (cfa, 2026-11-25). In CRope::Update `WeightSpeed -=
RopeBaseSpeed;` and `Diff.Normalise()` come first (Ropes.cpp:668-670), yet without the dead block the members are
numbered by the DotPr sum itself, after DotPr
([11-24-1445](2026-11-24-1445-a-call-result-local-is-commuted-as-a-symbol-then-forwarded-and-sorted-first-again-and-a-float-local-set-from-a-sum-of-split-members-is-numbered-before-them.md)).
The tag's block (Ropes.cpp:671-675) reads WeightSpeed.y, WeightSpeed.x, Diff.y, WeightSpeed.z and Diff.z directly, so
they get 338 to 345, ahead of DotPr 346 and Diff.x 347.

Numbering happens before anything folds, so any spelling of the test does it, `if (0)` included: the read has to be
in the IL, not in the code
([11-25-1407](2026-11-25-1407-a-code-less-tests-spelling-class-decides-which-c2-passes-it-reaches-a-literal-a-known-variable-or-a-threaded-repeat.md)).
That's why these sites are blocked: a readable replacement needs a live direct read of the members, in the order
wanted, at a point where the binary has no instruction for it. In CRope::Update the order needs WeightSpeed.y and .x
back to back, which no single dot product gives (each product reads its pair together; pad2 ran all 48 orders), and
there's no instruction between Normalise and the DotPr sum. In ProcessLookAroundCam there's none between Offset's
copy and the add. Before trying a form for a numbering tag, check in the commute log which members the new statement
numbers directly, and whether the binary has an instruction where it would sit.
