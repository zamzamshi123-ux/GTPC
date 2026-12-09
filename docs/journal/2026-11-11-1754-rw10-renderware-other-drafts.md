# rw10: the RenderWare drafts outside the 9044 families, first pass

Worked from rw9's list in 2026-11-11-1712-rw9-renderware-drafts-sorted.md (#1756): the "inlining", "structure" and
"load order / registers" groups.

## Matched

- `RtAnimInterpolatorCreateSubInterpolator` (`7cdcb0`, rtanim.c, #354): cl inlined `RtAnimInterpolatorCreate`, which
  the original calls. `#pragma auto_inline(off)` round Create, as badevice.c does for `_rwDeviceSystemRequest` (#501):
  FAKEMATCH #1771. `RtAnimAnimationMakeDelta` now calls it too but stays a draft for its frame and loop.
- `_rwCPUHave3DNow` (`80dd00`, cpuext.c, #380): the test of bit 31 needed a signed and
  (2026-11-11-1754-a-test-of-bit-31-is-a-shift-unless-the-and-is-signed), FAKEMATCH #1772.

## Changed, still drafts

- `RpGeometryUnlock` (`74c800`) and `RpWorldUnlock` (`74f210`): `_rpMeshOptimise`'s flag argument is now a call in each
  arm (2026-11-11-1720), which gives the original's `push 1` / `jmp` / `push reg`. Both still differ in their register
  allocation, and the byte counts went up (442 to 448, 624 to 666), as cl has no zero register there to push.

## What the groups turned out to be

- **Inlining:** at `/d2inlS300` none of the 48 matched (rw9 had found two). Most need their callee inlined *and* then
  differ as the callee does: `DestroyClumpAtomic` and `ClumpTidyDestroyAtomic` with `RpAtomicDestroy` and
  `RpAtomicSetGeometry` `__forceinline` come out as RpAtomicDestroy's own draft, the sunk `push edi`;
  `RtAnimAnimationWrite` with `RtAnimAnimationStreamWrite` inlined is the dead-argument-slot family; `RwStreamOpen`
  is #438's. `RpTriStripMeshTunnel` inlines `_rpTriStripTunnelEdges` at one call site and calls it at two others, as
  the 9044 compiler's weights fell, so neither keyword fits. A few go the other way, cl inlining what the original
  calls: `RtAnimInterpolatorCreate` was one (above).
- **Load order / registers:** the closest are one family. The 9044 compiler loads a pointer or size argument into
  eax and takes the value it needs with `lea ecx, [eax + k]`, where cl loads it straight into ecx and adds:
  `_rwResHeapAlloc`, `StalacTiteAlloc`, `StalacMiteAlloc`, `_rwD3D9ConvertToTriList`,
  `_rpUVAnimCreateConsistantMatrices`, `RwCameraFrustumTestSphere`, `RwD3D9CameraIsBBoxFullyInsideFrustum` (2 to 3
  bytes each), and more whose comments say so (baworobj.c, baworld.c, baclump.c, p2heap.c, d3d9vertexdeclaration.c).
  A copy of the argument, initialisers and the statement order didn't change it in RwCameraFrustumTestSphere.
- `_TraceClusterScopes` (6 bytes): Android's form of the inlined `_ScopeTraceMerge` and the head pointer copied
  between the walks were both further off.

## Left for later

- `RwD3D9ChangeMultiSamplingLevels` (`7f8a90`): rw9's lead stands. The fix is outside src/ (config/link.txt,
  config/functions.csv), so it's in the report.
- The lea family above: worth one agent's time as a group, since a lever would close many drafts.
