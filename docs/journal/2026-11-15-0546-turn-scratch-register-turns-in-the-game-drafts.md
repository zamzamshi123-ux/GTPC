# 2026-11-15: which game drafts are "one turn of eax/ecx/edx off", and what starts each turn (turn)

**Done:** a serial `try-func --draft --diff` scan of the 76 game drafts (the d3d9raster.c ones left out), each lined up
by a sequence diff with immediates masked, counting the instructions that differ only by eax/ecx/edx renamed. Notes
only, on the four drafts that were rotation-heavy and not claimed in the six hours before: `Resolutions` (745920),
`CCarCtrl::PickNextNodeRandomly` (42de80), `CGroupEventHandler::ComputeResponseLeaderEnteredCar` (5f8900) and
`CPlayerPed::FindWeaponLockOnTarget` (60dc50). No code changed.

**Learned:** the drafts where renames are most of the gap are 745920 (22 of 26), 60dc50 (34 of 50), 4dfe30, 4d47f0,
6ee5a0, 4c8e60, 63e990 and 436540; in 710310, 527fa0, 45f380, 42de80, 426ef0 and 6aab50 renames are under half, with
frame, loop-shape or colouring differences ahead of them. None of the four looked at has a lone integer move ahead of
its turn, as 738b20 had (#2578):
- 745920 and 4d47f0 turn at a flag's `& 1`: everything before it is the same, the last scratch register both take is a
  `lea eax` for a call's argument, and the original then takes the next register (ecx / cl) where ours takes al. In
  4d47f0 the instructions are otherwise the same, so it's the register, not the form, that turns.
- 42de80 turns at the first loop's inlined FindSequenceElement: the original loads Loop once at the loop's top into
  ecx. Passing `(Int16)Loop` (a probe: it adds a movsx) makes the argument a temporary loaded there, and the scratch
  registers from there to the second loop are the original's; plain copies (an (UInt32) or (long) cast, a block-scope
  counter, the callee assigning or changing Element) are propagated away and change nothing.
- 5f8900's two renames are inside its two-call compare, whose call order is the whole difference.
- 60dc50's two later spans are the same turn, with the code between them the same instruction for instruction; the
  cone's vecForward copy comes in already turned, and its declaration forms don't move it.

**Next:** 4d47f0/745920's byte temporary is the common lead (why al and not the next register after a `lea eax`).
42de80 needs what keeps the original's inlined argument as a temporary in loops 1 and 3 but not loop 2. The scan
scripts are in the worktree's `build/turn/` (rot2.py, phase.py, mv.py, at.py, score.sh).
