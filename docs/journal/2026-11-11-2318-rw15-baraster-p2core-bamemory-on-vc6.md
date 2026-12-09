# 2026-11-11: baraster.c, p2core.c and bamemory.c built with VC6

**Done**
- Took `baraster.c`, `p2core.c` and `bamemory.c` off `config/renderware-cl13.txt`: each was one function from matching
  everything under VC6 (#1832).
- `RwRasterCreate` (7fb230) and `_rxPipelineOpen` (804fe0): VC6 gave the early `return NULL` / `return FALSE` its own
  epilogue. Nested on success with one `return` at the end, both match
  (`docs/symptoms/2026-11-11-2318-vc6-gives-an-early-null-return-its-own-epilogue.md`).
- `_rwMemoryClose` (8020f0): Android's forms match under VC6. `_masterFreeListPtr` is `static` again (alias renamed), and
  no function in `bamemory.c` is `__forceinline`. Items 1 and 3 of FAKEMATCH #497 are gone; item 2 (`FreeListCreate`
  external) stays, as it's a draft.

**Learned**
- `d3d9vertexdeclaration.c`, `d3d9vertexbuffer.c` and `babinwor.c` match whole under VC6 at `/Ob1` with no source
  change, and not at `/Ob2`. Other files get worse at `/Ob1`, so it would be a per-file flag
  (`docs/symptoms/2026-11-11-2318-vc6-ob1-keeps-calls-the-sdk-objects-keep.md`).
- `__forceinline` and `__inline` external functions aren't emitted by VC6 when every call is inlined, where cl 13 kept
  the copy: `_rwFrameInternalDeInit` (baframe.c, #1752) loses its own body that way, and as a plain function VC6
  doesn't inline it into `RwFrameDestroy` and `RwFrameDeInit`, which the SDK's `baframe.obj` does.
- The SDK's objects emit a file static's body where it's first called out of line, not where it's defined:
  `DestroyClumpLight` and `DestroyClumpCamera` after `RpClumpClone`, `CountLight` after `RpClumpStreamWrite`,
  `GeometryAnnihilate` after `RpGeometryStreamRead`. In each case the only out-of-line calls are in drafts, so the
  helpers come out once those drafts do.

**Next**
- The remaining 12 files of the list, starting with baclump.c (its helpers need `RpClumpStreamWrite`, `RpClumpClone` or
  `RpClumpStreamRead` to keep the original's calls).
