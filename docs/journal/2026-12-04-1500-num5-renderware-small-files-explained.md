# 2026-12-04: (num5) d3d9raster.c and RenderWare's small files explained (#4452)

What was left in src/RenderWare after #4987 and #5015 is a handful per file: free lists' default block sizes, 32-bit
images, a triangle's 3, alignment rounding, opaque white, 16-byte alignment, the matrix's four rows.

## Done

- d3d9raster.c: one comment for its bit depths, palette size, quad corners and free list sizes.
- A short trailing comment on 37 lines in 26 RenderWare files saying what the number is (the free lists' default
  block sizes, a 4-byte rounding, one triangle, opaque white, the shader's constant registers, the CPUID registers,
  the palette's bytes...). RenderWare's own headers have no names for them.

## Decided

- No new names: these values are named by the variable they initialise or obvious in place.
- Comments only. Same bytes.

`tools/bare-literals.py`: src/RenderWare 1250 (unchanged; its `commented` column 9 → 46).
