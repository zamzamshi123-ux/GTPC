# rw6b: RenderWare near-miss drafts, VC6 pass 6 (b)

Half of the RW drafts left after #1950/#1959 (rw6pb list), statement-level forms as #1959 suggested.

Matched: `RwD3D9DestroyVertexBuffer` (7f56a0), `RtAnimInterpolatorAddAnimTime` (7cd8d0),
`RpHAnimHierarchyUpdateMatrices` (7c51d0). Each reference target checked by hand against the original's asm; the
whole files re-run with try-func after accepting.

Tried without a match (notes at the top of their comments): `_rpMatFXD3D9VertexShaderAtomicDualRender`,
`RwD3D9ChangeVideoMode`, `RwMatrixRotateOneMinusCosineSine` (3 instructions closer with an odd statement order, not
kept), `_rwD3D9DecompressDXT3`, `ImagePathForAllFullNames`, `_rwD3D9Im3DRenderOpen`, `_NodeCreate` (28 with an if/else
result against 50, not kept: the result goes to a stack slot), `SortPolygons`.

Tools: `swp.py` (every swap of neighbouring simple statements up to a distance, batched or one compile each),
`prod.py` (full product of site alternatives, strips `static` so VC6 emits the variants), `inpl.py` (one compile per
variant, with a unique comment so the compile cache doesn't hide it). Batches fail as a whole if one variant doesn't
compile: keep declarations out of swaps. A `static` variant that nothing calls isn't emitted at all (score 99999).
Symptom: 2026-11-12-1008-vc6-assignments-sunk-into-the-branches-that-need-them.md.
