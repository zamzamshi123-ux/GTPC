# 2026-11-14: solo93, RenderWare's remaining drafts with the allocator's rule

**Done**
- `_rxChaseDependencies` (80f0d0, #381) matches: in the inlined propagation's first loop the clusters are read through
  `node->nodeDef->io` and the duplicate error names `cluster2`, which takes references off `iospec` and `cluster`, so
  VC6 colours `node` first and leaves those two in their slots, as the original. libGTASA's DWARF columns put the reads
  through `iospec`, so it's FAKEMATCH #2538.
- `RwPalQuantResolvePalette` (80af60, #380) matches: the cut in an inlined `nCut(root, whole, set1, set2)` and each
  volume in an inlined `nVol(volume, root, cube)` (Android's names for the same jobs), `CountLeafs` with one return,
  and one return of `numcols`, set to `maxcols` ahead of the last loop (symptoms 2026-11-14-2355-*).
- `_rwD3D9DecompressDXT1` (81e720): draft 161 lines off to 31 (248 instructions, as the original), with a DXT1 copy
  of `GetColorBlockColors` returning whether the block has four colours, `DecodeColorBlock` for those blocks and the
  three-colour loop walking a copy of the texel pointer. What's left is DXT3's row counter case (r after the
  down-counters).
- `_rpD3D9SkinGeometryReinstance` (7c90d0): draft 259 to 151, with the declaration's count read into `n`, the counter
  the stream loops use (as CalculatePerturbedUVs's `i`, symptom 2026-11-12-0816).

**Learned**
- Under VC6 a value the original reads once and keeps across calls, or a pointer it copies before a loop, is often an
  inlined static's parameter; the order of the helper's parameters can matter for the registers.
- A return value already in `eax` from a loop's compare is a result variable set before the loop.

**Left**
- 75f0b0 (`_rpD3D9GenerateVertexShader`, 7232 bytes, the game's differs from the SDK object), 8149e0 (x87 order and
  slots, 47 lines masked already) and 7c9da0 (float term order, no VC6 lever known): not worked.
- zsrv's zcmp drafts (80e270, 7c9680, 761170, 81f360, 7f5b10, 754e20) and idavc6r's left alone.
