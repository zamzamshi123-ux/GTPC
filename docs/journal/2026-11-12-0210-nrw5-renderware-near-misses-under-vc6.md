# 2026-11-12: RenderWare near misses under VC6 (nrw5)

**Done**
- `GeometryStreamGetSizeActual` (74ce60): Android's text with the flags in a local. The old draft and Android's own text
  are inlined into `RpGeometryStreamGetSize` by VC6, where the original calls it.
- `RpGeometryStreamWrite` (74ced0): the native test of the morph target loop first, as the original lays it out.
- `_rpMeshRead` (758ec0): `source` initialised at its declaration.
- `_rwD3D9DynamicVertexBufferManagerForceDiscard` (7f5800): the offsets cleared in a loop.
- Drafts moved closer: `RpGeometryUnlock` (117 to 100 instructions off by nd.py, the original's single NULL exit) and
  `RwD3D9DynamicVertexBufferLock` (88 to 62, the discard case first).

**Learned**
- See the symptom files touched in this PR: a loop of stores schedules apart from the stores written out; a local the asm
  doesn't need is enough to stop VC6 inlining a helper; a pointer initialised at its declaration can move a whole
  function's registers.
- `RxHeapRealloc` (809d10): VC6 inlines `RxHeapAlloc` into it where the original calls it. A one-statement probe in
  `RxHeapAlloc` stops that (82 of 176 off with the helpers plain), but plain helpers then leave calls to `HeapGrow` and
  `HeapSuperBlockCreate`, which the original has no labels for, so `--nonmatching` doesn't link: the helpers stay
  `__forceinline` and the draft only gained notes.

**Left (unchanged, bounded tries)**
- `FrameSyncHierarchyRecurseNoLTM` (809780): frame and end swap ebp/edi; declaration order, initialisers, `for`/`while`/
  `do` forms, the flags' macro or `&=`, `RwFrameGetChild`/`RwFrameGetNext` don't move VC6.
- `_rpWorldPipelineOpen` (75e310): `!= 0`, `!= FALSE`, `== TRUE`, nested ifs, `||` of failures and early failures all keep
  `test eax, eax` where the original compares with the 0 it keeps in esi.
- `_rwD3D9Im3DRenderOpen` (80e020): the original keeps FALSE in esi for the failure's return, TRUE in ebp and 0xFF in
  esi on the success path; a `result` local set at the top and to TRUE at the end of the success arm gets to 29
  instructions off (from 38) but not the 0xFF.
- `VectorMultVector` and its siblings (bavector.c): VC6 ignores the operand order of `scale * matrix->x.y`, so the
  original's `fld member; fmul scale` stays out of reach.
- `RtBMPImageWrite` (7ce990): VC6 inlines static header helpers and packs their locals all the same (57 off).
- `TriStripStripTris`, `RpWorldUnlock`, `RwStreamOpen`: registers throughout, no lead found.
