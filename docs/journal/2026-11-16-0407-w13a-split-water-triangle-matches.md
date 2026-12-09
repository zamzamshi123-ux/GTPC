# 2026-11-16: w13a, work list 13's first two items: SplitWaterTriangleAlongYLine matches

**Done:**

- **6ee5a0 `CWaterLevel::SplitWaterTriangleAlongYLine`** (3790 bytes to 0, FAKEMATCH #2769). The gap wasn't a sunk
  cross-jump stopping too late (DD4.5's bracket only stops merges, and this needed more merging). Both `X1 == X3` arms
  pass X1 twice to their last RenderWaterTriangle call, so cl keeps it in edx across the CRenPar copies. Those copies
  then use edi/esi and can't join arm D's tail. `X3` for the seventh argument (equal there) makes cl reread the slot.
  With tails2's `if (Y1 < Y3)` it matched; each change alone gave 3715 and 2863 bytes. Both are tagged. Inner and outer
  arm swaps were far worse (3723, 3945).
- **70a960 `CShadows::RenderStoredShadows`**: note only. Brackets round a bare local, a member or a constant leave no
  `#615`, so #2743's "no late temp" brackets can't move a region cut. The scheduler log also shows the first corner's
  gap isn't the cut. In the original, the first corner's V dot product starts with its y term, and our edges (fmul x
  then fld y, latency 0) don't allow that order, so it's a commute order. y's rank `32 * (1372 + 2 * 1364) + 48` wraps
  past 0x20000 to 00b0 against x's c190. The y members need 6 less in that sum. A CVector local for corner 0's position
  gives that but renumbers the main pass (1551 bytes).

**Left, with why:**

- 70a960: needs two or three fewer symbols numbered ahead of corner 0's V temporaries' y members, without moving the
  main pass's numbers. No form found in about 10 probes.

Scratch: `.wt/w13a/build/w13a/` (var.py, lconly.py, dots.sh, stretch.py, want.py; sch/ is a copy of helpers/close2/sch).
