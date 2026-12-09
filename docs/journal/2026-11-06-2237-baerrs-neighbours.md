# 2026-11-06: baerr's neighbours

**Done:** the 36 functions #377 had from other files, each in its own SDK file's source, from Android's `RWMBR/SDK/src`:
`plcore/batkbin.c` (8: five match, three drafts), `babincam.c` (6: three match, three drafts), `babbox.c` (4: three
match, one draft), `plcore/balist.c` (15, all match) and `basync.c` (3: one matches, two drafts). 27 match, 9 are drafts.
`plcore/babinary.h` declares `_rwStreamReadChunkHeader` (Android's, partial), and `bacamera.h` declares `cameraTKList`.

**Learned:**

- Every one of the 36 has the bytes of its SDK object (`batkbin`, `babincam`, `babbox`, `balist`, `basync` in
  `rwcore.lib`), so each draft's difference is the 9044 compiler's: locals in argument slots (`ReadDataChunks`,
  `SkipDataChunks`, `RwCameraStreamRead`, `RwCameraChunkInfoRead`), an epilogue for each return (`WriteDataChunks`,
  `RwCameraStreamWrite`, `RwBBoxContainsPoint`), RwReal copies through the FPU (`RwCameraStreamWrite`), and register
  choices (`FrameSyncHierarchyRecurseNoLTM`, `_rwFrameSyncDirty`).
- PC's source differs from Android's in places: `_rwSListCreate` allocates the list with `rwMEMHINTDUR_EVENT` and its
  elements with `hint | rwMEMHINTFLAG_RESIZABLE`, `_rwSListDestroyEntry` counts `numElementsFilled - entry - 1` down to 0,
  `_rwPluginRegistryReadDataChunks` sets no `ChunkError`, and the error sites use plugin ID 1.
- `--accept` writes bad alias rows for calls to accepted functions with Itanium labels, and a `static` function only a
  draft calls isn't compiled (two symptom files).

**Decided:** `FrameSyncHierarchyRecurse` is external in the matching build (#495); `_rwSListToArray`'s second
`cpNew = NULL` stays (#496). `FrameSyncHierarchy` is `__forceinline` in the draft only, so it needs no issue.

**Next:** the drafts wait on a way to make cl reuse argument slots and keep an epilogue per return.
