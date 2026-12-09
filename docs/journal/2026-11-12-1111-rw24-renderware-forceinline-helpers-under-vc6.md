# 2026-11-12: RenderWare drafts whose helpers were `__forceinline` for cl 13 (rw24)

Re-measured the 94 RenderWare drafts on main under VC6 and looked for structural differences (calls inlined or not).
Three drafts had a static helper marked `__forceinline` for cl 13's sake and inlined more than the original.

**Done**
- `RxHeapRealloc` (809d10, p2heap.c) matches and is accepted: helpers plain statics, `RxHeapAlloc` with a result local
  so VC6 calls it (FAKEMATCH #1967, new), the shifted and split parts built from `blockHdr + 1`, and
  `HeapReallocSmaller` negating delta once.
- `RpClumpClone` (749f70, baclump.c) from 0x309 bytes to 4 bytes off: `ClumpAtomicCloneAndAttach` plain.
- `RpTriStripMeshTunnel` (75b780, bameshop.c) from 0x42c bytes to 0x3a5: `_rpTriStripTunnelFind` plain.

**Learned**
- docs/symptoms/2026-11-12-1111-vc6-a-cl13-forceinline-helper-spends-the-inline-budget-the-original-had-left.md

**Left**
- `RpClumpClone`: the two reloads where the atomic loop's exits join come in the other order (clump then newClump in
  the original). About twenty statement and declaration forms tried, listed in its comment.
- `RpTriStripMeshTunnel`: one `_rpTriStripTunnelEdges` call inlined where the original calls it, and registers
  throughout. Making bameshop's external helpers static (#850) doesn't change it.
- `BuildMeshGenerateExhaustiveTriStrip`: `TriStripStripTrisExhaustive` plain changes nothing; left `__forceinline`.
