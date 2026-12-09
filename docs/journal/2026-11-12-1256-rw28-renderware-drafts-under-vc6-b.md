# 2026-11-12: RenderWare drafts in src/, world/ and tool/ under VC6 (rw28, b)

**Done**
- `RxLockedPipeAddFragment` (806be0, p2define.c) matches and is accepted, from 443 bytes off, with
  `RxPipelineNode *prevnode = NULL;` at its declaration (Android sets it after va_start). The separate NULL-pipeline
  error arm that rw26 looked for came with it.

**Learned**
- docs/symptoms/2026-11-12-1256-vc6-a-pointer-null-at-its-declaration-keeps-an-argument-in-ebp.md

**Left, tried without a change**
- `_rwFreeListAllocReal` (801c30): `heap[i] |= mask`, `checkEntries` tested as non-zero, the aligned address through
  a heap pointer, a heap local in the allocation tail, checkEntries declared first. The original keeps freeList in
  ebp and reuses its argument slot for checkEntries.
- `RtBMPImageRead` (7cdf60): the original keeps nHeadSize in edi and never stores it; a local for it changes neither
  that nor the 4-byte frame difference.
- `_NodeCreate` (806de0), `RpClumpClone` (749f70), `PlaneSectorStreamRead` (763310), `SortPolygons`,
  `TriStripStripTris`, `MatrixMultiply`, `RwFreeListForAllUsed`, `HeapFreeBlocksNewEntry`, `ImageResampleGetSpan`,
  `FrameSyncHierarchyRecurseNoLTM`: read against their notes; no idea that the notes don't already rule out.
