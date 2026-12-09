# 2026-11-15: tails2, the cl 13 game drafts scanned for tail-copy differences

**Done**
- Ranked the 86 game drafts (`tools/rank-drafts.py --part Game`), dropped the 33 claimed in the last six hours or
  excluded (627600, 747eb0, 72cae0, 46b460, 63e990 and the simsched/c1num/zcmp/solo94 ones), and ran
  `try-func --diff` on the other 55. Classified with helpers/brt's an.py (none is a pure jump-target, block-order or
  extra-copy difference now), by the share of diff hunks next to a branch, and by call counts (helpers/callcmp.py).
  The old `nearmiss/branch-only.txt` list is spent: all its T/B/D drafts match now but 45d060 (claimed) and 5d8980
  (only the shade bit's `movzx` left), and 4e7990 is code selection.
- 6e7d40 `CWaterLevel::AddWaterLevelTriangle` MATCHES. With the jump-list hook: the first branch's shared
  `ThirdIndex = Vtx3` gives its then-arm's `jmp` an empty join as its first target, so its `sunk` is tried there and
  the jump is only threaded on afterwards; the last branch's then-arm `sunk` runs first and merges the two
  `ThirdIndex = Vtx1` copies. With ThirdIndex set in each arm the first branch's arm sinks `mov edx, edi` into the last
  branch's else arm first (the original's First, Third, Second order) and the last then-arm keeps its own copy.
  Symptom 2026-11-15-0034-*.
- Notes only:
  - 4b7cd0 `CInformGroupEventQueue::Add`: the loop's `return false` copy is Q (attached before the post-loop check's)
    and an exit arm, so it is always deleted; the original keeps it, so its jump was attached later (threaded) than any
    direct `return` in the loop can be. Its first differences (absolute-pointer walk, -1 in ebp) are elsewhere anyway.
  - 6ee5a0 `SplitWaterTriangleAlongYLine`: the two X1 == X3 arms' last calls are identical (92 instructions) but
    their pair's cost sum lands on exactly 20 and doesn't merge; the original sinks both into the last arm's call,
    which needs its registers for the CRenPar copy.
- Looked at and left: 5027d0 (the second arm skips the loop before layout, an IL-level known value, not a tail
  merge), 455000, 563950, 68dc60 (dead stores), 738b20 (the rocket tails merge only with the right registers),
  71e5d0, 4caae0, 4e0450, 745920, 4e6550 (allocator), 5f8900, 71a220, 6ed9a0 (frame/x87/colour).

**Next**
- The rule's lever that worked was WHEN a jump first targets the shared code (an empty join delays it a pass), not
  the copies themselves. Drafts whose original moves an instruction to the end of another arm (odd statement order in
  one arm) are worth reading for the same cause.
