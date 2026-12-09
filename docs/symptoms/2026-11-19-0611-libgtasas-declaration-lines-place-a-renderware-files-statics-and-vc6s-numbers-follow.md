# libGTASA's declaration lines place a RenderWare file's statics, and VC6's symbol numbers follow them

Family: locals

**Symptom:** a RenderWare function matches only with some of its file's globals declared in a chosen place, or with a pad
of unused `extern`s, for their symbol numbers, and nothing says where the original declared them.

**Try:** read the file-scope variables' `DW_AT_decl_line` in libGTASA's DWARF (its RWMBR build has them for the
platform-independent RW files: world/, src/, plcore and the plugins' shared code) and declare them in that order.

- batextur.c (#3396, closes #2045): libGTASA has `_rwTextureClose` at 3341, `_rwTextureFreeListBlockSize`,
  `_rwTextureFreeListPreallocBlocks` and `_rwTextureFreeList` at 3429-3431, `RwTextureSetFreeListCreateParams` at 3448,
  the dictionary's three at 3459-3461, `RwTexDictionarySetFreeListCreateParams` at 3478 and `_rwTextureOpen` at 3497,
  the exe's order for those functions too. Each pair of parameters and its free list declared just ahead of its setter,
  between `_rwTextureClose` and `_rwTextureOpen`, and `_rwTextureOpen` (7f3ea0) matches with no tag; the tag had put the
  two free lists ahead of `_rwTextureOpen` with the parameters at the top of the file.
- baclump.c (#3402, #2663): libGTASA declares `atomicTKList` (183), `clumpTKList` (191), the camera and light extension
  offsets (199-200) and `clumpModule` (202) ahead of the rights' `lastSeenRightsPluginId`/`lastSeenExtraData` (254-255).
  Ours had the rights' statics and functions first, and five `extern RwInt32 _rpClumpPadN;` ahead of
  `DestroyClumpCamera`. With the registries, the offsets and the module moved to the top in that order, RpClumpClone
  (749f70) matches with no pad: declaring globals earlier, at their DWARF place, raises the gap the pad raised. The
  DWARF's whole layout isn't always enough: with the free lists beside their setters (1662-1694) RpClumpClone needs 3
  declarations more, so they stay at the top under a narrower tag.

What doesn't carry over:
- The SDK object doesn't give placement: rpworld.lib's baclump.obj lists its initialised statics up front in reverse
  source order wherever they're declared, and batextur.obj lists its free lists up front though they sit by their
  setters.
- Move declarations, not functions: baclump in libGTASA's whole function order changed VC6's inlining (RpClumpClone
  0x279 bytes against 0x250), as VC6 inlines by definition order
  ([11-18-0435](2026-11-18-0435-an-sdk-objects-function-order-shows-the-files-definition-order.md)).
- In cl 13 game files the same moves didn't replace unused-local pads (#3402): train.cpp's track globals in the DWARF's
  order still need #2101's 20 locals, Planes' constants moved just ahead of `CPlane::PreRender` (909-921) still need
  #2371's 10, and `gArse1`/`gOldArse`/`gArse2` (332-334) ahead of `KillPedWithCar` or at the top don't replace #2518's
  local. That fits the locals count being the function's own, not the file's numbering
  ([11-13-0308](2026-11-13-0308-the-locals-count-is-the-functions-own-including-inlined-copies.md)).
