# 2026-11-15: three small draft gaps, notes only (small)

**Done.** Measured three of the smallest game drafts left by `tools/rank-drafts.py --part Game`. None matches yet, and
each draft's comment now has the new findings.

- 588050 `CRadar::DrawBlips` (4 masked, 8 bytes). The two squares in the inlined `Magnitude()` are both `(mul m m)` of
  the same kind, so their Sethi-Ullman counts are equal. That means the source order can't decide them (#2355). The hash
  of radarPt's split-member numbers decides (x $450, y $604). libGTASA's rows (`Vector2D.h:29`, `*` at column 50, `+`
  at 54, `*` at 58) show the original wrote `x * x + y * y`, as we do. radarPt.y is numbered after the whole
  function's locals-class symbols. One no-code `{ CVector2D zz = CVector2D(1.0f, 2.0f); zz.x = zz.y; }` anywhere in
  the function (the top, around the blip loops, the end) wraps y to $705-$737, so the squares come out in the
  original's order. But the same probe also gives the first `TransformRealWorldPointToRadarSpace` copy's temp.x a fresh
  $580 instead of the reused $479. That puts it above gTransformCos $524 and turns that copy's two products round
  (10 bytes off). The original needs both conditions at once.
- 747eb0 `MainWndProc` (0 masked, 2 bytes, one jump-table entry). I tried the "leave by `break` to one shared
  `return 0`" shape: `default:` and every old `break` case return DefWindowProcA themselves, and the function ends in
  `return 0`. All four selections of which `return 0`s become `break` (all ten, all but WM_CLOSE's, only those after
  WM_CLOSE, those after WM_CLOSE but WM_TIMER's) are 1212-1258 bytes off from +5.
- 720640 `CSkidmarks::Render` (2 masked, 5 bytes: the three loop pointer steps' order). A `CVector &` reference local
  for the point reads (placed before or after `vert`) and `vert` declared ahead of Brightness change nothing. The
  second vertex written as `vert + 1` or `&vert[1]` is 1191 bytes off. Android's loop body is ours statement for
  statement.

**Learned.** A count probe that fixes one operand order can move an unrelated reused number in an earlier inlined copy.
For DrawBlips this happens with every probe position tried. So the requirement there is two coupled conditions, not a
single count.

**Next.** DrawBlips: find what in the original holds a locals-class number that keeps temp.x's $479 free while y moves
past $683. #2579's tvhook/pool kit could show which symbol takes $479's slot after a probe.
