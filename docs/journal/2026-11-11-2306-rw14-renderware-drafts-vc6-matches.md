# 2026-11-11: RenderWare drafts that VC6 matches unchanged (rw14)

**Done**
- Of the 100 drafts in VC6-built files that the measurement before #1832 had matching under VC6 as they were, 99 still
  did with `--flags /DNONMATCHING` on current main. 94 are accepted: their `#ifdef NONMATCHING` is gone (a block shared
  with other drafts is split, the rest staying wrapped), and the comments that only said how cl 13 differed with them.
  A few needed the matching build to have what only their drafts had before: `FrameListStreamGetSizeActual` (babinfrm.c)
  and `rxPacketCrossPipelineAlignClusters` (p2altmdl.c), helpers the original always inlines; `HeapGrow` (p2heap.c),
  plain `static` now, `__forceinline` in the non-matching build only so `RxHeapRealloc`'s draft links;
  `<string.h>` and `<windows.h>` in cpuext.c; `QuatFromPositiveDiagMatrix` and `QuatRotate` (rtquat.c).
- FAKEMATCH forms that VC6 doesn't need, taken back to Android's or the SDK's: `static` for `ChunkIsComplex` (#458),
  `HeapSuperBlockReset` and `HeapAllocFrom` (#458), `splitBlock` (#821), the rtquat `QuatFrom*DiagDomMatrix`, rtpng's
  `PNGWrite` and `PNGFlush`; external `_rtDictSchemaInitDict` (#685) and `_rpWorldUnregisterWorld` (#443); no
  `auto_inline(off)` for `RtAnimInterpolatorCreate` (#1771) or `_rwDeviceSystemRequest` (#501); no `__forceinline` on
  `CorePluginAttach` (#501); `RpHAnimHierarchyDestroy` (#805) plain and at its address; `LeafAddPixel` takes `color`
  without the copy (#563).
- New FAKEMATCH #1838: `PipelineCalcNumUniqueClusters` sets `lastAddress` at the top of its loop, where Android sets it
  at the bottom.

**Learned**
- In every case tried, VC6 kept a static's arguments on the stack and left out of line the functions cl 13 had to be
  stopped from inlining, so "static in the SDK, external here" and `auto_inline(off)` FAKEMATCHes made for cl 13 are
  worth retrying
  (docs/symptoms/2026-11-11-2306-vc6-leaves-statics-and-inlining-alone.md). Some still hold under VC6:
  `_rwD3D9LightDirectionalEnable`'s `__forceinline` (#1032), resmem's `~flags` tests (#821), and anything only drafts call.
- `try-func.py <file>` compiles rows recorded as drafts with NONMATCHING, so it can't say whether a draft matches in the
  matching build (docs/symptoms/2026-11-11-2306-a-files-listing-compiles-its-drafts-with-nonmatching.md).

**Left**
- `RwImageCreateResample` (80cd10) differs under VC6 now, against the measurement.
- `ImageStraightCopy` (803790), `ApplyEnvMapTextureMatrix` (814270) and `_rpUVAnimCreateConsistantMatrices` (7cbd80):
  static in the SDK, and the matching build doesn't emit them, as their callers there are drafts or have them inlined.
- `_rwFrameSyncDirty` (809550): matches only with `FrameSyncHierarchyRecurseNoLTM`'s draft compiled as a static; with
  that one declared external it differs (0x166 bytes against 0x1b0).
- `RpTriStripDefaultCost` (75b500): needs bameshop's `_rpTriStripPolygonShared*` drafts compiled, in the block that
  nrw1 is working in.
- The drafts VC6 brings within 8 bytes were all claimed by the near-miss agents (nrw1 to nrw4) before I got to them.
