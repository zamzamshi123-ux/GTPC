# 2026-11-15: rwcol, RW register drafts by per-block priority

**Done**
- 75eed0 `_rpD3D9GetVertexShader` MATCH: the cache hit as an early return with the tail repeated in the found arm
  (index needed +2 against low; the duplicated tail's block gives +4, and cross-jumping merges the tails afterwards).
- 81ea70 `_rwD3D9DecompressDXT3` and 81edc0 `_rwD3D9DecompressDXT5` MATCH: DecodeColorBlock's cases each step the
  texel pointer, with a default that steps it too; DXT5 also takes pBlock's second step in its for statement like
  DXT3. (solo97 found the same helper change for DXT1 at the same time, branch solo97-helpers.)
- Symptom 2026-11-15-0045: registers are allocated before identical tails are merged.

**Left**
- 75e5e0 `D3D9WorldSectorDefaultInstanceCallback`: 79 off; the exact need is in its comment (the offset's address
  temporary 7 above vbSize: two ranges fewer in the buffer-creation block or two more in the base-index loop body).
- 8001e0 `_rwD3D9RasterSetFromImage`: 37 off; palettised from a copy of format in the original. Notes only.
- 7578c0 `D3D9AtomicDefaultInstanceCallback`: not worked.

**Kit:** `build/vr/blk.py <log> <function> [pass]` prints each block's n, loop weight and referenced/live ranges,
next to `prio.py` (`/home/owner/.cache/gtasa-pc/ida/vc6r/kit/blk.py`).
