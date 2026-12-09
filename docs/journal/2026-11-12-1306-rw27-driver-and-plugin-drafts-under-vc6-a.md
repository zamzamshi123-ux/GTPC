# 2026-11-12: driver/ and plugin/ RenderWare drafts under VC6 (rw27, a)

Measured every free draft in src/RenderWare/driver/ and plugin/ (45, leaving zsrv's rw8 claims) with full diffs and
scanned them for the forms found since 2026-11-11: nested calls, `(flags & X) == X`, `test ah, 5` against
`and eax, 100h`, signedness (jl/jb counts), and where the original zeroes a register first (rw28's
initialised-declaration form). No draft matched.

**Closer**
- `_rxD3D9VertexShaderDefaultLightingCallBack` (761170): the spot cone test with the spot-or-narrow arm first gives the
  original's `and eax, 100h; je`.
- `_rwD3D9ImageFindFormat` (7ffff0): alphaBits unsigned, the original's `jae`.
- `_rwD3D9DecompressDXT1` (81e720): hasAlpha set after the divides gives the original's first 20 instructions.

**Learned**
- docs/symptoms/2026-11-12-1306-vc6-a-c0-only-float-test-is-the-other-arm-first.md
- VC6 caches a file static in a register through a stretch of code and reloads it after calls and aliasing stores
  (`RwD3D9DynamicVertexBufferLock`, CurrentDynamicVertexBufferManager in ebp in the original, ecx here), and keeps
  a variable in memory in one stretch and in a register in another (`_rpD3D9SkinAtomicCreateVertexBuffer`'s
  numStreams): both look like its region-based allocation, which no source change tried moved.
- Brackets round a lone negated operand, `x * (-cosAngle)`, make VC6 negate before the multiply (`fchs; fmul`) where
  `-cosAngle * x` multiplies first; that is a FAKEMATCH form (#1766's kind), so it isn't kept in 761170.

**Left (notes in each comment)**
- `_rpD3D9SkinAtomicCreateVertexBuffer` (7c9680): a second count for the tail puts numStreams in memory but grows the
  code to 0x737.
- `D3D9WorldSectorDefaultInstanceCallback` (75e5e0), `RwD3D9ChangeVideoMode` (7f8640), `_rwD3D9RasterSetFromImage`
  (8001e0), `RwD3D9SetSurfaceProperties` (7fc4d0): registers only; what was tried is in their comments.
- `_rpD3D9SkinGeometryReinstance`, `_rpD3D9SkinGenericMatrixBlend`, `_rpD3D9SkinGenericMatrixBlend2Weights`: looked at,
  no new idea beyond rw25's searches, unchanged.
- `_rpMatFXD3D9VertexShaderAtomicEnvRender` (816310) has 42 RwD3D9SetTextureStageState calls against the original's
  43 and its blocks in another order (seen, not worked on).
