# 2026-11-15: fold1, the block layout's readings folded into decompiling.md by hand

**Done:** the long write-ups of 2026-11-13 to 2026-11-15 on block order, threading, if-conversion, switch lowering,
cross-jumping and the late layout pass folded into "The block layout" as prose, each linking its file, which keeps a
`Folded into` line (24 files).

- New subsection **Block order, the late layout pass and if-conversion**: the six steps in order, the reverse postorder
  at `order regs` (0209), threading's same-condition rule (2040, 1316, 0029), the two if-conversion stages and what
  refuses them (1104, 1156, 2048), switch lowering (1103), `sunk` in instruction order and through joins (1747, 0034,
  2119), the late pass's pull rule (0711, 1000, 0630) and its copy-back of short tails (2022).
- The `copy` bullet corrected: calls don't stop the copy (`call=` stayed 0 for every kind tried, 2022), it applies to
  joins inside a function as well, and 13-1344's join one over the limit.
- "What the layout says the source was" got shared blocks in two pieces, hoisted heads and per-path constants (0707,
  0434, 0202), early returns (2304, 1214, 0141), a select stored early (1105) and tests clang drops (2304).

**Decided:** 2026-11-15-1636 ("a folded `/ 1.0f` stops later clamps threading") is retracted by 2040 and gets a
`Superseded by` line. Its idea could come back from the same draft, so the new subsection says it was wrong and why
(the masked count hid 3 displacement bytes).

**Next:** the scheduler and x87 files, operand order and C2's temporaries, the stack frame, loops, the inliner,
count-fragile functions, the debug info; then the link pass.
