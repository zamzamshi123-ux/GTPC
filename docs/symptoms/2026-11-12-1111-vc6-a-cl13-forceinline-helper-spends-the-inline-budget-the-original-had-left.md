# VC6: a helper made `__forceinline` for cl 13 spends the budget the original still had for its caller's other calls

Folded into docs/decompiling.md#vc6s-inliner on 2026-11-15.

Family: calls

**Symptom:** a RenderWare draft much bigger than the original (0x309 bytes against 0x250, 0x42c against 0x3a0,
0x309 against 0x1b0) where VC6 inlines calls the original keeps out of line further down the same function: the
second of two inlined `RpClumpDestroy` copies (`RpAtomicDestroy`, `DestroyClumpLight`, `RpClumpForAllCameras`
inlined too), an `_rpTriStripTunnelEdges` call, or a whole public function (`RxHeapAlloc`). The draft has a static
helper marked `__forceinline`, because cl 13 called it and the original has no address for it.

**Try:** the helper as a plain `static`, as Android has it. VC6 `/Ob2` inlines a static with one call site by itself
(docs/symptoms/2026-11-12-0040-*), and a forced one counts against the caller differently, so once it's plain VC6 runs
out of room where the original did:

- `RpClumpClone` (749f70, baclump.c): `ClumpAtomicCloneAndAttach` plain took it from 290 instructions off to 4 bytes
  (two reloads in the other order where the atomic loop's exits join); the second `RpClumpDestroy` then calls its
  helpers and the first copy cross-jumps into its camera loop, as the original.
- `RpTriStripMeshTunnel` (75b780, bameshop.c): `_rpTriStripTunnelFind` plain took it from 0x42c bytes to 0x3a5; one
  `_rpTriStripTunnelEdges` call is still inlined where the original calls it.
- `RxHeapRealloc` (809d10, p2heap.c): its three helpers and `HeapGrow` plain took it from 0x309 to 0x20e, and then
  matched with two more changes: `RxHeapAlloc` a statement bigger (FAKEMATCH #1967, see 2026-11-12-0018-*) so VC6
  calls it, and the shrink written as the original computes it.

Two code forms from `RxHeapRealloc`, worth trying where registers or a value's arithmetic differ:

- A pointer the original builds from the header (`lea ecx, [esi + edi + 20h]`, with the block's own pointer reloaded
  from the stack only to return it) is `(RwUInt8 *)(blockHdr + 1) + newSize`, as `HeapAllocFrom` writes it, rather than
  `(RwUInt8 *)block + newSize`: keeping `block` live through the arms rotated every register.
- `neg ecx; mov ebx, ecx` followed by `add ebx, -20h` is a value negated once into a variable (`delta = -delta;` then
  `delta >= 256` and `delta - sizeof(...)`). Written `-delta` twice, as Android has it, VC6 folds the second to
  `mov edx, 0FFFFFFE0h; sub edx, ebx`.
