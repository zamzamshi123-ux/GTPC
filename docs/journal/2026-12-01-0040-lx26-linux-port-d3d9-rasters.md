# 2026-12-01: Linux port: RWMBR's rasters follow D3D9's semantics (lx26, #4579)

**Done** (port code only, each place marked `PC:`; docs/linux-port.md, "Rasters are D3D9's"):

- Formats and depths are `rwD3D9SetRasterFormat`'s: 8888 and 888 32 bits (888 always X8R8G8B8, also from images),
  565/555/1555/4444 16, LUM8 8, palettised 8 with a 256-entry `RwRGBA` palette (`RwRasterLockPalette` works). Android's
  `_rwOpenGLGetRasterFormat` took 8888 and 888 only and tested 888 as a bit mask (565, 4444, LUM8 and 8888 passed it).
- A lock gives D3D9's layout (`_rwD3D9RasterLock`): 8888/888 as 32-bit words (B, G, R, A in memory), D3D9's 16-bit
  words, LUM8 bytes; the camera's lock swaps GL's rows into X8R8G8B8. A lock is of one mip level at its size. The
  unlock converts the locked level to RGBA 8888 for the upload (`OpenGLRasterPixelsToRGBA`, d3d9convrt.c's pixel
  conversions) and uploads that level; a TXD's kept level 0 is the file's words, kept before the upload's swap.
- The automatic mipmap loop (lx11's note): Android's made each level in place over the pixels it had just uploaded,
  which since #4450 are the texture's kept level 0, so every later lock read the smallest mip as the texture. The
  levels are made from the converted copy into their own buffers now.
- `RwImageSetFromRaster`, `RwRasterSetFromImage`, `RwRGBAToPixel`, `RwPixelToRGBA` are d3d9convrt.c's
  (`_rwD3D9ImageGetFromRaster`, `_rwD3D9RasterSetFromImage` with its resample and alpha flag, `_rwD3D9RGBToPixel`,
  `_rwD3D9PixelToRGB`); `RwRasterClear`'s value is read as such a pixel. Android's read 888 rasters as packed 24-bit,
  which the 32-bit 888 of #4449/#4450 broke (the clothes builder's `WriteRaster`, the shadow's alpha map).
- `psGrabScreen` reads the camera raster into an image through RenderWare (it returned NULL: the gallery's
  `JPegCompressScreen` and `RwGrabScreen` dereference it).

**Learned:**

- Every TXD PC's game loads (models/*.txd, models/txd, the four IMGs; 2026-12-01 scan) is D3D9: DXT1/DXT3 (31,238),
  A8R8G8B8 (291), X8R8G8B8 (1,061). The D3D8 textures are only in misc.txd, generic/wheels.txd and txd/outro.txd,
  which PC's game doesn't load. The game's own rasters are 888 (plates), 8888 (roadsigns, grain, gallery, copies of
  TXD textures for the clothes builder and car dirt) and camera textures.
- Every game-side lock reads and writes bytes channel by channel with alpha at byte 3 (ClothesBuilder, CarFXRenderer,
  the plates and roadsigns, the grain), so R,G,B,A against B,G,R,A only showed through RenderWare's conversions.

**Verified:** see the pull request (screenshots of play against origin/main's build).
