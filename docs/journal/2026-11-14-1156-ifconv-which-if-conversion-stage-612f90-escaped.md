# 2026-11-14: ifconv, which if-conversion stage 612f90's end escaped

**Done:** re-created idasw's patched logging C2 in this worktree's build/ifc (a runner for any unit, stage 1 and/or the
`over` rule switched off) and tested the ends of `CPopulation::ChooseCivilianOccupation` (612f90) against it, against
r15c's rows (`tools/line-diff.py --text`), and against IfConvert_branch read in an IDA copy of C2.DLL. Scanned the
game drafts' masked diffs (`tools/rank-drafts.py --show`) for setcc/sbb/cmov-like differences.

**Learned:**
- Only stage 1 has to be refused for 612f90: with the 7 arm first the `over` rule never fires, and stage 1 alone off
  gives the original's end. The -1-first form needs both off and then branches the wrong way. The rows put the select
  on the -1 return's line at depth 2, which a `return -1;` inside a block gives, so the end is most likely
  `if (!bTestForUsedOccupations) { ... return 7; } else { return -1; }` (symptom
  [1156](../symptoms/2026-11-14-1156-a-select-with-the-first-arms-value-first-only-needs-stage-one-refused.md)).
  This also corrects gline's note that only a switch puts the compare on a statement column.
- IfConvert_branch's checks are all structural or about the values, and cl's optimiser removes every cheap filler
  tried (dead stores, empty loops, unreferenced labels, repeated tests, unreachable returns) before the pass.
- The scan: among the 93 game drafts only 612f90, 614720 (AddToPopulation: ours `setne` into a flag where the original
  branches over `mov byte [x], 1`) and 738b20 (an `sbb` inside a block the original doesn't have) differ in a setcc or
  sbb, and no hunk has the `mov r, imm; jcc; mov r, imm` shape. 5d8cd0 already matches. 614720 and 738b20 were claimed
  by other agents within the last hours, so they were left alone.

**Decided:** 612f90 keeps its switch (3 bytes); the 7-first if/else is 13 bytes off until what stopped stage 1 is
known. Notes at the top of its comment.

**Next:** what in the 7 arm survived the optimiser in the original. Android's line table has 14 rowless lines between
the loops and the -1 return, and 10 after it, so the arm (or code after the if/else) held statements clang folded away
entirely; the IfConvert conditions above say which kinds of tuple would do it.
