# 2026-11-12: RenderWare near misses under VC6 (nrw2)

**Done**
- From the second half of the 0.80-0.95 tier (rw2.txt), with VC6 (#1832): eight drafts matched unchanged and were
  accepted with their stale cl 13 notes removed (RpLightStreamWrite, RwIm3DSetRenderPipeline,
  RpUVAnimKeyFrameStreamRead, RpMaterialSetUVAnim, writeNativeTexture, WorldOpen, RpWorldForAllLights,
  WorldObjectOpen); eight more matched with a change (_rpMaterialChunkInfoRead, UVAnimWrite,
  _rwD3D9SkinPrepareMatrixTransposed, RwMatrixTranslate, HAnimRead, UVAnimRead and, through it,
  _rpUVAnimCreateConsistantMatrices; FreeListCreate and RxPipelineNodeForAllConnectedOutputs once their files moved to
  VC6). FreeListCreate is static again (#497's register-convention reason is cl 13's).
- `_rwD3D9DecompressDXT3` from 27 to 6 bytes.

**Learned**
- Symptoms 2026-11-12-0022-*: if/else arms in the original's order, grouped sums and RwV3dAddMacro, for-statement
  increments.
- `GeometryStreamGetSizeActual` matches by itself, but in the matching build VC6 inlines it into
  `RpGeometryStreamGetSize`, also with its definition moved below the caller, so it stays a draft.
- Under VC6 Android's `return NULL` for the second read matches `_rpReadWorldRights` (761d60) and `_rpReadAtomicRights`
  (749120), where the drafts' `s = NULL` is 2 bytes off; their files (babinwor.c, baclump.c) are still on
  config/renderware-cl13.txt.
- `_rpGeometryNativeWrite` (7637f0) matches with Android's for loop and the index-buffer block as one failure test
  (`written = NULL; if (indices) { written = RwStreamWrite(...); Unlock(...); } if (written == NULL) return NULL;`); left
  to rw16, who had claimed it (note on #348).

**Left** (comments updated): SortPolygons, RtAnimInterpolatorSubAnimTime, WorldLightSync (registers and frame);
ImagePathForAllFullNames (one lea against an add, now rw16's).
