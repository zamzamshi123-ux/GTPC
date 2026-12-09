# 2026-11-13: rw3, d3d9convrt.c: three of the six drafts match; every RenderWare draft sorted by kind of difference

Task: RenderWare's largest drafts. After effectPipesD3D9.c (#2208), d3d9vertexshader.c and d3d9dxttex.c were read
and left (allocation, not flow), and d3d9convrt.c taken. Claimed on #341.

**Done**
- `D3D9RasterPalletizedSetFromImage` (800c80, 1808 bytes), `D3D9Raster24_32LinearSetFromImage` (801390, 1504) and
  `_rwD3D9RGBToPixel` (7fee20, 592) match and are accepted. No FAKEMATCH.
- The first two from the original's block order (the arms in its order, and for 801390 the alpha test after them,
  docs/symptoms/2026-11-13-1147-vc6-an-arm-threaded-*); the third from the pixel worked out in a signed local and
  stored once after the switch (-vc6-a-value-stored-once-after-a-switch-*).
- A count for every RenderWare draft of how it differs: instructions on each side, the sequence difference with
  registers masked, and the difference as a multiset with registers masked. A draft whose multiset difference is small
  and whose sequence difference is large has the original's instructions in another order, which is what the block
  order reading fixes: the three effectPipes renders were 59/465, 29/283 and 12/27, 800c80 was 9/309. By that
  measure, still to read that way: `RpClumpStreamRead` (74b420, 84/414), `_rpD3D9SkinVertexShaderAtomicRender`
  (7c8060, 50/176), `_rwSkinD3D9AtomicAllInOneNode` (7c7b90, 22/42), `_rxD3D9VertexShaderAtomicAllInOneNode`
  (7582f0, 14/61), `_rxChaseDependencies` (80f0d0, 19/84), `D3D9WorldSectorDefaultInstanceCallback` (75e5e0, 7/26),
  `WorldCameraSync` (750480, 4/30), `RwD3D9RasterStreamReadDDS` (81f360, 23/55), `RtBMPImageRead` (7cdf60, 76/210).

**Left, with what was seen**
- `_rwD3D9ImageFindFormat` (7ffff0): the true colour arm is the original's but for registers. In the palette arm the
  original keeps a pixel pointer and the column count both (`inc eax; inc ecx`), with width, palette and height in a
  12-byte frame and the depth in ebp; VC6 here drops the pointer for `[row + x]`, which leaves it registers enough
  for no frame. The step inside the subscript, a colour pointer local and the last returns the other way round
  change nothing.
- `D3D9Image32GetFromRaster` (7ff450) and `_rwD3D9RasterSetFromImage` (8001e0): not tried.
- d3d9vertexshader.c: `_rpD3D9GetVertexShader` (75eed0) needs `index` coloured ahead of the search's `low`; the log
  has low at priority 74 and index at 72, and a `break` to a shared `-1 - low` lowers index by more than low.
- d3d9dxttex.c: read only; DXT3 and DXT5 are the allocation na15 and rw6b describe.

**Learned**
- Where no flag is threaded, VC6's block order is the source's: an `if`/`else` written the other way round is laid out
  the other way round. (The NULL texture's arm in effectPipesD3D9.c didn't move with its test because it was the
  statement after it that differed.)
- A switch whose cases all end in the same store is worth trying as one store after it: the copies VC6 makes hide it.
