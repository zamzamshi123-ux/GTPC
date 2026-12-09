# 2026-11-16: ProcessPed's 6 points are one range in the idle arm; pads leave FindWeaponLockOnTarget's latch (dA)

**Done.** Pass 18's levers over three drafts: `CTaskSimpleFight::ProcessPed` (629920),
`CPlayerPed::FindWeaponLockOnTarget` (60dc50) and `CPedGeometryAnalyser::ComputeEntityBoundingBoxCornersUncached`
(5f1fa0). Read-only first (libGTASA's locals, inlined calls and rows against our text), then probes and variants.
No code change; each draft's comment has the result.

**Learned.**
- 629920: with currentCombo declared first, ONE range fewer in the idle arm's block after the inlined
  GetAvailableComboSet (n 7 -> 6; pPed is referenced 3 times there, +42) takes pPed from 44 to 38, which is exactly
  x62's requirement. Two probes show it gives the original's code: the arm's two zero stores as other constants, or
  PEDMOVE_STILL's push and store as other constants. Each leaves only its own two immediates different (and
  relocations), with the zero back in ebp. Changing one zero store only leaves the zero in the block (102 differing).
  cl buckets constants by value alone (the byte and dword 0 share id 1), so no spelling of the 0 or the 1 is a range of
  its own; chained stores leave pPed at 44.
- 60dc50: 1 to 12 unused `int32` pads ahead of the ped pool, and 1 to 16 at the function's top, give the bytes of
  asm9's dead read alone. The latch's two pieces follow their drop prios (pool -176, tv1617 -182), not range ids.
- 5f1fa0: no site for the pass's levers. The DWARF's `int i;` is at 395 with the box loop at 396, so the FLT_MAX
  stores sit in the row-less 381-388, ahead of ped_base, as the draft has them.

**Next.** 629920: find which of the idle block's seven ranges (pPed, this, the constants 0, 1 and 4, the index
temporary, the inline's return) the original's IL lacks while its code still has it. Kit: the worktree's `build/dA/`
(x62's priority hooks, `v.py` with the probes, `pv.py` and `tf.sh` for masked counts).
