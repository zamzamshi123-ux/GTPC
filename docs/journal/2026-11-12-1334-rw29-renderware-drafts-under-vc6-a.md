# 2026-11-12: RenderWare drafts in src/, world/ and tool/ under VC6 (rw29, a)

Swept the 35 drafts under src/RenderWare/src, world and tool for rw28's two levers (a zero or NULL that belongs at
its declaration, and a list append at the search index), comparing where the original and VC6 zero registers and
stack slots.

**Closer (still drafts)**
- `_NodeCreate` (806de0, p2define.c): 228 to 132 bytes, with `RwBool result = TRUE;` at its declaration and
  Android's early `if (!result) return FALSE;`. The registers are the original's; only the shared epilogue is left.
- `RxLockedPipeUnlock` (805f40, p2define.c): 1287 to 886 bytes. `totalOutputs = 0` at its declaration (the
  original's early zero store), and in CalcUnlockPersistentMemSize (inlined) the private data size added under a
  test and the packet added with no `numClusters != 0` test, as the binary has them (Android has the reverse of
  both). What's left is the frame: VC6 gives the inlined RwErrors slots of their own.

**Learned**
- docs/symptoms/2026-11-12-1334-vc6-a-zero-stored-ahead-of-the-first-test-and-a-flag-set-true-at-its-declaration.md

**Left, tried without a change**
- `_rwFreeListAllocReal` (801c30): heapEntries and link initialised at their declarations.
- `_rpWorldPipelineOpen` (75e310): the original keeps the zero it stores in esi through the three create calls and
  compares their results with it; three returns of FALSE, `== FALSE` tests: no change.
- `TriStripStripTris` (759790): bestOffset = 0 first; bestOffset and currentAttempt as loop-body declarations with
  initialisers, in either order: byte-identical. The original stores bestOffset's 0 at the loop's top in both arms.
- `WorldCameraSync` (750480): position = 0 at its declaration (first or after nStack), and the frustum sector
  stored at the index with the count on its own line: byte-identical.
- `RtBMPImageRead`, `RpClumpClone`, `PlaneSectorStreamRead`, `SortPolygons`, `MatrixMultiply`,
  `RwFreeListForAllUsed`, `HeapFreeBlocksNewEntry`, `ImageResampleGetSpan`, `FrameSyncHierarchyRecurseNoLTM`,
  `_rxChaseDependencies`, `RpTriStripMeshTunnel`, `_rwStringStreamFindAndRead`: read against the levers. Their
  differences are a load order, x87 order, block layout, an inlining choice or a frame hole, with no zero the source
  could set earlier.
