# 2026-11-13: rwsched, VC6 scheduler counts against the SDK's own objects

**Done**
- `CameraBuildParallelViewMatrix` (7ef1f0) matches (6 instructions off the SDK object before). Probing k bracket pairs
  on one statement showed that exactly 8 more nodes ahead of pos.y put RwMatrixOptimize's pushes among pos.z's loads.
  The form that keeps the dot products' order uses CameraSync's vector macros (#2291) in the second half, plus the first
  half's member brackets repeated there. This falls under FAKEMATCH #2291.
- `VectorMultPoints` (7ed670) matches (9 off before): 12 more nodes in the loop body, with the steps in Android's order.
  FAKEMATCH #2325.
- `CameraBuildPerspClipPlanes` (7ee740): 9 -> 5 off. One bracket round the first scale's argument turns every address
  temporary by one, which the commute ranks predicted for plane 0. Plane 3's sum order is left.
- `ImageResampleGetSpan` (80ca20): note only. This is x87 stack allocation (nArea is popped at the else arm's start and
  reloaded at the tail), not scheduling.
- `CalculatePerturbedUVs` (8149e0): not started (321 off the SDK object, mostly stack slots, not a scheduling draft).

**Learned**
- See symptom 2026-11-13-2221: measure the region count with k bracket pairs on one right-hand side, then place the
  nodes where they don't renumber the commute temporaries (after them, or a multiple of 4 ahead of them).
- Helpers in the worktree's build/rs/: exp.py (replace one function by a variant file, compile with logging VC6, diff
  against the SDK object), sl.py and nc.sh (sched lines and per-region node counts), wrap.py.
