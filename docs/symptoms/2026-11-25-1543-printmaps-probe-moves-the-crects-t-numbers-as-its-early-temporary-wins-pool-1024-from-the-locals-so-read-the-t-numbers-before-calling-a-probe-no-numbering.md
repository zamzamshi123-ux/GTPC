# PrintMap's probe moves the CRect's `$T` numbers, as its early temporary wins pool 1024 from the locals, so read the `$T` numbers before calling a probe "no numbering"

Family: locals

**Symptom:** a statement with no effect (`CModelInfo::GetModelInfo(i);` in CMenuManager::PrintMap, 575130,
Frontend.cpp:1663-1668, #2970) matches, and with and without it every pool count, the early count (1024), the locals
(336) and every commute `tv` are the same. Without it the CRect's StretchX/Y products come out as `fld tv; fmul st(0),
st(1)` ... `fstp st(0)`, 3 bytes longer, which looks like a value carried on the x87 stack from the section test.
c2b read it that way: an earlier version of this finding said the probe moves no number and breaks an x87 carry. That
was wrong.

**Try:** read the commute lines' `$T` numbers, not only the counts. lds (#4139, 2026-11-25; pool hooks on the logging
C2, kit `~/.cache/gtasa-pc/fm/lds/kit/`: `tl.py` for a combined symbol timeline, `c0s.py` and `pmrep.py` for PrintMap's
summary) found:

- **There is no carry.** Each StretchX/Y result is the inline's return `$T`, multiplied by `cvt(i+1)` = `tv1546` and
  `cvt(j+1)` = `tv1553`. A `$T` ranks `$T * 32` against `1044 * 32` and `1058 * 32`. With the probe the CRect's `$T`s
  are 1061 to 1067 and rank first, so the Stretch value is loaded and multiplied by `tv` (the original). Without it they
  are 1029 to 1035 and rank below, so `tv` is loaded first and the Stretch value popped later. The code generator loads
  the IL's first operand, so `fld mem; fmul st(1) ... fstp st(0)` means the memory operand ranked first. The x87 colour
  lines are the same both ways because these are unnamed tree values.
- **Why the `$T`s move: a race for pool 1024.** At the section test's 5th and 6th StretchX/Y expansions (the inliner
  phase, after the whole function's import), the early temporaries (`c0`) and the locals (`c1`, which hold the `$T`s)
  both need a new pool. With the probe, `c0` has 864 live and an empty free list at timeline index 1125 and opens 1024
  first. Without it, `c1` reaches 96 at index 1131, two events before `c0` (1133), so its `$T`s come from 1024 instead
  of 1056: -32 on the test's last `$T` (1057 to 1025) and on the CRect's four.
- **What the probe holds:** one early temporary from its import to its own inline expansion
  ([11-25-1543](2026-11-25-1543-an-inline-call-statement-with-an-unused-result-holds-one-early-temporary-from-the-import-to-its-own-expansion.md)).
  The late pass's `c0` peak (1024, the function's last lines) is unchanged, which is why the counts hid it.

So the tag comment's `$T` reason was right (lds rewrote it with the mechanism, same bytes). What would pay it: `c0` +1
(up to about +30) at the race and `c0` at most 1024 at the late peak, or the locals -2 at the race (-1 still opens at
index 1132, first). Measured, each without the probe:

- float brackets after the test (zone CRect, AreaName's PrintString arguments, the section CRect): they win the race,
  but an early temporary held for good puts the peak at 1025 and every late `tv` +32: 2200 bytes;
- the legend's `for` as a guarded do-while: every number right (peak 1024, CRect `$T1061-1067`), but the loop code
  changes ([11-25-1543 (do-while)](2026-11-25-1543-a-guarded-do-while-gets-a-for-loops-numbers-but-not-its-down-counter.md)): 1159 bytes;
- `== false`, nested ifs for `&&`, `x = x + ...`, explicit casts, `!= 0`, `++i`, `halfy == i`: identical IL, 2143
  bytes (the same as no probe); `i <= halfy + 2` 2142, the helper text as a ternary 2118.

Nothing after the test reads a value through a header inline (ZonesVisited, ZonesRevealed, MapLegendCounter and
HideAllFrontEndMapBlips have no getter in ours or Android's headers), and none of the locals or front-end temporaries
live at the race can go without changing code.

In general, a probe can move a symbol's number while every pool and `tv` count stays the same: a `$T` is a
locals-class symbol, and which class opens a pool first decides it. Compare the `$T` numbers on the commute lines with
and without the probe before calling it "no numbering".

**Issues:** #2970 proved blocked for the statement-level forms found (closest readable: the guarded do-while, numbers
right, loop code different).
