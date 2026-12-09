# RpGeometryStreamRead, the vertex shader bump map pass and three vertex declaration functions

## Done

- `_rpD3D9VertexDeclarationInstColor` (`754ae0`), `_rpD3D9VertexDeclarationInstIndices` (`754b40`) and
  `_rpD3D9VertexDeclarationInstIndicesRemap` (`754c80`), #341, match. They were drafts put down to the 9044 compiler's
  registers: the source array indexed, and the destination walked through a copy, got the original's loops
  (FAKEMATCH #563 for the copies).

- `RpGeometryStreamRead` (`74d190`, #338) is written and a draft. It was the last of bageomet.c still in asm.
- `_rpMatFXD3D9VertexShaderAtomicBumpMapRender` (`8172f0`, #341) is written and a draft, 8 bytes of branches off
  (one load's place, which is also what keeps `_rpMatFXD3D9AtomicMatFXBumpMapRender` a draft).

## Learned

- The SDK compiler's inlining isn't cl's: it inlines a function's source, leaving its calls out of line, where cl
  inlines a callee with its own inlining already done. `#pragma inline_depth` can't separate the two (symptoms file).
  That's what keeps `RpGeometryStreamRead` and `MatFXMaterialCopy` far off. The original also keeps four copies of the
  geometry's destroy where cl merges every identical one.
- A chained assignment from the last entry down gets the original's `fld`/`fst` copy of a float (symptoms file).
- Copying an argument to a local (#563's trick) got the original's frame in both.

- A loop the original steps from inside the element (a base of `p + 3`) is an indexed array in cl, and a copy of an
  argument changes which register cl saves first (symptoms file). The bigger Inst* drafts of the same file may have it
  too, under the RwFastRealToUInt32 slots.

## Next

- `_rpMatFXD3D9VertexShaderAtomicEnvRender` and `DualRender` (`816310`, `816a80`) are likely to look like the bump map
  pass and are still in asm.
