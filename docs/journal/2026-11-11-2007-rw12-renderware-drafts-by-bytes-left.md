# rw12: RenderWare drafts from the smallest difference up, and a lever for pointer-or-NULL returns

Worked up rw11's list (2026-11-11-1938) from the smallest difference, reading each draft's whole diff.

## Matched

- `AnimOpen` (`7cccd0`, rtanim.c), `RwEngineGetSubSystemInfo` (`7f2c30`) and `RwEngineGetVideoModeInfo` (`7f2cf0`,
  badevice.c): a pointer argument returned, or NULL when a test fails. cl 13 made Android's
  `if (!ok) return NULL; return arg;` branchless; `if (!ok) arg = NULL; return arg;`, the form the SDK's `HAnimOpen` and
  `UVAnimOpen` already have, gives the original's test and jump. FAKEMATCH #1811, as Android's own source for these
  three returns NULL. Written up in
  [2026-11-11-2007](../decompiling.md#conditions-switches-and-branch-layout-flow).

## Changed, still a draft

- `_rpD3D9RemoveDynamicGeometry` (`74e9e0`, wrldpipe.c), 12 bytes to 7: with the list head in a local, cl gets the
  original's registers (head in edx, geometry in esi). What's left is the `push esi` that cl sinks past the head's
  test (2026-11-11-1114).

## Tried, left

Each got about five forms, using the newest levers where they fit:

- `RtPNGImageWrite` (1 byte, `[edi + eax - 1]`): `i = 0` before the two allocations (so trans is defined after it,
  #775's rule) changes 662 bytes; a byte-pointer sum, an unsigned index and a block-scoped counter keep the byte.
- `RwResourcesSetArenaSize` (1): `res` set at its declaration, the store before `res`, `== 0`, and the sum written
  both ways round by hand keep the swapped `lea`.
- `DecodeAlpha3BitLinear` (2, ebx for edx): the OR's operands swapped, a pixel local, `*p++ =`, `&=`/`|=`, the skip
  in a block local, `p + (width - 4)`, the outer loop as do/while, a second counter, a row pointer, `+= width; -= 4`.
- `_rpMatFXD3D9AtomicMatFXDefaultRender` (2): the base transform in a local, a nested `if`, a block-scoped copy of
  uvAnim, a non-const matFXData.
- `HAnimCopy` (3, `push ebp` after the `xor`): locals at the top, their order swapped, a `while`, `++i`; a node
  pointer local is 138 bytes off, and the two final stores swapped 7.
- `RwIm3DSetTransformPipeline` (5): a return in each arm, with or without `else`, and the arms swapped (32 off).
- `_TraceClusterScopes` (6): q or p in a caller's local, p's walk as a `while`; a saved headref is 501 off.
- `MallocWrapper` (7): a result local and a cast keep the order; a size local is 14.
- `PipelineCalcNumUniqueClusters` (9, the count's load hoisted above the `-1` test in the original): the count as
  the `for`'s step, returning from the test, a do/while with an `if` round the increment.
- `D3D9ConvA1R5G5B5ToR8G8B8A8` (49): the pointer lever doesn't carry over to two byte stores; the test inverted,
  a signed-char test, the next store in each arm, a default store then the `if`, a `goto` all stay branchless.

Skipped as documented 9044 families after reading their diffs: `RpHAnimHierarchyCreate`, `TriStripMarkTriUsed`,
`TriStripFollow`, `BMPImageSetSpan`, `_rxEmbeddedPacketBetweenPipelines` (dead argument slots); `RpGeometryTransform`,
`RxPipelineNodeForAllConnectedOutputs`, `_rwFrameListStreamGetSize`, `RwD3D9DeleteVertexDeclaration`,
`RpMatFXMaterialSetEffects`, `RwD3D9GetTransform`, `_rpWorldUnregisterWorld`, `RwD3D9EngineSetRefreshRate`
(pushes); `RwD3D9CameraIsSphereFullyInsideFrustum`, `RtAnimInterpolatorCopy`, `RpClumpForAllAtomics`,
`RpWorldForAllClumps`, `FrameSyncHierarchyRecurseNoLTM` (the lea family); `_rwImageOpen`, `_rpReadAtomicRights`
and its three siblings (per-return epilogues); `RpHAnimKeyFrameAdd`, `_rwV3dNormalize` (x87 operand order);
`RwFreeListForAllUsed` (its sum's order, documented in its comment).
