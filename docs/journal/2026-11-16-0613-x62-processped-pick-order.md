# 2026-11-16: CTaskSimpleFight::ProcessPed's zero register is lost to the pick order, not the pPed/tv1182 tie (x62)

**Done.** Logged the colouring of `CTaskSimpleFight::ProcessPed` (629920) with C2's per-block priority hooks for three
forms: the draft as it is (currentCombo declared after the chainsaw test, 7 masked), currentCombo declared first (97),
and that plus a probe store in the second SWING block (78). Tried 16 code-neutral rewrites with currentCombo declared
first. No code change: the draft's comment has the requirement.

**Learned.**
- At the probe's 43/43 tie, tv1182 is coloured first, as asm8 and solo51 found, so pPed already gets ebx and tv1182 ebp.
  The zero is still lost because pPed is now coloured ahead of tv1007 (m_pAnim, prio 38). With ebx taken, tv1167's
  second piece has only edx left. Its 100x-weight penalty (edx=1800) sends tv1007 to ebp, and the zero's split piece
  (weight 2 in the draft) finds ebp taken and stays in memory.
- With one pPed store removed from the idle block as a probe, pPed drops to 30, tv1007 takes edx and the zero's
  `xor ebp, ebp` comes back. So the requirement is pPed's prio <= 38 (tv1007 wins a tie on order), with tv1182 and
  tv1007 unchanged: 6 points off pPed with no code change. The probe's 3 aren't enough.
- Named locals in the SWING calls, ElapsedInMilliseconds and the idle anim, and the target position as a reference
  all leave pPed at 44. GetWeaponType() read as the member in GetAvailableComboSet drops its GetWeapon this-`$T` (pPed
  40) but changes that inline's registers. libGTASA's DWARF has GetWeapon inlined there anyway.

**Next.** Look for a lever worth -6 to pPed in blocks where neither tv1007 (blocks 93-96, 108) nor tv1182 (97-100)
lives. One range less in the idle block (n=7, pPed costs 6 there) would be exactly -6, but every range in that block is
in the original's code too. The kit (hooked logging C2, pb.py, pk.sh, rv.py) is in `.wt/x62/build/x62/`.
