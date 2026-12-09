# RenderWare near misses under VC6, pass 3 (rw3a)

Half of the RenderWare drafts left on main after the night's VC6 passes (59 functions, d3d9device.c left alone for
#1931), each tried from what its comment said was left.

What matched, and why:

- `ApplyEnvMapTextureMatrix` (814270) already matched under VC6; it only needed its callers (the EnvRender and
  BumpMapRender drafts) compiled in the matching build so that the static is emitted.
- `_rwD3D9ImageFindRasterFormat` (7fff00): the format calls written into the call arguments, the type computed after
  the sizes, and `type |= ...` in the texture case.
- `RwMatrixInvert` (7f2070): a return after each inversion, and RwV3dDotProduct for the inlined
  MatrixInvertOrthoNormalized's position (the SDK macro's brackets give the product order).
- `_rwD3D9PixelToRGB` (7ff070): 555's alpha store written last, so that VC6 stops cross-jumping 1555 into 555.
- `RwCameraForAllClumpsInFrustum` (7516c0): the sector's list through a local and the sector pointer stepped in the
  for statement (rw3b found the same for the atomics version independently, #1935).
- `WorldLightSync` (750ac0): `RwInt32 nStack = 0;` at its declaration.
- `RtSlerpGetMatrix` (7ebf40, FAKEMATCH #1936) and `VectorMultVectors` (7ed7d0, FAKEMATCH #1937): brackets round lone
  operands, as the SDK's vector macros write them, set VC6's x87 load order. VectorMultVectors also needed
  `while (--numPoints >= 0)`.

Closer: WorldCameraSync (558 -> 153 bytes), RpGeometryCreate (nested tests, the original's flow; 18 instructions),
RwMatrixRotateOneMinusCosineSine (every float instruction right; only the scheduling of four integer stores left),
MatrixInvertGeneric (macro-style brackets, 45 -> 12 instructions), CameraSync (40 -> 9 instructions, the same).

The searches that paid: per-line and per-product bracket forms (`helpers/rw3a/allprod.py`, `unwrap.py`, `lone.py`,
`cd.py`), statement order inside a case, and initialisation at declaration. Register-only differences (DXT3's two
loop counters, DualRender's rotation, FrameSyncHierarchyRecurseNoLTM, _rpD3D9VertexShaderCacheOpen) didn't move.
