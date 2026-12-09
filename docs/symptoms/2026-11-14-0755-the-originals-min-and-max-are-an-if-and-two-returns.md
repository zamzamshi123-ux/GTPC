# The original's CMaths::Min and Max are an if and two returns, not a ternary

Folded into docs/decompiling.md#cmathsmin-and-max on 2026-11-14.

Family: calls

**Symptom:** `x = CMaths::Min(x, v)` becomes a conditional store, where the original stores in both outcomes
(`jp L; fstp st(0); fld [x]; L: fstp [x]`). Or cl threads a constant arm of a Min past the next test, splitting a tail that
the original joins. libGTASA's line table puts every inlined Min at Maths.h:215:9 then 216:3 and every Max at 223:9 then
224:3 (124/315 and 156/322 rows, never a third line). Android's r15c clang gives exactly those rows for
`\tif (v1 < v2)` / `\t\treturn v1;` / `\treturn v2;` (with or without `else`), and only for that shape. A ternary puts all
its rows on line 215, whether it's written on one line or split over two.

**Try:** nothing in Maths.h yet (FAKEMATCH #2426). Measured on 53dacaa9a with the if form in Maths.h, using try-func
--all with and without /DNONMATCHING and mrank's masked counts:
- Drafts: `CTimer::UpdateVariables` (5618d0) matches with Android's `SetTimeStep(CMaths::Min(..., 3.0f))`. Min alone
  is enough. `ComputeEntityBoundingBoxCornersUncached` (5f1fa0) goes from 186 to 41 (142 with Min alone), and
  `CShadows::CastShadowEntityXY` (7086b0) gets worse, 31 to 53. No other draft moves.
- Matched functions that break: 423000, 429a70, 535fa0, 610560, 6ace70, 6b1880, 6e6ef0, 6f86a0, the count-fragile
  55a780 (Stats pad), and 4e4840 (without `else`) or 4e6f60 and 51a740 (with `else`, which changes symbol counts
  differently). About 20 more fail only because 535fa0's misplaced relocations spill into its callees' globals
  (gpCoronaTexture, gpShadowPedTex, RegisterStreak).
- Android's text fixes two: `CPopCycle::UpdateAreaDodgyness` (610560) and `CEntity::PreRender` (535fa0) use `MIN` where
  Android has `MIN`. Ours had CMaths::Min, which only matched because the ternary is the macro's code. So when a function
  matches with CMaths::Min where Android has MIN or MAX, the match is leaning on the ternary.
- Not fixed: 423000 (`Tweak / Max(1.0f, step)` divides after the subtraction instead of before; Android's
  `Max(step, 1.0f)` turns the compare round) and 6e6ef0 (the Max result stays on the x87 stack for `fld k; fmul st(1)`
  where the original does `fmul k`). Both are Max sites, and Min alone leaves them matching. The rest are operand-order
  ties after the change in the count of temporaries: 429a70, 6ace70 and 6b1880 (these two match with `MIN` at one
  Android `CMaths::Min`, lines 5016 and 8082, which Android doesn't back), and 6f86a0 (FAKEMATCH #2323's count: 13 bytes
  at best with 0 to 7 probe locals, with or without the three reference locals).

With Min alone, 5 matched functions break (429a70, 55a780, 6ace70, 6b1880, 6f86a0), but that isn't the original's
header. Tools: `/home/owner/.cache/gtasa-pc/helpers/minmax/` (cmp.py, mcmp.py, mdiff.py and the logs).
