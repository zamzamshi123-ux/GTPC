# 2026-11-12: RenderWare near-misses under VC6, pass 3 (rw3b)

**Done**
- `SortVertsByMaterialCB` (75e230) matches as it was; RpGeometrySortByMaterial's draft is compiled in the matching build
  so the static is kept.
- `RwD3D9CreateVertexBuffer` (7f5500) matches: next before prev for the new free part, and the size reduced by the
  offset's move through a `newOffset` local.
- `RwCameraForAllAtomicsInFrustum` (7517f0) matches: the camera's extension after the count, a list local, the sector
  pointer stepped in the for statement, `i` as the test.
- `RtBMPImageWrite` (7ce990) matches with Android's two header writers as static helpers (FAKEMATCH #1934).
- Closer: `_rpD3D9GetVertexShader` 29 -> 24 bytes, `_rwD3D9Im3DRenderOpen` 38 -> 20 instructions,
  `_rwD3D9ImageFindFormat` 135 -> 84 instructions, `RwD3D9DestroyVertexBuffer` 6 -> 4 instructions.

**Left** (comments updated where something was tried): `_assignindex` (2 bytes, base/index), the MatFX default render
(2), `_rwD3D9Im2DRenderOpen` (9, the inlined Close's tail), `HeapFreeBlocksNewEntry` (23, registers),
`CameraBuildPerspClipPlanes` (23, dot-product terms: an exhaustive per-site search changes nothing), VectorMult*,
`_rwResourcesPurge`, `_NodeCreate`, the UDEC3 case of `_rpD3D9VertexDeclarationUnInstV2d`, `RwStreamSkip` (the original
saves edi inside the file case, which VC6 never did here) and the larger drafts.

**Note for the sister draft** `RwCameraForAllClumpsInFrustum` (7516c0): the atomics' version matched with a list local
and `i--, frustumSectors++` in the for statement; worth trying there.
