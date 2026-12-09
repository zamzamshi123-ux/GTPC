# 2026-11-13: rw4, bameshop.c: RpTriStripMeshTunnel's draft a little closer, and what its inlining needs

Task: the files rw3 didn't reach. Claimed on #346 (the tunnel draft only; zsrv has 75a960).

**Done**
- `RpTriStripMeshTunnel` (75b780) stays a draft: 151 instructions of 314 off to 145, from two comparisons the original
  has the other way round in the statics inlined into it (`numStripEdges > 1` and `< 2` in the complement,
  `stack < top` in the search). Both differ from Android's source.
- The extra expansion of `_rpTriStripTunnelEdges` worked out from the inliner's log
  (docs/symptoms/2026-11-13-1254-vc6-a-call-the-original-keeps-*): the intervals for each function's size are in the
  draft's comment, with the one form found that fits (an if/else toggle in Edges, 100 instructions off). It isn't in
  the source, as the bytes don't say which function was the bigger one.

**Read with registers masked, unchanged**
- `_rpMatFXD3D9VertexShaderAtomicDualRender` (816a80, 6 bytes): the first difference is the UV matrix's load taking
  ecx with its base still in eax, so the original's uvAnim (or the data pointer it's made from) is live past that load.
  Nothing new tried beyond the earlier passes' 864 combinations.
- `CalculatePerturbedUVs` (8149e0), `TriStripStripTris` (759790), `SortPolygons` (759640): not looked at.

**Next**
- For the tunnel draft: why VC6 keeps a zero in ebp (the original stores immediates), and the list walk's two arms.
- Not reached: d3d9vertexdeclaration.c's tangent instancer (its two sisters are zsrv's), palquant.c's
  `RwPalQuantResolvePalette`, bamatrix.c, bacamera.c's `CameraBuildParallelViewMatrix`.
