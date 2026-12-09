# 2026-11-14: the register allocator's order, priorities and dropped constants, read from C2.DLL (idareg)

**Done:** read P2\color.c in a copy of cl 13's C2.DLL (ida/reg, routines renamed `colour_*`), starting from
tools/patch-c2.py's colour and constants hooks, and confirmed each step with extra hooks patched into this worktree's
logging copy only (helpers/idareg/hk.py and xp.py: `visit` = every range's prio, weight, order and free set when the
sorted list is built; `blk` = each block's weight, the number of ranges referenced in it and each range's cost there;
`scan` = the ranges unlinked when their free set empties; `delete` = ranges deleted and by whom).

**Learned:**
- The tie-break: `prio` descending, then `order` descending; exact ties go to the later-inserted range. #2348 was right
  and decompiling.md was wrong; it's corrected (symptom 1112).
- The priority: per block `w * n * cost` for referenced ranges, `-w * n` for ranges live through, with `w` = 1 shifted by
  the loop depth and `n` = ranges referenced in the block. Recomputed from the hooks it equals the logged prio for all
  527 ranges of TaskSeekEntity.cpp (symptom 1113).
- Constants are never kept out of colouring: one with no node was dropped by the spill scan after its last free register
  went to a range coloured before it, which patch-c2's log doesn't show (symptom 1114). A constant's use costs 0 or 1, so
  its prio is almost only the length of its span; its weight is its memory-operand uses less one.
- 695090: the 1 is at -107 and loses to pNewSubTask's split piece at -99; it needs nine points. 6513a0: tv1778 and pAnim
  tie at 30 from one block with five ranges; one more range in that block flips them to the original's (probe only).
  527fa0: the three constants are near -2000 and dropped; the original reloads them after a split.

**Next:** a natural statement for 6513a0's block (one more referenced range) is the cheapest of the three. A `dropped`
line in patch-c2.py's colour log (at 10722f3d) would make the missing nodes visible; that's a tools change for the
maintainer.
