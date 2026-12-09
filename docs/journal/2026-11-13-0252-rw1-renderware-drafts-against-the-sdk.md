# 2026-11-13: rw1, RenderWare's drafts measured against the SDK's objects; three files' statics back

**Done**
- Measured RenderWare: 1,540 functions, 1,447 `matching`, 84 `nonmatching`, 9 with no row. The 9 are all hand-written
  MASM (the SDK's x86matml.obj, x86matvc.obj and baprocfp.obj, whose sections are `_rwcseg`/`_rwdseg`): the four
  `rwIntelx86AsmV3dTransform*`, `rwIntelx86AsmMatrixMultiply` and its `sub_8571c4`, `rwProcessorInitialize`, `sub_85742b`
  and `rwProcessorForceSinglePrecision`. Left, as asked.
- Every `nonmatching` row against the SDK's object, by name, with the relocations masked: 82 of the 84 are the SDK's code
  unchanged (same size, 0 bytes off). The two that aren't are `_rpD3D9GenerateVertexShader` (75f0b0: 0x1c40 bytes against
  the SDK's 0x1c6c) and `RwD3D9RasterStreamReadDDS` (81f360: 0x16b0 against 0x19e1, which d3d9dxttex.c already says
  Rockstar changed).
- Every draft with `try-func.py SRC ADDR --symbol S --flags /DNONMATCHING --diff`, counted in instructions with the
  relocations and branch targets masked (a sequence diff, so a register swap counts each instruction it touches):

