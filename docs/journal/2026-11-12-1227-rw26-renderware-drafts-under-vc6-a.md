# 2026-11-12: RenderWare drafts in src/, world/ and tool/ under VC6 (rw26, a)

Started from rw24's two levers (a cl-13 `__forceinline` helper made plain static; a size local VC6 pushes once) on the
drafts in my directories that still had a forced helper or a written-out macro, then measured every free draft there
and took the ones whose call counts differed from the SDK object's.

**Done**
- `RpGeometrySortByMaterial` (75dae0, world/pipe/p2/bapipew.c) matches and is accepted, from 1635 bytes off: the prelit
  pointers cleared at their declaration, the flag tests written against the flag, `RpGeometryLock(RpGeometryCreate(...),
  rpGEOMETRYLOCKALL)` nested, and the unlock's success return first so its failure shares the first failure's
  RpGeometryDestroy (three copies, as the SDK's object, not four).
- `RpTriStripMeshTunnel` (75b780, bameshop.c): 0x3a5 to 0x3a3 bytes with the loop's test as `!(coeff < minCoeff)`.
- `RpWorldUnlock` (74f210, baworld.c): its helper is a plain static as in Android; VC6 inlines it by itself and gives
  the same bytes, so the `__forceinline` was only cl 13's.

**Learned**
- docs/symptoms/2026-11-12-1227-vc6-a-constant-argument-pushed-ahead-of-a-calls-arguments-is-a-nested-call.md
- docs/symptoms/2026-11-12-1227-vc6-not-less-than-is-test-ah-5-greater-or-equal-is-and-eax-100h.md

**Left**
- `RpClumpClone` (749f70): still 4 bytes (the two reloads where the atomic loop's exits join). Android's `break` in
  RpClumpForAllAtomics leaves it unchanged and unmatches RpClumpForAllAtomics itself (15 bytes).
- `RpTriStripMeshTunnel`: one of `_rpTriStripTunnelValid`'s arm `_rpTriStripTunnelEdges` calls still inlined, and the
  zero in ebp. An edge local in Edges, returns in each arm of Valid and coeff set before pow change nothing.
- `BuildMeshGenerateExhaustiveTriStrip` (75a960): the original copies trisUsed into its own slot at the else arm's top
  (Android's unused startTrisUsed) and computes the trial score as `(F + start + 1 - start) * 2 - stripLen`; the forms
  tried either fold the subtraction or grow the frame (noted in its comment).
- `RpWorldUnlock`, `RpGeometryUnlock` (74c800): registers and the frame (a zero register VC6 keeps that the original
  doesn't, world spilled).
- `RtBMPImageRead` (7cdf60): a 0x458 frame against 0x454 (a 4-byte hole at 0x18 in ours), and the NOMEM error doesn't
  share the invalid-format error's RwImageDestroy/RwStreamClose tail because VC6 pushes the known-null scanLineBuf
  register as RwStreamClose's NULL there.
- `RxLockedPipeAddFragment` (806be0): the null-pipeline error has its own RwErrorSet and epilogue in the original
  (lea before the errorCode store), where VC6 merges it with the unlocked one; `return NULL` in that arm or an early
  null test (which moves it to the top) don't give it. `_NodeCreate`, `HeapFreeBlocksNewEntry`, `SortPolygons`,
  `TriStripStripTris`, `CameraBuildPerspClipPlanes`, `CameraBuildParallelViewMatrix`, `_rpWorldPipelineOpen`:
  registers or x87 order only, already searched; a static HeapFreeBlocksNewEntry changes nothing.
