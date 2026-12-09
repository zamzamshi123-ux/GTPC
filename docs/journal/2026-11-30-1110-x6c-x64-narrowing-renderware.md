# 2026-11-30: x64 class C, RenderWare's 64-bit values narrowed to 32 (#4471)

**Done:** RenderWare's 64-to-32 bit narrowings of `modern.py --x64` (26 places -> 2, rtpng.c's, left to #4473):

- **Real truncation fixed:** p2define.c's `ReallocAndFixupSuperBlock` moved every pointer into a pipeline's reallocated
  super block by an `RwInt32` difference between the old and new blocks. Under `GTA_PORT` it is a `ptrdiff_t`: a
  64-bit heap can put the two more than 2 GB apart.
- **Explicit casts** (values bounded by an array, a block or a string): node indices in p2core.c and p2define.c, the
  node definition's size, the unlocked block size, p2dep.c's cluster count, p2heap.c's block size, the free list's
  entry index (bamemory.c), the resource heap's block size (resmem.c), RwStreamRead/Write's `fread`/`fwrite` counts
  (bastream.c), `rwstrlen` in rwstring.c, baimage.c and d3d9dxttex.c, path lengths, the vertex shader's text length,
  the vertex shader constant counts, the uv animation's frame index and the mesh's index count (bameshop.c).

**Learned:** VC6's output is unchanged by the casts: both exes are byte-identical.

**Next:** rtpng.c's two `png_size_t` lengths go with its modern CRT work (#4473).
