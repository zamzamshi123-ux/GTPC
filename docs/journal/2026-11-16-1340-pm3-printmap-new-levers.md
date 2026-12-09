# 2026-11-16: pm3, CMenuManager::PrintMap against the pass-17 levers (notes only)

**Unchanged.** `CMenuManager::PrintMap` (575130) is still the 8-line draft. #2803's requirement stands: cvt(j + 1) must
be tv1537 or tv1538 (it's tv1550), with no early pool added.

**Pools, from #2513's replay (slack.py).** c0 (early temps) has slack 0 and deficit 32. c1 (locals, `$T`s, inline
parameters) has slack 16 and deficit 16. The last c1 pool ahead of the late temps (1376) is opened by the black border
CRects' split members. So any added IL node moves every tv by 32. Closing a pool needs 32 fewer c0 nodes or 16 fewer c1
symbols, and the 19-20 late temps that route would then need cost c0 nodes too.

**The pass-17 levers, each measured** (helpers/x57/lv.py, copied to build/pm3 with fixed paths):
- DWARF locals: Menu_MapRender lists nothing ahead of the loop that this lacks. `Int32 i, j;` ahead of xxx or max_n
  leaves every number as it is.
- Getters: `CTimer::GetCurrentTimeInPauseMode()` at the three timer reads opens a c0 pool (+32, late count unchanged).
- One-column macros: libGTASA has no rows for PrintMap (Android's is empty). MAP_R/B/L/T macros with their own
  brackets add two parens to the tests, which costs a pool (+32; 47 masked).
- `return;` for `break;`, and a shared return: PrintMap has no switch, and code follows both loops.
- Header-inline brackets: CRect, CVector2D and StretchX/Y have no bracket to drop.

**Also no change:**
- the timer block inverted;
- the first DrawRect's sizes cast to float;
- the zoom's first test written the other way round;
- either operand order of the test's sums and products.

Each section-test compare written the other way round moves the tvs +2, the wrong way.

**Pads can't stand in.** Unused ints move only c1's count, wherever they sit. With k of them, the test's `$T`s become:

| k | test's `$T`s |
|---|---|
| 4 | 879/893/1025/1029 |
| 8 | 819/1025/1029/1033 |
| 12 | 759/1029/1033/1037 |
| 16 | 731/1033/1037/1041 |

At k = 4 the third product needs d in 2..6 and the fourth needs 10..11. At k = 8 the second product needs d < 0. So
d = 12 or 13 at k = 0 is the only solution, and nothing found is byte-neutral beyond the two `(MAP_OFFSET_ - 140.0f)`
brackets (d = 2).
