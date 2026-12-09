# rw8: RenderWare drafts, VC6 pass 8 (inlined helpers' return shapes, jump tables, statement placement)

A sweep of the remaining RenderWare drafts (92 on main at 11:00 UTC) for the forms #1965 and #1960/#1961 found.

**Jump tables (#1965/#1727):** every draft whose original has a jump table (14 of them: ChangeVideoMode, the three DXT
decompressors, InstWeights, InstV3dMorph, GenerateVertexShader, SkinInstance, Image32GetFromRaster,
Raster24_32LinearSetFromImage, RasterSetFromImage, SubmitNode, RWSetRenderState and MatFXMaterialCopy) already
has the same tables, entry for entry (same pattern of shared targets), and no draft has a table where
the original has a compare chain. Nothing to split there. (`helpers/rw8/jt.py`, `jtall.py`: compare the tables in the
asm with the ones in the compiled object, by relocation.)

**Inlined helpers' return shape:** closer, not matching:
- `RpGeometryStreamRead` (74d190): 236 -> 55 instructions with `RpGeometryDestroy` returning one result local.
- `MatFXMaterialCopy` (810d20): 223 -> 106 with a result local in `RpMatFXMaterialSetBumpMapFrame`.

Tried without a gain (notes at the top of their comments): `RpSkinCreate` (SkinCreate/SkinCreateSkinData result
locals), `WorldCameraSync` (SectorsInFrustumAddSpace/WorldSyncCamera), `_rx_rxRadixExchangeSort` (_msbitpos),
`_rpD3D9GetVertexShader` (the cache search), `TextureDefaultRead` (TextureDefaultNormalRead nested with one result),
`_rwStringStreamFindAndRead` (caller and helpers), `RxLockedPipeUnlock` (TopSort plain static), `_rwTextureOpen`
(RwTexDictionaryCreate), `RwD3D9ChangeVideoMode`/`_rwD3D9CameraClear` (SetRenderTarget, RestoreVideoMemory, FormatDepth
with returns per case: no change, and several break matched neighbours). Statement placement: `RpGeometryCreate`,
`CameraSync` (all neighbour swaps in the inlined view-matrix helper). An automatic probe giving each single-return
callee of every draft a result local (`helpers/rw8/autores.py`) found nothing else worth keeping.

Tools in `/home/owner/.cache/gtasa-pc/helpers/rw8/` (paths point at `.wt/rw8`): `mkl.py` (original listings and a
baseline per draft), `ld.py` (normalised diff of a listing), `inv.py` (switches, tables and same-file callees per
draft), `uv.py` (rw7's, plus `(function start, old, new)` replacements scoped to one function), `calls.py` (the calls
a whole-file variant leaves in a function, through VC6's internal labels), `uvswap.py` (neighbour swaps in one function
scored on another), `autores.py`, `jt.py`/`jtall.py`.

Symptom: 2026-11-12-1243 (a result local in an inlined callee changes what else is inlined).
