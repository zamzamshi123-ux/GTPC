# baclump's stream helpers, and the drafts that save registers on entry

## Done

- Matching in `src/RenderWare/world/baclump.c`: `CountLight` (74ae40), `GeometryListDeinitialize` (74ae50, labelled
  `GeometryArrayDestroy`), `ClumpLightAddSize`, `ClumpCameraAddSize`, `ClumpAtomicAddSize` (74afa0-74b000) and
  `ClumpCameraStreamWrite` (74af20).
- Drafts: `RpClumpCreateSpace`, `RpClumpStreamGetSize`, `GeometryListInitialize`, `RpClumpStreamWrite`,
  `ClumpLightStreamWrite`, `ClumpAtomicStreamRead`, `RpClumpStreamRead` and `RpClumpClone`.
- `RpClumpGetNum*` are now Android's `RpClumpForAll*` with the `Count*` callbacks, which is what the original inlines;
  they and the `RpClumpForAll*` drafts are compiled outside `#ifdef NONMATCHING` so `CountLight` is emitted.

## Learned

- The PC size callbacks add to `*size` twice, around the call (`*size += 12 + 4; *size += RpLightStreamGetSize(light) +
  12;`), which shows as a store before the call; Android sums it in one expression.
- `CountAtomic` and `CountCamera` have no copy of their own in the game: the linker folded them into `CountLight`.
- `ClumpLightStreamWrite` has the original's bytes but can't be accepted: its call goes to `RpLightStreamWrite`, a draft
  whose asm label is `RwLightStreamWrite`, and the name check only trusts recorded names of matching functions.
- `RpClumpStreamGetSize` is the cleanest case of the drafts that push registers on entry: everything but the prologue
  matches. No flag or source shape gave both the entry pushes and an epilogue per return
  (`docs/symptoms/2026-11-11-1048-cl-sinks-pushes-past-a-straight-early-return.md`).

## Next

- `RpLightStreamWrite` (balight, #345) matching would let `ClumpLightStreamWrite` be accepted as it is.
- `RpClumpStreamRead` and `ClumpAtomicStreamRead` are Android's code, barely compared.
