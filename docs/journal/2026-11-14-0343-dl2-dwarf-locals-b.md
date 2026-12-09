# 2026-11-14: dl2, the DWARF's locals against five drafts

## Done

- **CStreaming::RequestModelStream (40cba0)** matches. The DWARF's pToLoad (a CStreamingInfo * with no location,
  unused in Android's text) set just before SetStatus and used for the status store, RemoveFromList and ClearFlag
  gives the original's ebx/ebp (index * 20 / &ms_aInfoForModel[index]) and with them the breaks' block's place
  (solo5's reading: the fill's i reload). The last 2 bytes were loadSize stored before loadStart. All 32 subsets of the
  five info accesses through pToLoad tried: SetStatus plus RemoveFromList or ClearFlag match; any read through it
  doesn't. Symptom 2026-11-14-0343-a-named-pointer-*.
- **CWaterLevel::RenderBoatWakes (6ed9a0)** closer (masked 67 -> 16, 483 -> 460 bytes): no `fSpeed` local (the DWARF
  has none; cl still converts the uint8 speed once), and vec2dDirA copied first at the latch, which keeps it out of
  the x87 stack. Left: four 4-byte slots in another order; frame-model.py's `whatif` gets the original's with fWaveZ
  one reference fewer. Symptom 2026-11-14-0343-copy-order-*.

## Looked at, not changed

- 6af420 PlaceOnRoadProperly: the DWARF's locals are ours (one HeightFound). Rear statement orders: none closer.
- 738b20 CProjectileInfo::Update: Android's dropped vecTestPos block and fx/fy/fz change nothing.
- 6513a0 CTaskUtilityLineUpPedWithCar::ProcessPed: the DWARF-only locals are the RtQuat macros' own; the inlined
  helper's animGroup changes nothing. The range that takes ebp first is the inlined ComputeCriticalBlendTime's group
  pointer (tv1778, prio 30, order 410), tied with pAnim (30, 132).

## Helpers

- `build/dl2/` in the dl2 worktree (not committed): rms*.py, bw*.py, pi1.py, por1.py variant lists for
  helpers/mrank/var.py, x87.sh (logging compile + one function's x87 lines).
