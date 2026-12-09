# 2026-11-13: sdk, RenderWare drafts against the SDK's own objects

**Done**
- Read what the SDK libraries' objects hold (symptom 2026-11-13-1938): the same VC6 12.00.9044 with `/G5`, rcsid
  strings with Perforce revisions (the exe has 89, so the game's revision of each RW file can be checked against the
  SDK's: 10 files are older in the game), static function and variable names, FPO records per function (frame and
  parameter dwords, saved registers), and VC6's emission order. No types, locals or line numbers.
- Compiled every RW unit with drafts (build flags + `/DNONMATCHING`, logging VC6) and compared each draft with its SDK
  object, relocations named. 53 of 55 SDK functions are the original's code; 75f0b0 and 81f360 aren't (their files are
  later revisions in the SDK).
- `MatFXMaterialStreamRead` (811410) and `MatFXMaterialCopy` (810d20): still drafts, both now with the SDK object's calls.
  The inliner replay against the SDK object's calls needed 484 to 515 of budget before StreamRead's
  RpMatFXMaterialSetEnvMapTexture (466 before). Braces round single-statement `if` bodies in StreamRead and in
  MatFXGetData/MatFXGetConstData, `!= NULL` on StreamRead's texture tests, and no result local in
  RpMatFXMaterialSetBumpMapFrame give every verdict of the file. 811410: 266 -> 173 instructions off the SDK object
  (43 masked, all one choice: ours keeps 0 in ebx and material in esi). 810d20: 123 -> 107.
- `_rwD3D9RasterSetFromImage` (8001e0): still a draft, with the SDK object's calls. The SDK object expands all four 16-bit
  conversions in D3D9Raster16LinearSetFromImage's arms, which the functions' sizes (44, 44, 55, 53 against 101 of budget)
  can't give; written out in the arms, with the source pointer stepped first and the X1R5G5B5 arm before R5G6B5, it's
  428 -> 79 instructions off the SDK object (138 -> 30 masked).
- Notes added to 7c90d0, 81e720, 761170 (correcting #2308's "SDK compiler" note), 7fe420 and 75b780. Nothing matched.

**Learned**
- Diff a RenderWare draft against its SDK object, not the exe: same compiler, relocations by name, and `allf.py` shows
  at once whether the rest of the file still compiles to the SDK's code after a change.
- For inline-budget drafts, `sim.py` replays VC6's logged inliner with changed sizes and checks the whole file against
  the SDK object's call relocations, which turns "the original inlines X here" into exact size ranges in a second.
  It reproduced our own objects' calls exactly for rpmatfx.c, d3d9convrt.c and bameshop.c (d3d9rendst.c is off by one
  call in `_rwD3D9RenderStateReset`).
- 75b780's and 7fe420's earlier size analyses (rw4, rw2) are confirmed exactly by the SDK object.

**Every RW draft against its SDK object** (instructions off, from `oc.py`; masked = registers masked, approximate
because masking also renumbers jumps; calls "differ" means order or count, "indirect register only" means only the
register of a `call [reg + n]`):

