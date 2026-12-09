# baclump's atomic stream functions

## Done

- `RpAtomicStreamWrite` (74a850) and `RpAtomicStreamRead` (74b030) match in `src/RenderWare/world/baclump.c`, with
  Android's `rpGeometryList` and `RpClumpStreamWriteStatus`.
- `_rpClumpChunkInfoRead` (74bd40) and `ClumpAtomicStreamWrite` (74a880) are drafts.

## Learned

- PC's `_rpClumpChunkInfoRead` always reads the three counts, with no version test or `RwMemNative32`.
- `ClumpAtomicStreamWrite` is static in the SDK's object, but as a static cl passes its arguments in registers, so the
  draft is external; that gives the original's prologue.
- `RpClumpStreamGetSize` inlines the geometry list's size and deinitialisation and the three `ForAll` loops with their
  callbacks, so `ClumpLightAddSize`, `ClumpCameraAddSize`, `ClumpAtomicAddSize`, `CountLight` and the light and camera
  stream writers are only referred to by `RpClumpStreamWrite` (still in asm). As statics they wouldn't be emitted in the
  matching build until it's written.

## Next

- `RpClumpStreamWrite`, `RpClumpStreamRead`, `RpClumpStreamGetSize`, `ClumpAtomicStreamRead`, `RpClumpClone` and
  `RpClumpCreateSpace` are still in asm.
