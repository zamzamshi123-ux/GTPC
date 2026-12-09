# close2: UpdateCarOnRails closed with the scheduler simulator; 816a80's ghost pick not found

- 436540 `CCarCtrl::UpdateCarOnRails` MATCHED, accepted with FAKEMATCH #2730. Starting point: asm4's 95 dead
  `SetMoveSpeed(CVector(0, 0, 0))` statements, 19 bytes off (Interp's `fstp`/`fild` after DirXb's `movsx`). In the
  logging compile's region, Interp's outer bracket is a #615 node between the fidiv and the fstp. It loses unit 0 to
  the movsx at cycle 48. With the node dropped, the simulator gives the original's order (symptom
  2026-11-16-0010). Android's unbracketed Interp fixed that order but changed the second lane offset's fold (750 bytes
  for 92-99 statements, and with the block before the wobble). The bracket round the numerator's cast instead
  (`((float)(...)) / (float)...`) matched at 95 statements. Then the pad was made smaller: a logging compile gives the
  seed's tv per variant (`seed.py`). Ten one-term Dir statements add about 544, so 18 of them reach tv2045. Five
  statements of four Dir terms each also reach tv2045 and match. One statement of 19 or 20 terms misses (tv2013,
  tv2077).
- 816a80 `_rpMatFXD3D9VertexShaderAtomicDualRender`: still 4 bytes (0 masked) with rwtag's `?:`. Pointer `?:`, nested
  `?:`, call in both arms and eight more conditions all give 4 or worse. The notes are in the draft.

Scripts are in the worktree's build/close2/: v.py (probeacc's harness), sch/ (the sched kit with fixed paths, lc.sh
for a logging compile), seed.py (prints a variant's wobble seed and link temporaries), r7.py (simulates a region
with one node dropped).
