# 2026-11-12: d3d9device.c's drafts under VC6 (rw22)

**Done**
- Seven drafts match and are accepted:
  - `RwD3D9SetTransform` (7fa390), `RwD3D9SetTransformWorld` (7fa520) and `RwD3D9CreateVertexDeclaration` (7faa30):
    their `memcmp`s are one inlined static helper, `D3D9MemoryEqual` (a placeholder name), that compares dwords with
    a counter. `RwD3D9SetTransformWorld` also returns from each arm, with the identity arm as `else if
    (!LastWorldMatrixUsedIdentity)` and the function's `return TRUE` at the end; `RwD3D9CreateVertexDeclaration` tests
    `n >= NumVertexDeclarations` with the new declaration's arm first.
  - `RwD3D9SetLight` (7fa660): the growing arm first, and the cache test as an empty arm with the `return TRUE` in an
    else (FAKEMATCH #1915, new).
  - `_rwD3D9RasterShowRaster` (7f99b0): both vsync arms set a `reset` flag, and one `if (reset)` releases, resets and
    restores.
  - `D3D9SetPresentParameters` (7f6cb0): the refresh rate as an if/else of two stores, the nonmaskable quality
    clamped in a local before the stores, and `static` again as in the SDK's object (its FAKEMATCH #457 tag goes:
    VC6 keeps the stack convention). `D3D9System` and `RwD3D9ChangeMultiSamplingLevels` still call it.
  - `RwD3D9CameraIsSphereFullyInsideFrustum` (7fad30): `frustumPlane` declared first.
- `RwD3D9ChangeVideoMode` (7f8640) from 199 bytes off to 13: a `result` flag for the way back to the old mode, and both
  `SetWindowPos` calls pass `rect.bottom` as y, as the original does (SWP_NOMOVE ignores it).

**Learned**
- docs/symptoms/2026-11-12-0320-vc6-a-dword-compare-loop-is-an-inlined-helper-not-memcmp.md
- docs/symptoms/2026-11-12-0320-vc6-one-copy-of-a-tail-two-arms-share-is-a-flag-tested-after-them.md
- docs/symptoms/2026-11-12-0320-vc6-a-clamped-value-in-a-local-and-the-first-local-frees-its-arguments-slot.md

**Left**
- `RwD3D9ChangeVideoMode`: the original clears edi before testing the first Reset (`xor edi, edi` / `cmp eax, edi`),
  VC6 tests eax and clears edi after; where `result` is set, `hr` in a local and the restore's result in `result`
  didn't move it.
- `_rwD3D9SetStreams` (7fa090): the original walks `LastVertexStreamUsed` with one pointer and the streams with another
  plus their difference, and keeps a 0 in ecx; Android-free forms tried: `RwD3D9SetStreamSource` inlined in each arm
  (0 then lives in a register all function long), `if (!useOffsets)`, pointers to the entries. Unchanged.
