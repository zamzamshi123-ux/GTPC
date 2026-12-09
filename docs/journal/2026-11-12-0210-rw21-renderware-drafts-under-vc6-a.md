# 2026-11-12: RenderWare drafts under VC6, first batch (rw21)

**Done**
- Measured the 86 drafts under src/RenderWare/src/, world/ and tool/ with `/DNONMATCHING` by address and took the free
  ones not left with a "no form found" note.
- batextur.c: `TextureDefaultMipmapRead` (7f4ae0) and `TextureRasterDefaultBuildMipmaps` (7f5140) match. The mipmap
  read tests `rasterFlags & rwRASTERFORMATAUTOMIPMAP` with that arm first, both cleanup loops are
  `while (--mipLevel >= 0)`, and the mipmap read inlines `RwTextureCreate`, whose body is now compiled in the matching
  build (its row stays zsrv's draft) in Android's order with `refCount` set one statement earlier (FAKEMATCH #1893,
  which also covers the mipmap read staying external while `TextureDefaultRead` is a draft).
  `TextureRasterDefaultBuildMipmaps` is static again, as in the SDK.
- batkreg.c: `_rwPluginRegistryAddPlugin` (8084a0) matches with the rest of the function nested in
  `if (toolkitRegEntries)`, so its first `return -1` is the one at the end, shared with the later ones. The three
  `PluginDefault*` callbacks are plain statics again, as in Android and the SDK.

**Learned**
- docs/symptoms/2026-11-12-0208-vc6-a-cleanup-loop-that-decrements-first-is-a-pre-decrement-test.md
- docs/symptoms/2026-11-12-0209-vc6-an-inlined-copy-can-decide-a-store-order-the-standalone-doesnt.md

**Left**
- `TextureDefaultRead` (7f40f0): Android's form, with `TextureDefaultNormalRead` an inlined static, now has the
  original's frame, but the original calls `RwTextureSetMaskName` for `""` where VC6 inlines both (VC6's per-caller
  inlining limit, as in docs/symptoms/2026-11-12-0119-*), keeps its zero in esi and the image only in memory.
- `_rwStringStreamFindAndRead` (80a510): Android's readers give the original's size, but the frame is a slot short
  (the original gives the bad version's error structure its own slot) and the error block is placed last.
- `_rwFreeListAllocReal` (801c30) and `_rxChaseDependencies` (80f0d0): registers throughout; the drafts' comments say
  what was tried.
