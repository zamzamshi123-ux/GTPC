# 2026-12-04: (num4) the rest of RenderWare's numbers explained (#4452)

#4987 explained the format arithmetic of the 16 RenderWare files with the most counted literals in block comments
(which `tools/bare-literals.py` doesn't see). This takes the next ones by count that no comment covered yet.

## Decided

- One block comment after the includes of each file, saying what its numbers are: effectPipesD3D9.c (the coefficient
  byte, a shader constant's four floats, a triangle's corners, the declaration's size, the opaque black factor),
  d3d92drend.c (the 2D vertex declaration, 3 vertices a triangle), rtpng.c (bit depths), rphanim.c and rpskin.c (the
  16-byte alignment, the stream headers, the free lists' block sizes), D3D9pipe.c (3 indices a triangle),
  d3d9vertexshaderutils.c (D3DX alignment, 1 / sqrt(3)), bamatrix.c (a matrix's four rows, 180 degrees) and
  bamemory.c (the free lists' bit heap). portcpu.h's cpuid registers were already explained at _rwPortCPUID.
- No names: these are the formats' own arithmetic, which the RW SDK writes as numbers too.
- Comments only. Same bytes.

What's left in src/RenderWare after this is 30 files with 1 to 6 counted literals each (about 100 in all), the same
kinds: 3 indices a triangle, alignments, block sizes and sentinels.
