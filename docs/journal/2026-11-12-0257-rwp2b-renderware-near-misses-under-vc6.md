# 2026-11-12: RenderWare near-miss drafts under VC6, second pass (rwp2b)

**Done**
- Matched: `_rpReadAtomicRights` (749120), `RwMatrixScale` (7f22c0), `RwD3D9DynamicVertexBufferCreate` (7f5a00),
  `_NodeClone` (805a20), `RwPalQuantAddImage` (80aa80), `_ForAllNodesWriteClusterAllocations` (80fc30),
  `_rxD3D9DefaultRenderCallback` (756df0), `LockPipelineExpandData` (8065e0), `RpWorldStreamRead` (762960).
- `AllocateToLeaf`, `LeafAddPixel` (palquant.c) and `LockPipelineExpandData` (p2define.c) are `static` again, as in the
  SDK's objects, now that a matched function calls them (part of FAKEMATCH #1649 and #475). `ReallocAndFixupSuperBlock`
  can't be yet: as a static VC6 inlines it into `RxPipelineLock`, its only caller in the matching build.
- babinwor.c's `WorldSectorStreamRead` and `PlaneSectorStreamRead` are compiled in the matching build (still drafts)
  for `RpWorldStreamRead`, which calls them.
- Closer: `_rpMatFXD3D9VertexShaderAtomicDualRender` (816a80) 1448 -> 6 bytes, `_rpMatFXD3D9AtomicMatFXBumpMapRender`
  (814460) 59 -> 30 instructions, `RpGeometryCreate` (74ca90) 26 -> 19 (and without #563's format copy).

**Learned**
- See docs/symptoms/2026-11-12-0253-* and -0254-*, and the extension of 2026-11-11-1446-*.
- `_ApplyEnvMapTextureMatrix` (814270) matches in the NONMATCHING build, but it's static and VC6 inlines it into
  BumpMapRender when that's its only compiled caller: it needs `_rpMatFXD3D9AtomicMatFXEnvRender` (813a10) compiled in
  the matching build too (out of `#ifdef NONMATCHING`, still a draft), as babinwor.c's reads are now.
- `tryv.py`-style ND scoring reads a compile error as 0 instructions off: check for "didn't compile" before trusting a 0.

**Next**
- 814270 once EnvRender's owner compiles it in the matching build; 7f3ea0, 80b5d0 and 81ea70 are 1-6 bytes of register
  or lea operand order that nothing tried moves.
