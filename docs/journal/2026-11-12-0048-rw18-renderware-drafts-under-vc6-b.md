# 2026-11-12: RenderWare drafts under VC6, second batch (rw18)

**Done**
- p2core.c: `PipelineNodeDestroy` (8050c0) matched under VC6 unchanged (external in the SDK's object too).
- d3d9vertexshaderutils.c: `_rwD3D9VSGetWorldViewMultiplyTransposeMatrix` (7649d0),
  `_rwD3D9VSGetWorldNormalizedViewMultiplyTransposeMatrix` (764b50) and `_rwD3D9VSGetPointInLocalSpace` (764e70) match:
  each branch ends in its own tail, the products are `worldView * matrix`, and the point is copied field by field.
- bameshop.c: `TriStripFollow` (75a370) matches with Android's turn (`turnResult`, the odd-length test inside it and
  `nextEdge = NULL` to stop). `TriStripGetTriEdge`, which it inlines, comes out of its draft block.
- baworobj.c: `RwCameraForAllSectorsInFrustum` (751660) matches with `return camera` in the loop where Android breaks.

**Learned**
- docs/symptoms/2026-11-12-0048-vc6-pushes-a-calls-arguments-in-each-branch-when-each-branch-has-the-call.md.
- `RwCameraForAllSectorsInFrustum`'s two epilogues (the callback's failure loads `camera` from its own slot) are an early
  return in the loop under VC6; `break` gives one, as
  docs/symptoms/2026-11-11-2318-vc6-gives-an-early-null-return-its-own-epilogue.md found for `return NULL`.

**Left**
- `RwFreeListForAllUsed` (801e90), 8 bytes: the aligned entry's sum is `(alignment + link) + heapEntries + 7` in the
  original, `(alignment + heapEntries) + link + 7` under VC6, and eleven orders of the source's terms (pointer or integer
  arithmetic) all gave VC6's.