| Address | Function | SDK object = original | Off | Masked | Calls |
|---|---|---|---|---|---|
| 80af60 | `RwPalQuantResolvePalette` | yes | 398 | 181 | same |
| 80b5d0 | `assignindex` | yes | 2 | 0 | same |
| 80b730 | `addvolume` | yes | 13 | 10 | same |
| 80bf20 | `RwPalQuantMatchImage` | yes | 53 | 16 | same |
| 7578c0 | `D3D9AtomicDefaultInstanceCallback` | yes | 264 | 103 | differ |
| 80e270 | `rxD3D9SubmitNode` | yes | 226 | 448 | indirect register only |
| 7f7730 | `_rwD3D9CameraClear` | yes | 1 | 0 | same |
| 7f8640 | `RwD3D9ChangeVideoMode` | yes | 5 | 5 | same |
| 75eed0 | `_rpD3D9GetVertexShader` | yes | 22 | 2 | same |
| 75f0b0 | `_rpD3D9GenerateVertexShader` | no (later revision) | 2425 | 543 | indirect register only |
| 761170 | `_rxD3D9VertexShaderDefaultLightingCallBack` | yes | 210 | 98 | same |
| 7c9da0 | `_rpD3D9SkinGenericMatrixBlend` | yes | 578 | 426 | same |
| 7ca240 | `_rpD3D9SkinGenericMatrixBlend1Weight` | yes | 45 | 45 | same |
| 7ca330 | `_rpD3D9SkinGenericMatrixBlend1Matrix` | yes | 42 | 40 | same |
| 7ca410 | `_rpD3D9SkinGenericMatrixBlend2Weights` | yes | 136 | 109 | same |
| 7c90d0 | `_rpD3D9SkinGeometryReinstance` | yes | 406 | 199 | indirect register only |
| 7c9680 | `_rpD3D9SkinAtomicCreateVertexBuffer` | yes | 246 | 113 | same |
| 7c78a0 | `_rpD3D9SkinVertexShaderMatrixUpdate` | yes | 89 | 130 | same |
| 7c8060 | `_rpD3D9SkinVertexShaderAtomicRender` | yes | 49 | 11 | indirect register only |
| 75e5e0 | `D3D9WorldSectorDefaultInstanceCallback` | yes | 79 | 25 | indirect register only |
| 7ee740 | `CameraBuildPerspClipPlanes` | yes | 9 | 9 | same |
| 7ef1f0 | `CameraBuildParallelViewMatrix` | yes | 6 | 6 | same |
| 81e720 | `_rwD3D9DecompressDXT1` | yes | 227 | 199 | same |
| 81ea70 | `_rwD3D9DecompressDXT3` | yes | 6 | 0 | same |
| 81edc0 | `_rwD3D9DecompressDXT5` | yes | 49 | 27 | same |
| 81f360 | `RwD3D9RasterStreamReadDDS` | no (later revision) | 1214 | 682 | differ |
| 7ffff0 | `_rwD3D9ImageFindFormat` | yes | 109 | 50 | same |
| 8001e0 | `_rwD3D9RasterSetFromImage` | yes | 79 | 30 | same (this PR) |
| 752320 | `_rpD3D9VertexDeclarationInstWeights` | yes | 40 | 9 | same |
| 754e20 | `_rpD3D9VertexDeclarationInstTangent` | yes | 265 | 163 | indirect register only |
| 7fe420 | `_rwD3D9RWSetRenderState` | yes | 366 | 282 | differ |
| 8030c0 | `ImagePathForAllFullNames` | yes | 13 | 2 | indirect register only |
| 7c75b0 | `RpSkinCreate` | yes | 27 | 13 | same |
| 80a510 | `_rwStringStreamFindAndRead` | yes | 144 | 83 | differ |
| 805f40 | `RxLockedPipeUnlock` | yes | 211 | 76 | differ |
| 810d20 | `MatFXMaterialCopy` | yes | 107 | 122 | same (this PR) |
| 811410 | `MatFXMaterialStreamRead` | yes | 173 | 43 | same (this PR) |
| 801c30 | `_rwFreeListAllocReal` | yes | 101 | 35 | same |
| 7f5b10 | `RwD3D9DynamicVertexBufferLock` | yes | 90 | 31 | indirect register only |
| 8149e0 | `CalculatePerturbedUVs` | yes | 321 | 314 | same |
| 816a80 | `_rpMatFXD3D9VertexShaderAtomicDualRender` | yes | 6 | 0 | same |
| 80f0d0 | `_rxChaseDependencies` | yes | 151 | 99 | differ |
| 759790 | `TriStripStripTris` | yes | 432 | 69 | indirect register only |
| 75a960 | `BuildMeshGenerateExhaustiveTriStrip` | yes | 131 | 66 | same |
| 75b780 | `RpTriStripMeshTunnel` | yes | 171 | 62 | differ |
| 809780 | `FrameSyncHierarchyRecurseNoLTM` | yes | 21 | 0 | same |
| 8099f0 | `HeapFreeBlocksNewEntry` | yes | 20 | 2 | same |
| 80c600 | `RwImageResample` | yes | 185 | 168 | same |
| 80ca20 | `ImageResampleGetSpan` | yes | 13 | 9 | same |
| 7ed670 | `VectorMultPoints` | yes | 9 | 9 | same |
| 763310 | `PlaneSectorStreamRead` | yes | 71 | 47 | differ |
| 74ca90 | `RpGeometryCreate` | yes | 36 | 2 | indirect register only |
| 75e310 | `_rpWorldPipelineOpen` | yes | 43 | 6 | same |
| 749f70 | `RpClumpClone` | yes | 2 | 2 | same |
| 74b420 | `RpClumpStreamRead` | yes | 297 | 239 | differ |

**Next**
- The register-only drafts against their SDK objects (masked 0-2: assignindex 80b5d0, _rwD3D9CameraClear 7f7730,
  _rwD3D9DecompressDXT3 81ea70, _rpMatFXD3D9VertexShaderAtomicDualRender 816a80, FrameSyncHierarchyRecurseNoLTM 809780,
  HeapFreeBlocksNewEntry 8099f0, ImagePathForAllFullNames 8030c0, RpGeometryCreate 74ca90, _rpD3D9GetVertexShader
  75eed0, RpClumpClone 749f70) are allocator work; the SDK object gives the exact target for the allocator log.
- 811410: find what gives material a register over the zero constant (the SDK object loads material into ebx first).
- 8001e0: rasExt itself in edi and the lock flags zeroed first.
- The other "differ" drafts (74b420, 80a510, 805f40, 80f0d0, 763310, 7578c0) with `sim.py` and `oc.py -c`.
