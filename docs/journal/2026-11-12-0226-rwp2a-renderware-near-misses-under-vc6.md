# rwp2a: RenderWare near misses under VC6, pass 2

## Done

Matching (12, plus one matched the same way in #1903 at the same time):

- `RpGeometryTransform` (74bfe0, bageomet.c) and `RpAtomicDestroy` (749dc0, baclump.c): unchanged, now that their files
  are built with VC6.
- `_rpAtomicResyncInterpolatedSphere` (7491f0, baclump.c): `scale` computed before the morph-target pointers, and
  redundant brackets round the end radius, FAKEMATCH #1877.
- `RwMatrixQueryRotate` (7f2720, bamatrix.c): the `MatrixInvertGeneric` draft (7f2160) is compiled above it now (still a
  draft), with `MatrixQueryRotate` out of `#ifdef NONMATCHING`.
- `_rxD3D9VertexShaderWorldSectorAllInOneNode` (75ea00) and `_rpGeometryNativeRead` (763a80): block-scope locals declared
  at the top ([symptom](../decompiling.md#registers-locals-and-the-stack-frame-locals)).
  D3D9pipe.h's vertex-shader node data and the two shader-constant externs are no longer behind `NONMATCHING`.
- `RwImageAllocatePixels` (8027a0): the palette flag on its own and the size as `?:`
  ([symptom](../decompiling.md#conditions-switches-and-branch-layout-flow)).
- `_rpTriListMeshGenerate` (75d530): `numTriangles >= 2`
  ([symptom](../decompiling.md#loops-loops)); rw21
  landed the same fix in #1903 meanwhile, so the merge took main's text.
- `RwD3D9GetCurrentD3DDevice` (7f9d50, d3d9device.c, now on VC6): the four render targets cleared in a `for` loop, whose
  zero the inlined stream loop then counts from (Android's unrolled stores keep the zero in another register).
- `RpHAnimKeyFrameInterpolate` (7c5ca0) and `RpHAnimKeyFrameBlend` (7c60c0): the near-zero test written in the `if`
  ([symptom](../decompiling.md#conditions-switches-and-branch-layout-flow)).
- `_rwD3D9Im2DRenderIndexedPrimitive` (7fbd30): each branch tests `bufferMem != NULL` and returns its own
  `SUCCEEDED(hr)`, with one `return FALSE` at the end (the original's three epilogues), `bufferMem` declared before
  `raster`, and the index buffer locked through `bufferMem` too (a pointer of its own gets a slot of its own).

Closer, still drafts: `CameraBuildParallelViewMatrix` (7ef1f0) 222 -> 33 bytes, with brackets round three members
(both dot products still take the y term first); `_rx_rxRadixExchangeSort` (8103d0) 232 -> 182, with the cap on
minKeyIndex written as 4 lowered to numElements - 1.

## Left

Comments updated with what was tried: `DecodeAlpha3BitLinear` (81f0c0, 2 bytes), `_rpMatFXD3D9AtomicMatFXDefaultRender`
(812ac0, 2), `_rwD3D9Im2DRenderOpen` (7fb480, 9), `RwTextureCreate` (7f37c0, 4), `ImagePathForAllFullNames` (8030c0,
141), `SortPolygons` (759640, 222), `WorldLightSync` (750ac0, 370), `ImageResampleGetSpan` (80ca20, 577),
`_rwD3D9DecompressDXT5` (81edc0, 491). `_rwD3D9RasterSetFromImage` (8001e0, 1286) wasn't tried. Of d3d9device.c's drafts on the list,
7f8160, 7f8580 and 7fac10 were matched unchanged by rw20 (#1901) and `_rwD3D9RasterShowRaster` (7f99b0, 480) wasn't
tried.
