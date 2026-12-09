# 2026-11-16: x57, PrintMap's last section-test and CRect temporaries move together

**Done:** `CMenuManager::PrintMap` (575130, 8 masked). I classified its differing lines with tonight's rules, measured
about 120 probe variants with the commute log, and listed its late temporaries with tvorigin's `tvhook` (restored
afterwards). It doesn't match. The draft gets an `(x57)` note; the code is unchanged.

**Learned:**
- The 8 lines are the CRect's last two products plus the alignment jump those bytes cause. No DWARF local, scratch
  turn, region cut or layout is involved: the products' operand order comes from their ranks alone.
- The section test's last `$T` and the CRect's last `$T` are late-split numbers that stay exactly 4 apart. Top ints,
  references, ints and KeepIt statements in the if-block, nested KeepIts in the CRect's argument and a named CRect
  all move both by the same amount, or they break the test's first three products. So the gap never widens.
- That leaves the tvs. `cvt(j + 1)` has to be tv1537 or tv1538 (it's tv1550), which means 12 or 13 fewer
  function-VN temporaries ahead of the section test with the same early pool count. The early class is full. Each
  float bracket adds 1 tv and 2 early temps, so adding one moves every tv by 33. The only byte-neutral removals are
  the two `(MAP_OFFSET_ - 140.0f)` brackets (-2), and the zoom's `+=` rewrites change the code.

**Next:** the other route is one early pool less (about 70 fewer early temporaries anywhere in the function, so that
19-22 brackets fit after it). It needs a reference-local or similar form that removes IL nodes without changing the
code (#2783 dropped a pool that way). Kit: build/x57/ in the x57 worktree (lv.py prints all eight products' tv/`$T`
numbers per variant, plus the try-func score with -t), also copied to ~/.cache/gtasa-pc/helpers/x57/.
