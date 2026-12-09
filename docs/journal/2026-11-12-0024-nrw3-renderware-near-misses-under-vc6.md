# 2026-11-12: RenderWare near misses under VC6 (nrw3)

**Done**
- Took the 0.80-0.95 RenderWare drafts of the second half of that tier, skipping those rw14 accepted in #1839, and
  matched 16 under VC6 (#1832). Six matched unchanged and only came out of `#ifdef NONMATCHING`:
  `RpUVAnimKeyFrameStreamWrite` (7cc920), `RxPipelineLock` (806990), `_rpSkinGeometryNativeWrite` (7c8840), `RwEngineStart`
  (7f2e70), `RwEngineClose` (7f2f00), `RwBBoxContainsPoint` (8090e0). `RwStreamWriteReal` (7ed3d0) loops while
  `numBytes != 0`.
- With source changes: `_rpReadMaterialRights` (74d7d0), `RpGeometryIsCorrectlySorted` (75d9d0), `RtQuatQueryRotate`
  (7eba80) and `WorldAtomicSync` (7507e0) by their returns; `RwCameraStreamWrite` (808d00) and `RwMatrixRotate` (7f1fd0)
  by the SDK's macros; `_rpD3D9SkinVertexShaderBeginCallBack` (7cb190) and `RwTexDictionaryStreamRead` (804c30) by a
  statement's place; `_rpMatFXD3D9VertexShaderAtomicBumpMapRender` (8172f0) by setting the pixel shader in each branch.
- `RwMatrixQueryRotate` (7f2720) matches in the NONMATCHING build, so stays a draft until `MatrixInvertGeneric` is
  compiled. `RwMatrixScale` (7f22c0) is 12 bytes off (was 40), `RwTextureCreate` (7f37c0) 4 (was 11).

**Learned**
- docs/symptoms/2026-11-12-0024-*: VC6 follows the SDK macros' brackets; folds `x / c` into the reciprocal at full
  precision; merges a cached-state setter written in each branch; can need a called draft's definition above the caller;
  and places loads by a statement's place. The early-return file (2318) has four more cases.
- `SortVertsByMaterialCB` (75e230) matches under VC6 but is a static whose only caller is a draft
  (`RpGeometrySortByMaterial`), so it isn't emitted in the matching build and can't be accepted yet.

**Left**
- `LockPipelineExpandData` (8065e0): 7 base/index operand swaps, no bracket form moves them.
- `RwMatrixScale`'s `rwCOMBINEPOSTCONCAT` (four products' operand order), `RwTextureCreate` (one store's place),
  `RpHAnimHierarchyUpdateMatrices` (VC6 keeps `needHierarchyLTM`, 65 instructions), `_rwD3D9DecompressDXT5` (registers
  of the inlined colour block code, as in DXT1/DXT3).
- Released to rw16 with notes: `_rxD3D9Instance` and its helper (D3D9pipe.c), `_rpWorldSectorNativeRead` (native.c).
- The cl 13 files' drafts on this list (rpskin.c, babinwor.c, baclump.c, d3d9device.c and the other d3d9 files) need their
  file moved to VC6 first, which rw15 and others are doing.
