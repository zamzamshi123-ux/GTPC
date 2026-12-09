# 2026-11-15: solo97, solo93's inlined helpers against the DWARF, and DXT1

**Done**
- Checked the inlined helpers solo93 added to RenderWare files against libGTASA.so's DWARF:
  - `nVol` and `nCut` (palquant.c, RwPalQuantResolvePalette, 80af60): both are in the palquant.cpp CU
    (`_ZL4nVolP8LeafNodeP7OctNodeP3box`, `_ZL4nCutP7OctNodeP3boxS2_`), so the names are the original's. Android's nCut
    has three parameters where ours has a fourth, `whole`, but that revision is another algorithm, which works the
    volume out itself. Left as they are.
  - DXT1's colour helper (81e720), the palette helper in `_rwD3D9ImageFindFormat` (7ffff0, #2546) and the bone-row
    helper in `_rpD3D9SkinVertexShaderMatrixUpdate` (7c78a0, #2546): libGTASA has no CU for d3d9dxttex.c, d3d9convrt.c
    or skind3d9.c (its driver and skin plugin are OpenGL), and its xboxtex.cpp, DXTTextureSwizzler.cpp, d3d8tex.cpp,
    skinmbr.cpp and x86matbl.cpp have nothing doing these jobs. Renamed to placeholders (`sub_81e720_inline`,
    `sub_7ffff0_inline`, `sub_7c78a0_inline`) and tagged FAKEMATCH #2547, with DXT1's texel-pointer copy. None of the
    three functions matched without its helper (DXT1 written out with a flag: 10 lines off).
- `_rwD3D9DecompressDXT1` (81e720) matches: `DecodeColorBlock`'s cases each step the pointer, with a `default:` that
  only steps it, and the three-colour loop the same way, which gives the row counter `esi` in both loops (symptom
  2026-11-15-0037-*); the three-colour arm written first lays its case blocks out ahead of the four-colour loop's, as
  the original has them, with the helper returning whether the block is the transparent kind.
- Pushed the two renames to #2546's branch (solo93-rw-alloc), gates passing there.

**Learned**
- The same `DecodeColorBlock` change makes the DXT3 draft (81ea70) compile to the original's bytes and leaves DXT5
  (81edc0) with one pair of adds swapped. Both are zsrv's rwcol claim, so they're left for zsrv (said on #341).

**Left**
- `_rpD3D9SkinGeometryReinstance` (7c90d0): six forms of the vertex buffers' NULL stores tried (chained, memset, a loop,
  earlier), none better than 478 diff lines; the allocation splits (lockedSinceLastInst in memory in the lock loop,
  geometry, resEntryHeader and numStreams rotated) need more than the time given.
- `_rwD3D9ImageFindFormat` (7ffff0): its last line (the image and height reloads at the row loop's exit in the other
  order) is unchanged by the step in the for statements or the row pointer declared ahead.
