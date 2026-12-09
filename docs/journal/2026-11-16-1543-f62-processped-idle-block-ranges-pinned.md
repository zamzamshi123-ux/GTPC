# 2026-11-16: ProcessPed's idle block keeps all seven ranges in the original (f62)

**Done.** `CTaskSimpleFight::ProcessPed` (629920), following #2861: which of the seven ranges in the idle arm's block
after the inlined GetAvailableComboSet the original's IL lacks. No code change; the draft's comment has the result.

**Learned.**
- None of them can be missing. The original's block (629b44-629b9b, nothing jumps into it) holds the inline's return in
  al, the index in ecx, this in esi and pPed in ebx, so those four are ranges there. The constants 0 (two byte stores),
  1 (`push 1` and the dword store) and 4 (the index's `sub ecx, 4`) are each used by an instruction it has, and the
  push and the sub flag their constant's reference at cost 0 (the priority rule in decompiling.md), which still counts
  in n. A constant is a range only with 2 or more costed uses in the function, so a probe value used once has none.
- A third probe works like #2861's two: `- 77` for the index's 4 gives the original's code but that immediate (5
  masked), so ANY one of the three constants out of the block gives the original's allocation.
- Measured with currentCombo first (n, pPed): the call's result through an int8 local (7, 44); `(m_aComboData -
  MCOMBO_UNARMED_1)[m_nComboSet]` and `+ -MCOMBO_UNARMED_1` (cl turns both into `- 4`; 7, 44); the pointer sum (7, 44);
  an int32 index local (8, 50); a tMeleeComboSet pointer local (9, 60); the call assigned inside the index (7, 44);
  `GetRwObject()` (its this-$T is an extra range; 8, 50); only the store's 1, or only the push's 1, changed (7, 44).
- libGTASA calls GetAvailableComboSet out of line at the idle arm (line 314), so its DWARF says nothing about the inline
  there. Its rows put the index at 315:100 and the field at 315:120: Android's one-line
  `m_aComboData[m_nComboSet - MCOMBO_UNARMED_1].nAnimGroup`, as this text has it.
- Android's `GetMoveState() < PEDMOVE_JOG` compiles to `cmp 5; jl`; the original has `cmp 4; jle`, so the PC text's
  `<= PEDMOVE_WALK` is right.

**Next.** The 6 points likely come from outside the idle block: one more referenced range in each of 6 blocks pPed
lives through without a reference, or a cost change in pPed's other big blocks (the inline's weapon block +24, the SWING
block +16, the attack-arm block +16). Kit: the worktree's `build/f62/` (`blk.py` lists pPed's big blocks with their
referenced ranges; `vf.py` has the variants; `run.sh` and `pv.py` as in dA's kit).
