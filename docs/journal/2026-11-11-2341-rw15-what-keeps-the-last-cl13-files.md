# 2026-11-11: what keeps the last files on config/renderware-cl13.txt

**Done**
- Corrected `docs/symptoms/2026-11-11-2318-vc6-ob1-keeps-calls-the-sdk-objects-keep.md`: `babinwor.c` is no evidence for
  `/Ob1` (its only `/Ob2` failure is a draft, and the SDK inlines a static there), so only `d3d9vertexdeclaration.c` and
  `d3d9vertexbuffer.c` point to it.

**Learned** (each measured with the file's line taken out of the list, under VC6 `/O2 /G5 /Ob2`)
- `d3d9vertexdeclaration.c`, `d3d9vertexbuffer.c`: match whole at `/Ob1` with no change; at `/Ob2`
  `_rpD3D9FindFormatV2d` inlines `_rpD3D9GetMinMaxValuesV2d` and `D3D9DynamicVertexBufferManagerCreate` is inlined away.
  Needs a per-file flag in `tools/build.py`.
- `baclump.c`: `DestroyClumpLight`, `DestroyClumpCamera` and `CountLight` are static, and in the SDK's object only
  drafts call them out of line (`RpClumpClone`, `RpClumpStreamRead`, `RpClumpStreamWrite`). The VC6 draft build of
  `RpClumpStreamRead` keeps calls to the first two, so compiling that draft in the matching build would bring them back;
  `RpClumpStreamWrite`'s draft (already compiled) inlines `CountLight` where the original calls
  `RpClumpForAllLights(clump, CountLight, ...)`, and nothing else calls it. 10 drafts of the file match under VC6.
- `d3d9device.c`: `D3D9ClearCacheShaders`, `D3D9ClearCacheMatrix` and `D3D9CalculateMaxMultisamplingLevels` are only
  called out of line by `D3D9System`, a draft VC6 inlines all three into.
- `baframe.c`: `_rwFrameInternalDeInit` (FAKEMATCH #1752) is inlined into `RwFrameDestroy` and `RwFrameDeInit` and also
  emitted in the SDK's object. VC6 doesn't emit an external `__forceinline` or `__inline` function whose calls all
  inline, and doesn't inline it as a plain function; Android's `RwFrameRemoveChild` call in place of the macro isn't
  inlined either (it's defined later).
- `rpskin.c`, `d3d9convrt.c`, `babinwor.c`: every matched function matches under VC6. What fails is a draft row whose
  static VC6 inlines into all its callers: `SkinFindNumUsedBones` (the SDK's `SkinGeometryRead` calls it three times,
  our draft twice), `D3D9Raster24_32LinearSetFromImage`, `WorldSectorStreamGetSizeActual`. They come off once those
  drafts' callers keep the call, or if the maintainer drops the three draft rows.
