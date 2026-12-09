# rwp2c: RenderWare near misses under VC6 (third list)

The list was 65 RenderWare drafts scoring at least 0.60 that no running agent held. Several were taken in the meantime
by other agents (d3d9device.c and d3d9convrt.c moving to VC6, batextur.c, rtslerp.c, baframe.c), so this pass worked
on about 20 of them.

Matched (8): `RpClumpCreateSpace` (749970), `RpAtomicCreate` (749c50), `RpAtomicGetWorldBoundingSphere` (749330),
`RtDictStreamWrite` (7cf490), `SkinGeometrySize` (7c6be0), `_rwD3D9VSGetInverseWorldMatrix` (7647b0),
`_rxD3D9VertexShaderDefaultBeginCallBack` (760df0), `_rwD3D9MatrixMultiplyTranspose` (7ca6c0). The forms that did it are
in the two symptom files of this time. Most came from reading the original's code for a statement Android doesn't have
or a macro it writes out, then trying two or three forms with `helpers/nrw3/tryv.py`.

Closer but still drafts: `MatrixMultiply` (89 to 32 bytes) and `RwMatrixRotateOneMinusCosineSine` (279 to 96): each
concatenation returning after its copy, bracketed products. The one-bone skin blends reached 78 bytes together with a
search but the argument registers stay swapped, so they were left as they were with a note.

No change: `RpSkinCreate` (the original tests the local array's address for NULL, VC6 folds it), `UnInstV2d`'s UDEC3
case, `_rpD3D9VertexShaderCacheOpen` (one SETMAX after the chain fixes the registers but moves the code),
`HeapFreeBlocksNewEntry`, `RwStreamSkip`, `CameraSync` (VC6 gives the same bytes for every bracket and operand order
tried in the inlined view matrix), `RtAnimInterpolatorAddAnimTime`, `RwCameraForAllClumpsInFrustum` (258 to 250 only).
Not reached: `WorldCameraSync`, `MatrixOrthoNormalize`.

Search scripts (per-element sum forms for a matrix product, blend macro lines) are in the worktree's build/rwp2c/.
