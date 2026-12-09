# 2026-11-15: idavc6cs, VC6's operand rank, symbol pools and /G5 scheduler read in C2.DLL

**Done**
- Read VC6's `C2.DLL` (13.00.9044) in a copy (names and notes in `/home/owner/.cache/gtasa-pc/ida/vc6cs/NOTES.md`),
  starting from `tools/patch-c2.py`'s VC6 commute and sched hooks.
- Operand rank: `1071f734`/`1071f7f0` are cl 13's rank and hash; only the tree constant differs (opcode less 583 on
  opcodes 8 lower, so 7 less per tree, and 7 instead of 8 per reference). Symbols: `10701701`, pools of 32 from
  `1071c6fb`, opened in cl 13's order by `107190df`. Checked by compiling the same tiny files (build/cs/t1.c, t2.c in the
  worktree) with both logging compilers: equal numbers and majors, hashes 7 apart per tree; 36 float locals put the
  30th local at 128 (symptom 2026-11-15-0113-vc6s-operand-rank-*).
- Scheduler: under `/G5` VC6 uses its Pentium model, not cl 13's `/G6` one: width 2 with U/V pairing (`1075f249`,
  `1075f2ee`), no integer + x87 cycle, pseudo-ops and unpairable instructions alone, `fmul` throughput, and
  pointer-step folding with two vetoes (`10715ce0`, `10715d3e`) and a barrier edge after a fold (`1076faa8`).
  Priorities `height*8192 + succs/32` + memory read + float store (symptom 2026-11-15-0113-vc6s-g5-scheduler-*).
- A simulator (`/home/owner/.cache/gtasa-pc/ida/vc6cs/kit/sim6.py`) replays 11776 of the 11795 regions of all 96 RW
  files' logs exactly; cl 13's simulator on the same logs gets 9350. Ablations: without pairing 899 regions differ,
  without folding 278, without the fold veto 154.
- `docs/decompiling.md`: the VC6 scheduler and VC6 operand order sections point at the two symptoms.

**Left / next**
- No draft changed. Every RW draft named for this pass (7ca330, 7ca240, 7ca410, 7c9da0, 752320, 7c90d0, 81e720) was
  claimed in the six hours before (solo91's sweep, released; solo93 still on 81e720, 7c90d0 and 7c9da0); 7ee740 already
  matches (#2488) and 761170 is zcmp's. The next pass on them can use the rules directly: the skin blends' term order
  is a rank question (call, tree, leaf; numbers by first use; temporaries mod 4), and their x87/integer placement is a
  cycle count with the pairing rule (`probe6.py` measures paren-node counts against the original's order).
- The simulator's 19 misses are true-dependence folds C2 refuses for a reason in `1071635d` not modelled (for example
  RpClumpCreateSpace's `add eax, 4` before `mov edx, [eax]`), and cycle counts after string instructions.
