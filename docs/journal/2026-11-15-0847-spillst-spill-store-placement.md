# 2026-11-15: where cl 13 puts a spilled range's store, read in C2 (spillst)

**Done.** I read `spill_store_after_defs` (C2 1074e05d) and the three passes before it in `colour_spill_dropped_ranges`
(1074d99c): 1074d365 gathers each block's references to the spilled ranges, 1074dc23 runs the liveness passes (the
last one says where each range's stack slot is still wanted, kept at block +58h), and 1074d5fb builds the register
pieces. Then I checked the store rule with hooks on this worktree's logging C2.DLL (one line per block with its wanted
set, one per definition of a spilled range, one per store), restored afterwards. Applied to 6cf1a0
`CTrailer::SetupSuspensionLines`, which now **matches**. New symptom: 2026-11-15-0847-*.

**Learned.**
- The store goes right after the last definition in a block whose slot is wanted below, and nowhere else. Every
  definition ends the want. Six tiny cases agreed with this (the symptom lists them).
- 6cf1a0: with `pParentFrame` initialised from `m_aCarNodes[20]`, copy propagation folds it into the test's value
  (tv684), so the only definition is in the test's block, which is where ours stored it. With
  `RwFrame *pFrame = m_aCarNodes[20]; RwFrame *pParentFrame = pFrame;`, `pFrame` (which then walks the parents) is set
  more than once. So the copy stays a range of its own, starting in the `if`, and its store lands after the parent's
  read, as in the original. libGTASA's DWARF has the two declarations on lines 191 and 192, in this order.
- Sweep of the 75 game drafts (try-func --diff, then each side's saves and any stack store that moved across a branch).
  No draft has a save-placement gap of its own, and none has a spill store moved without other differences. 710310,
  71a220 and 4c4570 save registers in other places, but only because other registers hold their values (colouring). The
  moved stores in 426ef0, 457410, 4caae0 and 6aab50 sit inside larger differences.
- 4e6550 AddSayEvent (FAKEMATCH #2598): with the `||`, the save-placement log shows the `||` return (libGTASA's line 235) as the
  block laid out last before the exit. That holds in the "order regs" list, before the late layout pass, which is why
  the final layouts agree. That block lies outside ebx's region. With the two ifs, the block laid out last is the
  `FreeSlot < 0 || FreeSlot >= 5` return, which lies inside the region. The order is reverse postorder with jump targets
  visited first, so the first `||` return that the depth-first walk reaches always ends up right before the exit. A
  natural form that keeps line 235's `||` must therefore send the walk to the exit earlier, through some block inside
  ebx's region. I found none in the time I had.

**Next.** 4e6550: look for an earlier test whose first jump goes to a return inside ebx's region (or an exit not fallen
into), checking the candidates against libGTASA's rows for lines 221 to 235.
