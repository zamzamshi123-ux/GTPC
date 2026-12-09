# 2026-11-12: RenderWare drafts under VC6, second batch (rw16)

**Done**
- D3D9pipe.c (#341): `_rwD3D9MeshGetNumVerticesMinIndex` (756710) and `_rxD3D9Instance` (756960) match, with the index
  loaded into an `RxVertexIndex` local, and in `_rxD3D9Instance` the instance's `vertexShader` stored before its
  `vertexAlpha` and the subtracting copy's pointers stepped on their own.
- badevice.c (#363): `RwEngineOpen` (7f2f70) matches with `EngineOpen` a plain static (closing #501, whose last tag that
  was), but only with the static globals copied to `RwEngineInstance` rather than to the `instance` local Android uses
  (FAKEMATCH #1852).
- palquant.c (#380): `GetIndex` (80c430) matches in Android's form, with a result local: VC6 makes the recursion the
  original's tail call. It stays external for `RwPalQuantMatchImage`'s draft (FAKEMATCH #1649).
- native.c (#348): `_rpWorldSectorNativeWrite` skips a vertex buffer that won't lock instead of failing, as the original
  does, and `_rpGeometryNativeWrite` writes its indices only if the lock gave a pointer, with one test of the write after.
  Both are now 8 bytes off.

**Learned**
- docs/symptoms/2026-11-12-0002-a-16-bit-local-zero-extends-inside-the-loop.md: the in-loop `and eax, 0FFFFh` of the 9044
  compiler is a 16-bit local, under VC6 at least.
- VC6 orders the operands of a product of two loads its own way: `stride * count` and `count * stride` give the same
  bytes in native.c, and the original's is the other one. Products of x87 values are the same: `scale * m` and `m * scale`
  compile alike (bavector.c's `VectorMult*`, palquant.c's `RepresentativeColor`).

**Left**
- The native.c pair (8 bytes each, the products above); `_rpGeometryNativeRead` and `_rpWorldSectorNativeRead` not
  tried.
- bavector.c's four `VectorMult*` (69 to 156 bytes): the original keeps `scale` in memory, copied as an integer into
  an argument slot, and loads each matrix member before multiplying; no compiler flag (`/G3` to `/G6`, `/Op`, `/Oa`,
  `/Ow`, `/Os`) or product order changed it.
- `RepresentativeColor` (80b490): the same x87 product order.
- `_rwD3D9Im2DRenderOpen` (7fb480, 9 bytes): the inlined `_rwD3D9Im2DRenderClose`'s last `if` and its registers.
