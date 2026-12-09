# 2026-11-12: two RenderWare drafts closer under VC6 (rw24)

No new matches; both drafts keep their notes at the top of their comments.

- `addvolume` (80b730, palquant.c): from 148 instructions off to 12, with the node as a box (col0 copied from origin,
  col1 = origin + width), the form assignindex's draft already had. Only the four corner sums differ (lea operand
  order and which register the third is summed onto). FindBestCut, which needs this body compiled, still matches.
- `D3D9Image32GetFromRaster` (7ff450, d3d9convrt.c): 0x48d bytes to 0x481 (original 0x470). The original tests the
  24- and 32-bit formats as an if chain (cmp 16h, 15h, 23h), and 1555's alpha as an if/else; the 16-bit loops step
  srcPixel after the stores. Left: the chain's default call isn't cross-jumped with the one at the top (edx against
  eax for the image), and the raster extension is added in the load's address.

Not changed, looked at: `RpGeometryStreamRead` (74d190, one RpGeometryDestroy copy too many), `TextureDefaultRead`
(7f40f0, the inline budget for the last RwTextureSetMaskName), `RwD3D9DynamicVertexBufferLock` (7f5b10, the manager
index kept in ebp by the original), `_rwD3D9DecompressDXT1` (81e720: its helpers plain static change nothing for it
and undo DXT3's and DXT5's progress).
