# 2026-11-16: 629920 CTaskSimpleFight::ProcessPed: four of the six pPed points were the draft's written-out tail

**Done:** looked for the 6 priority points pPed has to lose (#2797, #2874) outside the idle block, with x62's hooked
logging C2 and two new tables: every block of the first colour pass with its referenced ranges, and for every range
how much pPed's, tv1182's and tv1007's prios would change if it had no references.

**Learned:**
- The draft's mouse-aim arm ends in `m_bIsInControl = false; return false;`. ch20 wrote that tail out to keep the
  inline's layout while currentCombo was declared late. Android's text has the store once, after the if. With
  currentCombo declared first, Android's arm form takes 4 points off pPed (44 -> 40), because the arm's last block
  references 1 range instead of 3. pPed is then coloured after tv1182, so the pair gets the original's registers (ebx
  and ebp). That leaves 2 points, or tv1007 +2. Any pPed <= 38 is enough: dA's block-44 probes on top of this give the
  original's code apart from their own immediates.
- Comparing a non-inline call's bool result with `true` (`IsPlayer() == true`, Android's `GetTarget() == true`) adds
  the constant 1 as a referenced range in that block with no code change: +2 to pPed in a block that references pPed.
  On an inline getter (IsFlagSet) it folds away.
- Ranges whose absence alone would give the last 2-3 points: pPed's GetPosition return `$T` (-3), the inlined
  GetAvailableComboSet's return `$T` (-2), the hit level's zero-extended index (-2), the inline's nComboSet (-3) and the
  constant 1 (-3). None of them has a natural form found with the original's code.

**Decided:** no code change, because this form is 81 masked against the draft's 7. The note in the draft records the
requirement and what was tried.

**Next:** find a code-neutral form that removes one of the ranges above, or adds one range referenced in each of two
blocks where pPed lives unreferenced (each block is -1). Kit: the worktree's build/p62c, also in helpers/p62c.
