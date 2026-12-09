# 2026-11-12: RenderWare's static helpers made static again (fm2)

**Done**
- The SDK's objects have these helpers as statics (`t`), and they were external only because the functions that call
  them out of line were drafts, so VC6 would drop a static copy. The drafts are now compiled in the matching build,
  though not linked, as p2define.c, bameshop.c and palquant.c (#2065) already do, and the helpers are static:
  - #458 bacamera.c: `CameraBuildPerspClipPlanes`, `CameraBuildParallelClipPlanes` (matching),
    `CameraBuildParallelViewMatrix` and `CameraSync`. `RwCameraCreate` reaches the asm's `CameraSync` through a new
    alias row. The `CameraBuildPerspClipPlanes` draft went from 23 to 25 bytes off.
  - #458 p2heap.c: `HeapFreeBlocksNewEntry` (a draft), called from matched code through a new alias row.
  - #822 p2dep.c: the eight helpers that `_rxChaseDependencies`'s draft calls.
  - #756 bageomet.c: `GeometryAnnihilate`, with the `RpGeometryStreamRead` draft compiled.
  - #850 bameshop.c: `_rpTriStripTunnelEdges`, `_rpTriStripPolygonNumStripEdges` and `_rpTriStripTunnelCheckStrips` match
    as statics too, and RpTriStripMeshTunnel's draft is unchanged (0x3a3 bytes against 0x3a0).
- Every matched function in those five files still matches.
- Left: #457's `BMPWriteRow` (rtbmp.c). As a static, VC6 inlines it into `RtBMPImageWrite`, its only caller (matching),
  and the static copy is dropped. `while ((nbyte & 3) != 0)`, a switch on the depth and up to 8 dead stores don't stop
  that. Sixteen extra `RwStreamWrite` calls do, so it's a size limit, but far beyond any natural form.

**Learned**
- A static whose only callers are drafts doesn't need to stay external: compile the drafts in the matching build and
  check the file's matched functions with try-func. A draft static that matched code calls needs an alias row from its
  `__local_src_...` symbol to the asm's label.
