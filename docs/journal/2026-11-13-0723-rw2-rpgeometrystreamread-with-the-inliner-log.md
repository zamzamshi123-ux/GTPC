# 2026-11-13: rw2, RpGeometryStreamRead matches, from RpGeometryDestroy's size

Task: the next of rw1's RenderWare drafts that differ in inlining, with the logging VC6's inliner lines (PR #2117).
Claimed `RpGeometryStreamRead` (74d190) on #338.

**Done**
- `RpGeometryStreamRead` (74d190) matches (59 instructions off in rw1's table). It expands `RpGeometryDestroy` at its
  twelve failures; the original has `GeometryAnnihilate` expanded inside the first nine copies and called from the last
  three, ours had eight and four.
- The log: 1848 of budget, `RpGeometryDestroy` 80 and `GeometryAnnihilate` 99, and each copy's own calls looked at with
  the budget left divided by the failures still to come. The ninth copy had 84 for a callee of 99.
- `RpGeometryDestroy` in four forms that all compile to its own bytes: 80, 73, 70 and 68. Only 73 gives nine and three:
  `GeometryAnnihilate(geometry);` with its result unused and one `return TRUE;` at the end. It replaces the form with a
  result local that returned `geometry`.
- `RpGeometryStreamRead`'s copy of `stream` to a local stays (0x554 bytes against 0x540 without it) and is now tagged
  FAKEMATCH #563, the issue its comment already named.

**Learned**
- A middle function's size moves the point where its own callee stops being expanded, in both directions: at 70 and
  68 the last copies have room again, as fewer are left to share the budget (docs/symptoms/2026-11-13-0723-*).

**Next**
- `RpGeometryCreate` (74ca90) is unchanged by this (it doesn't differ in inlining).
- rpmatfx.c's `MatFXMaterialCopy` and `MatFXMaterialStreamRead`, d3d9convrt.c's `_rwD3D9RasterSetFromImage` and
  batextur.c's `TextureDefaultRead` are the other drafts rw1 found differing in inlining: the same reading of the log
  applies. `_rwD3D9RWSetRenderState` (d3d9rendst.c) has its arithmetic in its comment (PR #2169).
