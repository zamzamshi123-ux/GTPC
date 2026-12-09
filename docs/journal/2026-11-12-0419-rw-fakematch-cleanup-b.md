# 2026-11-12: RenderWare FAKEMATCH workarounds under VC6 (cleanup b)

**Done**
- #475 (p2define.c): `ReallocAndFixupSuperBlock`, `PipelineTopSort`, `_NodeCreate` and `_NodeClone` are static, with the
  file's drafts compiled in the matching build, and the header's declarations of them are gone.
- #527 (rpskin.c): `SkinAtomicSetup` and `SkinAtomicAttachBestPipeForAttachedPlugins` are plain statics; VC6 inlines them
  into their three callers on its own.
- #774 (baclump.c): `_rpClumpCameraExtOffset` and `_rpClumpLightExtOffset` are static.
- #794 (baimage.c): `ImageGetScratchMem` (and `ImagePathForAllFullNames`) static, with `ImagePathForAllFullNames`' draft
  compiled.
- #457: static `D3D9MatrixInvertOrthoNormalized` (at its address's place), `MatrixQueryRotateDegenerateUnitAxis`,
  `MatrixInvertGeneric`, `MatrixOrthoNormalize`, `BMPImageSetSpan`, `D3D9SelectConvertFn`,
  `D3D9Image32GetFromD3D9Raster`, `GeometryListDeinitialize` (and `ClumpAtomicStreamRead`).
- #850: eleven of bameshop.c's fourteen helpers are static; #563: `RwRasterLockPalette` takes `lockMode` directly, and
  `_rpD3D9VertexDeclarationInstColor` writes through a `RwUInt32 *dst` instead of a copy of `mem`; #1032:
  `_rwD3D9LightDirectionalEnable` is `__inline` after its caller instead of `__forceinline` ahead of it; #1893:
  `TextureDefaultMipmapRead` static.
- #443, #497 and #737 had no workaround left on main.

**Learned**
- docs/symptoms/2026-11-12-0419-vc6-inlines-an-inline-function-defined-after-its-caller.md
- docs/symptoms/2026-11-11-2338-vc6-drops-a-static-whose-only-out-of-line-caller-is-a-draft.md (extended)

**Left** (notes in the code)
- #457 `BMPWriteRow`; #563 the InstIndices copies (stepping `mem` is 44 instructions off); #850 the three tunnel
  helpers; #967 the five setters; #1032 the `__inline` and LightsEnable's do-while (a for is 7 bytes off), and
  `D3D9VertexElementSortCB` (its user is still asm); #459, #821, #1772, #1852, #1867, #1876, #1893's store order: the
  natural forms still differ under VC6. d3d9device.c (#1755) was left alone.
