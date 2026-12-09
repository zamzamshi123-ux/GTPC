# A dead flag block renumbers split members (first read) and a range's late temporaries, with no code

Family: order

**Symptom:** a vector's members are split into separate symbols, and a product or sum of them loads its operands in
the wrong order, while the text is right (often the same text matches in a sibling function). The commute log shows
the members' `$n` numbers on the wrong side of another operand's, or a `[tvN+0]` / `tvN` late temporary on the wrong
side of a local.

**Try:** `bool bDebug = false; if (bDebug) { ... }` (folded late, no bytes) in one of two ways:

- READ the members first: a split member is numbered at its first read (#2643), and a read inside the dead block
  counts. In 557530 CRope::Update, `if (bDebug) f = WeightSpeed.y + WeightSpeed.x + Diff.y + WeightSpeed.z + Diff.z;`
  right after `Diff.Normalise()` numbered Diff.z/y below DotPr and Diff.x above it, fixing `DotPr * Diff` (10 -> 6).
- COUNT: dead statements raise the numbers of members split in the later pass and of late temporaries made after them
  (symptom 2026-11-15-2109). Members numbered past ~683 (y/z) sum after x because the rank wraps. In 4165b0
  CCollision::TestSphereTriangle one dead `(vec1 - vec2).Magnitude()` after the switch plus five in the last edge's
  `else` matched the whole function (30 -> 0, FAKEMATCH #2721); in 7086b0 a dead `pFromList[Point].z` read at the top of
  the first edge's loop added strength-reduction temps ahead of the list pairs (19 -> 2).

Rank arithmetic, read off the logs: a symbol ranks 32n, a direct late temp 64N, a `[tvN+0]` (N mod 4)*4000h+8, all
mod 10000h; a product ranks (first + 2*second + 30h) mod 10000h, the first being the higher-ranked operand, so the
second operand dominates a sum's term order. Measure with a logging compile per variant (build/w12/var.py in the
wl12a worktree) and sweep the dead statement count: results jump where a pool of 32 opens.

**The two ways need different spellings (cfa, 2026-11-25).** READ works with any code-less test, `if (0)` included:
C2 numbers split members at their first reference in the IL, before anything folds, and only direct reads count, not
reads inside an inlined operator
([11-25-1407](2026-11-25-1407-a-split-member-is-numbered-at-its-first-direct-read-in-the-callers-il-and-reads-through-inline-operators-dont-count.md)).
CRope::Update's block still matches as `if (0)`. COUNT needs the block to reach value numbering, which only a variable
with a known value (`bool bDebug = false; if (bDebug)`) does: as `if (0)` or a `const bool`, #2740's block gives the
no-block bytes
([11-25-1407](2026-11-25-1407-a-code-less-tests-spelling-class-decides-which-c2-passes-it-reaches-a-literal-a-known-variable-or-a-threaded-repeat.md)).
