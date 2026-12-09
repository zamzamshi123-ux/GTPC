# 2026-11-15: rwz2, #2542's helper-parameter and result-variable rules on four RenderWare drafts

**Done**
- Measured `RpClumpClone` (749f70, 2 instructions off), `_rpMatFXD3D9VertexShaderAtomicDualRender` (816a80, 6),
  `RwD3D9DynamicVertexBufferLock` (7f5b10, 90 / 31 masked) and `RxLockedPipeUnlock` (805f40, 211 / 76 masked)
  against their SDK objects under VC6 and tried #2542's two rules on each. None moved; each draft has a note.
- 7f5b10: alignment helpers leave the bytes the same, because VC6 substitutes a plain variable argument (symptom
  `*-vc6-an-inlined-helpers-parameter-is-its-own-range-only-for-an-expression-argument`). In the SDK object
  vertexSize has no register because the manager index holds ebp. A local copy of the index goes to memory instead.
- 816a80: the UV-animation call and the palette test as inlined helpers leave the same 6 scratch-register choices.
- 749f70: the join's two reloads are in a block of their own with equal scheduler priority, so their order is the
  order they're inserted in. libGTASA's DWARF has no result variable to add.
- 805f40: the gap is the RwError slots. libGTASA's DWARF has no result local in this function or in the inlined
  PipelineUnlockTopSort.

**Left**
- All four stay drafts. 7c90d0 and 7ffff0 (also on the list) were held by solo97 and #2546, so I didn't work on them.
