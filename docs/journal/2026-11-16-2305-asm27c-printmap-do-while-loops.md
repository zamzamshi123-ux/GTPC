# 2026-11-16: asm27-c, CMenuManager::PrintMap 8 -> 4 masked (draft)

**Claimed:** only 575130 (60dc50, 5f1fa0 and 42de80 had comments in the last six hours or open PRs by others).

**Changed:** `CMenuManager::PrintMap` (575130) is still a draft, now 4 masked lines instead of 8. The CRect's third
product comes out `fmul [mem]` as in the original; left are the fourth product (`fld; fmul st(1)` and a later
`fstp st(0)`) and the zone loop's alignment pad.

- The two `(MAP_OFFSET_ - 140.0f) - ScreenPos.` brackets dropped: byte-neutral, two late temporaries fewer.
- The section loop as two do-whiles (INVENTED, draft only): a for loop's entry test numbers its compare ahead of the
  body (symptom 2026-11-16-2305), so two more late temporaries go. cvt(i + 1) is tv1539, cvt(j + 1) tv1546.

**Measured, not kept** (helpers/x3c: lv.py, feas.py, which turns the eight products into the tv shifts that would work):

- Each float bracket costs 1 late and 2 early temporaries, and the early class is full, so brackets never net a late
  temporary. The zone loop as do-whiles frees 4 early slots (byte-neutral): two brackets back give tv1552.
- Six or more `KeepIt(i);` probes in the test's block move the test's last `$T` to 1057 and the CRect's to 1061-1067,
  which needs cvt(j + 1) at 1553/1554: one short with the zone do-whiles and two brackets. With PlayerCoors dropped the
  test's `$T` is 1056 and all eight orders are right, but the CVector copy goes (22 masked).
- A named full-screen CRect ahead of `if (!status)` takes the test's `$T`s from the free list; with ten probes all eight
  orders are right at the current tvs, but the rect gets its own slot (frame 0x64 for 0x54).
- Unused ints (top or block), KeepIts ahead of the loops or the test, dead `if (bDebug)` probes (+1 early pool), and
  other PlayerCoors forms: no.

**Next:** one more late temporary ahead of the test with no early cost, or one fewer fresh c1 symbol ahead of the
test's last StretchY (what dropping PlayerCoors did) while keeping the CVector copy.
