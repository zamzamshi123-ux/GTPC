# 2026-11-17: rxD3D9SubmitNode's colouring comes from one failure edge (r80d)

**Done:** notes only. `rxD3D9SubmitNode` (80e270) is still a draft at 223 lines off its SDK object (59 with registers
and stack slots masked). The SDK object is byte-identical to the exe.

**What was found:**
- With every failure path written as a `goto` to the fallback, the draft is the base again (223), so the
  source-threaded CFG is what costs the colouring, not the hr initialiser itself.
- Letting one failure path at a time run through the hr test: the `IndexBuffer3D == NULL || numIndices > 65535` path
  gives 79 / 56 / 14 (raw / registers masked / registers and slots masked), the small path's failed lock 108, the
  large path's failed lock 123, the failed index-buffer lock 223. A valid form with an unknown hr on that path
  (`hr = -(HRESULT)numIndices`) is 81 / 59 / 28. Every constant on it is threaded before colouring (223).
- The SDK object sends that path straight to the fallback, with primCount in esi and numVertices in edi, so its
  colouring comes from the threaded CFG. The probe shows which pieces change: the zero's piece over the render-state
  calls stops at the entry and takes ebx (weight 2, where the base's runs on into the unindexed path at weight 0),
  vertices loses its entry piece, and the small loops' vertices reads join the fallback's in one piece of weight -2.
- The piece dataflow, read from VC6's C2 (vc6split_BlockMasks 1074449e, vc6split_AnticipateAvailable 10744725,
  vc6col_SplitSpillSet 10744286): only uses make a value available, a block's first def counts as a reference for
  the backward half, and both halves are unions over paths. Symptom 2026-11-17-0130.

**Next:** the requirement per piece is that the zero's entry piece ends before the unindexed path. Look for a
reference change in the entry blocks or the unindexed path's head that cuts it there with the threaded CFG.