| Address | Function | Instructions off | Ours/original |
|---|---|---|---|
| 80b5d0 | `_assignindex` | 2 | 122/122 |
| 801e90 | `_RwFreeListForAllUsed` | 6 | 100/100 |
| 7ed670 | `_VectorMultPoints` | 10 | 65/66 |
| 749f70 | `_RpClumpClone` | 13 | 206/206 |
| 7f2160 | `_MatrixInvertGeneric` | 13 | 125/125 |
| 7ee5a0 | `_CameraSync` | 14 | 135/135 |
| 80b730 | `_addvolume` | 14 | 166/165 |
| 81ea70 | `__rwD3D9DecompressDXT3` | 15 | 259/256 |
| 759640 | `_SortPolygons` | 16 | 115/114 |
| 74ca90 | `_RpGeometryCreate` | 21 | 179/178 |
| 8030c0 | `_ImagePathForAllFullNames` | 21 | 126/128 |
| 809780 | `_FrameSyncHierarchyRecurseNoLTM` | 21 | 31/31 |
| 8099f0 | `_HeapFreeBlocksNewEntry` | 21 | 64/64 |
| 7f12f0 | `_MatrixMultiply` | 22 | 115/115 |
| 7ef1f0 | `_CameraBuildParallelViewMatrix` | 23 | 117/117 |
| 7ee740 | `_CameraBuildPerspClipPlanes` | 24 | 592/592 |
| 7f1d00 | `_RwMatrixRotateOneMinusCosineSine` | 24 | 212/212 |
| 806de0 | `__NodeCreate` | 24 | 112/115 |
| 816a80 | `__rpMatFXD3D9VertexShaderAtomicDualRender` | 24 | 758/758 |
| 8103d0 | `__rx_rxRadixExchangeSort` | 29 | 202/202 |
| 7fb480 | `__rwD3D9Im2DRenderOpen` | 31 | 105/105 |
| 7c75b0 | `_RpSkinCreate` | 32 | 161/157 |
| 80ca20 | `_ImageResampleGetSpan` | 34 | 225/223 |
| 75e310 | `__rpWorldPipelineOpen` | 37 | 44/50 |
| 750480 | `_WorldCameraSync` | 39 | 208/208 |
| 7ca330 | `__rpD3D9SkinGenericMatrixBlend1Matrix` | 42 | 81/81 |
| 7ca240 | `__rpD3D9SkinGenericMatrixBlend1Weight` | 45 | 88/88 |
| 7f1590 | `__rwMatrixIdentityError` | 46 | 66/66 |
| 75eed0 | `__rpD3D9GetVertexShader` | 47 | 164/164 |
| 81edc0 | `__rwD3D9DecompressDXT5` | 49 | 233/230 |
| 80bf20 | `_RwPalQuantMatchImage` | 50 | 423/427 |
| 7ff450 | `_D3D9Image32GetFromRaster` | 57 | 454/450 |
| 74d190 | `_RpGeometryStreamRead` | 59 | 430/422 |
| 763310 | `_PlaneSectorStreamRead` | 63 | 227/233 |
| 7f5b10 | `_RwD3D9DynamicVertexBufferLock` | 69 | 116/118 |
| 752320 | `__rpD3D9VertexDeclarationInstWeights` | 75 | 622/618 |
| 801c30 | `__rwFreeListAllocReal` | 76 | 112/114 |
| 75e5e0 | `_D3D9WorldSectorDefaultInstanceCallback` | 83 | 328/331 |
| 7f8640 | `_RwD3D9ChangeVideoMode` | 85 | 355/351 |
| 7ffff0 | `__rwD3D9ImageFindFormat` | 85 | 176/172 |
| 7fee20 | `__rwD3D9RGBToPixel` | 104 | 173/179 |
| 7f7730 | `__rwD3D9CameraClear` | 110 | 657/657 |
| 814460 | `__rpMatFXD3D9AtomicMatFXBumpMapRender` | 110 | 472/466 |
| 810d20 | `_MatFXMaterialCopy` | 114 | 325/317 |
| 805f40 | `_RxLockedPipeUnlock` | 116 | 530/539 |
| 7582f0 | `__rxD3D9VertexShaderAtomicAllInOneNode` | 122 | 413/409 |
| 80a510 | `__rwStringStreamFindAndRead` | 127 | 213/217 |
| 7ca410 | `__rpD3D9SkinGenericMatrixBlend2Weights` | 133 | 240/240 |
| 7f40f0 | `_TextureDefaultRead` | 133 | 311/322 |
| 75a960 | `_BuildMeshGenerateExhaustiveTriStrip` | 137 | 872/868 |
| 753b60 | `__rpD3D9VertexDeclarationInstV3dMorph` | 147 | 755/754 |
| 80e020 | `__rwD3D9Im3DRenderOpen` | 148 | 146/147 |
| 761170 | `__rxD3D9VertexShaderDefaultLightingCallBack` | 156 | 466/465 |
| 75b780 | `_RpTriStripMeshTunnel` | 164 | 319/314 |
| 7f1930 | `_MatrixOrthoNormalize` | 167 | 311/311 |
| 801390 | `_D3D9Raster24_32LinearSetFromImage` | 177 | 395/378 |
| 80f0d0 | `__rxChaseDependencies` | 178 | 325/326 |
| 7c9680 | `__rpD3D9SkinAtomicCreateVertexBuffer` | 186 | 547/564 |
| 7578c0 | `_D3D9AtomicDefaultInstanceCallback` | 187 | 802/806 |
| 7c7b90 | `__rwSkinD3D9AtomicAllInOneNode` | 188 | 443/445 |
| 759790 | `_TriStripStripTris` | 194 | 773/782 |
| 80c600 | `_RwImageResample` | 204 | 291/283 |
| 811410 | `_MatFXMaterialStreamRead` | 218 | 467/457 |
| 7c78a0 | `__rpD3D9SkinVertexShaderMatrixUpdate` | 226 | 221/219 |
| 81e720 | `__rwD3D9DecompressDXT1` | 232 | 275/267 |
| 7fc4d0 | `_RwD3D9SetSurfaceProperties` | 243 | 353/351 |
| 754e20 | `__rpD3D9VertexDeclarationInstTangent` | 259 | 323/316 |
| 80e270 | `_rxD3D9SubmitNode` | 267 | 576/565 |
| 7cdf60 | `_RtBMPImageRead` | 297 | 565/571 |
| 81f360 | `_RwD3D9RasterStreamReadDDS` | 298 | 1784/1779 |
| 80af60 | `_RwPalQuantResolvePalette` | 333 | 398/410 |
| 7c90d0 | `__rpD3D9SkinGeometryReinstance` | 337 | 492/476 |
| 800c80 | `_D3D9RasterPalletizedSetFromImage` | 348 | 656/655 |
| 7c8060 | `__rpD3D9SkinVertexShaderAtomicRender` | 367 | 462/468 |
| 8001e0 | `__rwD3D9RasterSetFromImage` | 409 | 536/538 |
| 7fcac0 | `__rwD3D9RenderStateOpen` | 421 | 473/482 |
| 74b420 | `_RpClumpStreamRead` | 459 | 705/701 |
| 816310 | `__rpMatFXD3D9VertexShaderAtomicEnvRender` | 461 | 652/641 |
| 813a10 | `__rpMatFXD3D9AtomicMatFXEnvRender` | 483 | 730/731 |
| 7fd100 | `__rwD3D9RenderStateReset` | 529 | 537/553 |
| 7c9da0 | `__rpD3D9SkinGenericMatrixBlend` | 531 | 415/419 |
| 7fe420 | `__rwD3D9RWSetRenderState` | 781 | 648/685 |
| 8149e0 | `_CalculatePerturbedUVs` | 1103 | 1308/1304 |
| 75f0b0 | `__rpD3D9GenerateVertexShader` | 2357 | 2121/2112 |

