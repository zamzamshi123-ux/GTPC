# 2026-11-13: rw4, d3d9convrt.c: D3D9Image32GetFromRaster matches; the other two leftovers read

Task: rw3's leftovers in d3d9convrt.c. Claimed on #341.

**Done**
- `D3D9Image32GetFromRaster` (7ff450, 1136 bytes) matches and is accepted. No FAKEMATCH. Two changes: the 32-bit
  formats' chain reads the format through a raster extension local at each test
  (docs/symptoms/2026-11-13-1243-vc6-an-offset-added-ahead-of-a-load-*), which also turns the scratch registers so that
  the two calls of `D3D9Image32GetFromD3D9Raster` merge; and the palette loop steps its source after the store, as
  rw3 found for the setters.

**Read, unchanged**
- `_rwD3D9ImageFindFormat` (7ffff0): as rw3 left it. What the palette arm's code says: the original keeps the image in
  ebx and the depth in ebp (it builds the 8888 format in ebp, in place, and moves it to eax), and in the inner loop
  loads the palette into ebx over the image on every pass, with the width compared from the frame: seven registers
  busy, as it keeps both the pixel pointer and the column count. VC6 here indexes the row with the count, which frees
  a register, keeps the image in ebp and the depth in its argument's slot, and needs no frame. Nothing new tried.
- `_rwD3D9RasterSetFromImage` (8001e0): 161 instructions of 538 with registers masked, in the conversion loops' own
  code (the original reads two source bytes ahead of the loop's step and masks them as bytes); not tried.
- `RwD3D9RasterStreamReadDDS` (81f360, d3d9dxttex.c): allocation, as rw3 said. With registers masked what's left is
  the R8G8B8 and X8R8G8B8 arms' shared check kept the other way round and a loop count in a slot of its own; the three
  callee-saved registers' rotation (raster, convert, isCubeMap) is the rest. Not tried.

**Next**
- bameshop.c, d3d9vertexdeclaration.c's tangent instancer, effectPipesD3D9.c's two.
