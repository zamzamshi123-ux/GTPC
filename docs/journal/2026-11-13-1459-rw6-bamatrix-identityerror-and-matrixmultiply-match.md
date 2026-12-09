# 2026-11-13: rw6, bamatrix.c: _rwMatrixIdentityError and MatrixMultiply match; the rotation's draft from 55 bytes to 27

Task: carry on the pass over RenderWare's drafts (VC6), the x87 and sum-order ones first, with the commute log.
Claimed on #361 (7f12f0, 7f1590) and #362 (7f1d00).

**Done**
- `_rwMatrixIdentityError` (7f1590, 208 bytes) matches and is accepted. Two things: the four sums are flat and written
  out, the position's too (Android groups z's member products and uses RwV3dDotProduct for the position), which is
  what the asm shows, as VC6 adds the sums by rank and the original's order x, position, z, y is the flat sums'
  (82 bytes to 33); and brackets round two of x's products, which only move two pairs of integer moves and are a
  FAKEMATCH (#2274): the one bracketing of 4096 that matches.
- `MatrixMultiply` (7f12f0, 320 bytes) matches and is accepted, static as in Android and the SDK's object. Its brackets
  are a FAKEMATCH (#2275): zsrv's rwl2's for the first nine statements (#2262) and, for the position's three, the form
  whose bytes match the original's furthest out of 17836 per statement. No one form for all twelve was found (64
  bytes at best).
- `RwMatrixRotateOneMinusCosineSine` (7f1d00) stays a draft, 55 bytes off to 27 (13 instructions to 7) with brackets
  round the first row's three right-hand sides, which move six integer instructions up one place among the x87 ones;
  the original has four of them one place further up still. Searches that didn't find it are in its comment.
- The count over every RenderWare draft at the start of this pass (registers and stack offsets masked; sequence
  difference, multiset difference, sequence difference unmasked):

| Address | Function | Instructions (ours/original) | Masked sequence | Masked multiset | Unmasked | Calls |
|---|---|---|---|---|---|---|
| 80af60 | `RwPalQuantResolvePalette` | 398/410 | 121 | 40 | 328 | 13/13 |
| 80b5d0 | `assignindex` | 122/122 | 0 | 0 | 2 | 1/1 |
| 80b730 | `addvolume` | 166/165 | 11 | 3 | 14 | 2/2 |
| 80bf20 | `RwPalQuantMatchImage` | 423/427 | 40 | 42 | 46 | 4/4 |
| 7fb480 | `rwD3D9Im2DRenderOpen` | 105/105 | 6 | 8 | 10 | 7/7 |
| 7ffff0 | `rwD3D9ImageFindFormat` | 176/172 | 50 | 42 | 85 | 4/4 |
| 8001e0 | `rwD3D9RasterSetFromImage` | 536/538 | 161 | 124 | 408 | 20/18 |
| 7f7730 | `rwD3D9CameraClear` | 657/657 | 19 | 38 | 20 | 64/64 |
| 7f8640 | `RwD3D9ChangeVideoMode` | 355/351 | 29 | 48 | 30 | 42/42 |
| 81e720 | `rwD3D9DecompressDXT1` | 275/267 | 146 | 54 | 232 | 0/0 |
| 81ea70 | `rwD3D9DecompressDXT3` | 259/256 | 9 | 15 | 15 | 0/0 |
| 81edc0 | `rwD3D9DecompressDXT5` | 233/230 | 28 | 17 | 49 | 1/1 |
| 81f360 | `RwD3D9RasterStreamReadDDS` | 1784/1779 | 55 | 23 | 289 | 73/73 |
| 7fe420 | `rwD3D9RWSetRenderState` | 648/685 | 730 | 611 | 743 | 14/28 |
| 7f5b10 | `RwD3D9DynamicVertexBufferLock` | 119/128 | 52 | 49 | 72 | 3/3 |
| 752320 | `rpD3D9VertexDeclarationInstWeights` | 622/618 | 63 | 94 | 55 | 0/1 |
| 753b60 | `rpD3D9VertexDeclarationInstV3dMorph` | 755/754 | 46 | 91 | 126 | 0/0 |
| 754e20 | `rpD3D9VertexDeclarationInstTangent` | 323/316 | 93 | 61 | 330 | 6/6 |
| 75eed0 | `rpD3D9GetVertexShader` | 164/164 | 9 | 14 | 29 | 3/3 |
| 75f0b0 | `rpD3D9GenerateVertexShader` | 2121/2112 | 989 | 597 | 2155 | 216/217 |
| 761170 | `rxD3D9VertexShaderDefaultLightingCallBack` | 466/465 | 105 | 51 | 146 | 13/13 |
| 7578c0 | `D3D9AtomicDefaultInstanceCallback` | 802/806 | 61 | 48 | 186 | 19/19 |
| 80e020 | `rwD3D9Im3DRenderOpen` | 146/147 | 17 | 17 | 138 | 8/8 |
| 80e270 | `rxD3D9SubmitNode` | 580/569 | 94 | 75 | 221 | 47/47 |
| 75e5e0 | `D3D9WorldSectorDefaultInstanceCallback` | 328/331 | 26 | 7 | 82 | 11/11 |
| 8149e0 | `CalculatePerturbedUVs` | 1305/1320 | 47 | 15 | 325 | 36/36 |
| 816a80 | `rpMatFXD3D9VertexShaderAtomicDualRender` | 758/758 | 0 | 0 | 6 | 128/128 |
| 810d20 | `MatFXMaterialCopy` | 325/317 | 59 | 62 | 107 | 21/20 |
| 811410 | `MatFXMaterialStreamRead` | 467/457 | 499 | 90 | 213 | 47/44 |
| 7c78a0 | `rpD3D9SkinVertexShaderMatrixUpdate` | 221/219 | 166 | 106 | 224 | 9/9 |
| 7c8060 | `rpD3D9SkinVertexShaderAtomicRender` | 453/452 | 19 | 21 | 58 | 25/25 |
| 7c9da0 | `rpD3D9SkinGenericMatrixBlend` | 415/419 | 428 | 180 | 531 | 0/0 |
| 7ca240 | `rpD3D9SkinGenericMatrixBlend1Weight` | 88/88 | 42 | 16 | 45 | 0/0 |
| 7ca330 | `rpD3D9SkinGenericMatrixBlend1Matrix` | 81/81 | 40 | 12 | 42 | 0/0 |
| 7ca410 | `rpD3D9SkinGenericMatrixBlend2Weights` | 240/240 | 116 | 66 | 133 | 0/0 |
| 7c90d0 | `rpD3D9SkinGeometryReinstance` | 492/476 | 176 | 118 | 335 | 12/10 |
| 7c9680 | `rpD3D9SkinAtomicCreateVertexBuffer` | 547/564 | 86 | 75 | 185 | 12/12 |
| 7c75b0 | `RpSkinCreate` | 161/157 | 22 | 18 | 29 | 4/4 |
| 7ee5a0 | `CameraSync` | 135/135 | 9 | 4 | 9 | 5/5 |
| 7ee740 | `CameraBuildPerspClipPlanes` | 592/592 | 24 | 12 | 24 | 4/4 |
| 7ef1f0 | `CameraBuildParallelViewMatrix` | 117/117 | 19 | 16 | 19 | 1/1 |
| 8030c0 | `ImagePathForAllFullNames` | 126/128 | 4 | 4 | 15 | 12/12 |
| 80c600 | `RwImageResample` | 291/283 | 51 | 24 | 190 | 4/4 |
| 80ca20 | `ImageResampleGetSpan` | 225/223 | 16 | 10 | 16 | 0/0 |
| 809780 | `FrameSyncHierarchyRecurseNoLTM` | 31/31 | 0 | 0 | 21 | 2/2 |
| 7f40f0 | `TextureDefaultRead` | 299/295 | 21 | 24 | 72 | 31/31 |
| 805f40 | `RxLockedPipeUnlock` | 530/539 | 56 | 55 | 107 | 23/21 |
| 806de0 | `NodeCreate` | 112/115 | 20 | 19 | 20 | 6/6 |
| 80f0d0 | `rxChaseDependencies` | 325/326 | 84 | 19 | 178 | 20/20 |
| 8099f0 | `HeapFreeBlocksNewEntry` | 64/64 | 2 | 0 | 20 | 3/3 |
| 7f12f0 | `MatrixMultiply` | 115/115 | 6 | 12 | 6 | 0/0 |
| 7f1590 | `rwMatrixIdentityError` | 66/66 | 44 | 12 | 43 | 0/0 |
| 7f1d00 | `RwMatrixRotateOneMinusCosineSine` | 212/212 | 13 | 2 | 13 | 3/3 |
| 801c30 | `rwFreeListAllocReal` | 112/114 | 39 | 16 | 75 | 1/1 |
| 7ed670 | `VectorMultPoints` | 65/66 | 10 | 7 | 10 | 0/0 |
| 80a510 | `rwStringStreamFindAndRead` | 213/217 | 64 | 40 | 124 | 14/13 |
| 763310 | `PlaneSectorStreamRead` | 227/233 | 54 | 22 | 63 | 18/18 |
| 749f70 | `RpClumpClone` | 206/206 | 5 | 10 | 7 | 24/24 |
| 74b420 | `RpClumpStreamRead` | 695/681 | 302 | 82 | 303 | 84/82 |
| 74ca90 | `RpGeometryCreate` | 179/178 | 5 | 7 | 18 | 8/8 |
| 759790 | `TriStripStripTris` | 777/782 | 52 | 43 | 105 | 23/23 |
| 75a960 | `BuildMeshGenerateExhaustiveTriStrip` | 872/868 | 20 | 16 | 90 | 42/41 |
| 75b780 | `RpTriStripMeshTunnel` | 319/314 | 55 | 39 | 145 | 10/11 |
| 75e310 | `rpWorldPipelineOpen` | 44/50 | 9 | 12 | 49 | 6/6 |

**Learned**
- A named float local's sum is one tree in the statement that adds them, and VC6 orders those by size before hash: a
  macro's brackets put its sum first (docs/symptoms/2026-11-13-1458-vc6-named-float-sums-*).
- Where integer instructions land among x87 ones follows the trees of the block's first statements: brackets there
  move them, statement order doesn't (docs/symptoms/2026-11-13-1458-vc6-integer-moves-*).
- Every form of a small function fits in one compile: 4096 forms in ten seconds, compared by bytes with relocations
  masked (docs/symptoms/2026-11-13-1458-thousands-of-forms-*). What such a search finds is a FAKEMATCH unless
  something else gives the reason.
- From the original's orders and the documented rank model, MatrixMultiply's address temporaries would need numbers
  that are 3, 3, 1 mod 4 for a column's at, up and right reads in most statements (natural source: gaps of 4 and 5),
  and the model has no solution at all with ties kept in source order: ties follow the earlier sort, which goes by
  offset, so z, y, x. That is worked out, not seen in a log of the original.

**Decided**
- Both matches are tagged rather than left as drafts: the brief's rule is tag and open a cleanup issue. Android's flat
  x and y sums are kept as they are; only z's bracket and the position's macro went, on the asm's evidence.

**Tools** (scratchpad/rw6): `mass.py` (the one-compile search, with a furthest-prefix metric), `x87.py` and `xs.py`
(symbolic x87 expressions of both sides of a diff), `fv.py` (whole-function variants through try-func), `mmsolve*.py`
(the rank model as a constraint search).

**Next**
- bacamera.c's `CameraSync` (claimed; zsrv's rwop has the other two), `_rpD3D9SkinVertexShaderAtomicRender`, then
  step 2.
