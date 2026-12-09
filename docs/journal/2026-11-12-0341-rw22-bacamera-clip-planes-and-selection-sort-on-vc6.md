# 2026-11-12: bacamera.c's clip planes and p2resort.c's selection sort under VC6 (rw22)

**Done**
- `CameraBuildParallelClipPlanes` (7eede0) matches and is accepted (from 0x560 bytes against 0x410). It reaches the
  corners after the transform through `frustumVerts` and the planes through a `frustumPlanes` local, and
  `rwFrustumPlaneSetClosest` reads the normal's bits as an `RwInt32` (it stays external for its draft caller,
  FAKEMATCH #458).
- `_rxSelectionSort` (810630) matches and is accepted: `numElements <= 1`, the scan pointer one element ahead, and
  `n != 0` for the inner count (FAKEMATCH #1920, new).
- `CameraBuildPerspClipPlanes` (7ee740) goes from 0x825 bytes against 0x6a0 to the original's size, 23 bytes off. It
  uses the same locals, and a `farCorner` pointer in the corner loop.
- d3d9rendst.c's four drafts are released unchanged. VC6's per-caller inlining budget inlines more of
  `_rwD3D9RWSetRenderState`'s setters and more of `_rwD3D9RenderStateOpen`/`Reset`'s `RwD3D9SetRenderState` calls
  than the original does. Moving the five #967 statics below `_rwD3D9RWSetRenderState` gets them inlined as well.
  Notes are on #341.

**Learned**
- docs/symptoms/2026-11-12-0341-vc6-reaches-a-structures-arrays-through-locals-the-source-had.md

**Left**
- `CameraBuildPerspClipPlanes`: the operands of three dot-product terms (plane 0's x and z, one in plane 4) are
  loaded the other way round, and no order of `RwV3dDotProduct`'s arguments moves them (2026-11-12-0026).
