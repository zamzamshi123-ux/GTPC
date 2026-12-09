# 2026-11-14: line-table pass over twelve drafts (gline)

**Done:** read Android's line table and DWARF (W1, W2, W4, W5, W7 of the sixth pass) against 627600, 63e990, 46b460,
695090, 5dad00, 612f90, 563950, 5f8900, 73b550, 6a8c00, 6aab50 and 4dd4a0. Two drafts got closer:
- 612f90 ChooseCivilianOccupation: the end is a `switch` on bTestForUsedOccupations (its select's row is at a keyword
  column, symptom 2026-11-14-0403). 11 masked instructions to 2.
- 695090 FollowPedFootsteps: Android's `for (int i = 1; ...)` (DWARF: `i` declared on the loop's line, in its own
  block). 25 masked instructions to 19.

**Learned:**
- 5f8900: the columns of Android's SetTask(CPed *) need a bracket round the GetTaskType compare and the body inside the
  loop's `if`. The bracket compiles the same here, so the call-order gap isn't that.
- 73b550: nothing address-taken is declared after the second vBulletPath in Android's DWARF, so a later declaration
  isn't what keeps the original's from being marked (W7).
- 6a8c00: W7's marked local is the dry branch's GetSpeed result. Android's table has 68 rowless lines after it.
- 6aab50 and 4dd4a0 have the original's frame size, so there's no W7 frame symptom there.
- 627600's case order and 46b460's last ten instructions aren't tail problems. 63e990 is register rotation.
- 5dad00's loop header rows don't separate a `for` from a `while`.

**Next:** 612f90's `dec al` against `test al, al`. Maybe a switch on a value other than the bare flag, or a block
around it (the row is at two indents).