- Direct call targets, ours (VC6's object) against the asm's, for the drafts whose call counts differ: most differ in what
  VC6 inlines. Ours inlines more in `_rwD3D9RenderStateOpen`, `Reset` and `RWSetRenderState` (the setters, as their
  comments say), `TextureDefaultRead` (its second `RwTextureSetMaskName`), `MatFXMaterialStreamRead` and `MatFXMaterialCopy`
  (`MatFXGetData`, `rpMatFXSetupDualRenderState`), `_rwD3D9RasterSetFromImage` the opposite (the original inlines
  `D3D9ConvR8G8B8A8ToA1R5G5B5` and `A4R4G4B4`, VC6 calls them, while it inlines the three-term converters), and
  `RpGeometryStreamRead` the opposite too (one `GeometryAnnihilate`).
- Statics back where the SDK's objects have them (`t`), found by comparing every RenderWare object of the matching
  build's storage classes with the SDK's:
  - babintex.c: `countTexturesInDictionary`, `writeNativeTexture` and `destroyTexture` were external because their callers
    were drafts; those all match now, so they're static, and every function in the file still matches.
  - nodeD3D9AtomicAllInOne.c: `D3D9VertexElementSortCB` (FAKEMATCH #1032's third part) and `D3D9AtomicDefaultInstanceCallback`
    are static; the latter's draft is compiled in the matching build, not linked, and the matched callers reach its asm
    through a new alias row.
  - d3d9dxttex.c: `DecodeAlpha3BitLinear` is static and placed after `_rwD3D9DecompressDXT5`, as in the SDK's object, and
    the three helpers the decompressors inline are `__inline` rather than `__forceinline`; the decompressors are compiled
    in the matching build. VC6 then gives the SDK object's shape (docs/symptoms/2026-11-13-0252-*). The drafts' diffs are
    unchanged (DXT1 232, DXT3 15, DXT5 49).
- Left with what was tried (not committed, nothing moved): `RwFreeListForAllUsed`'s sum signed (the 2049 mechanism) in
  eight forms; `SortPolygons` with Android's NULL arms for the rasters; `RpClumpClone`'s no-frame arm with the status set or
  the RWERROR first; the five d3d9rendst.c statics made static and defined after `_rwD3D9RWSetRenderState` (VC6 still
  inlines all five); `RwD3D9SetRenderState`, `SetSamplerState` and `SetTextureStageState` `__inline`, and six forms of
  `RwD3D9SetRenderState`'s tests, casts and a closing `return;` (Open's and Reset's `RwD3D9SetRenderState` calls stay at
  16 and 17 against the original's 18 and 21; at most two more `RwD3D9SetSamplerState` calls out of line); `/d2inls` and `/d2inlt` on `_rwD3D9RasterSetFromImage`
  and `_rwD3D9RenderStateOpen` (no change); `_rwD3D9LightDirectionalEnable` plain with four forms of its macros' tests (VC6
  still calls it from `_rwD3D9LightsGlobalEnable`, so #1032's first part stays).

**Learned**
- Nearly all of what's left of RenderWare is the SDK's own code, so its source is SDK-equivalent: what differs is form.
- Which calls VC6 inlines into a caller depends on the cost of the caller's other calls and tests: a `__forceinline` call
  costs none of it, an explicit compare a little (symptom 2026-11-13-0252, with 2026-11-12-2022's).
- `/d2inls`/`/d2inlt` passed through `try-func.py --flags` change nothing under VC6 here either, so the inliner can't be
  probed that way.

**Next**
- The setters' and the MatFX getters' inlining needs VC6's inliner decisions logged, as cl 13's are; the logging VC6 has
  only the constants and the allocator.
- skind3d9.c's `_rpD3D9SkinFFPAtomicRender` and `_rpD3D9SkinVertexShaderAtomicRender` are static in the SDK too; making them
  so means taking their declarations out of skind3d9.h, which four other files include.
