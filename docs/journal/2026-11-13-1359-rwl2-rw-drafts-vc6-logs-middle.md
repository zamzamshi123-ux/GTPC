# 2026-11-13: RW drafts with the VC6 logs, between rwl's ranks and rank 39 (rwl2)

**Done:** #2232's unreached drafts (7f5b10, 80a510, 80e270; 80f0d0 was claimed by rw4, 7cdf60 had matched), then the
unclaimed RenderWare drafts from rank 22 to 37 of helpers/draft-scores.py, except bameshop.c's (rwl's open PR #2241
touches that file) and RwD3D9RasterStreamReadDDS (5808 bytes). Each got a `VC6 log (rwl2)` note at the top of its comment.

- `_rx_rxRadixExchangeSort` (8103d0) **matches**: the cap computed in the loop counter and copied to minKeyIndex, savel
  set inside `_repartition`'s pass loop, the insertion sort walking the element before (symptom 2026-11-13-1359).
- `MatrixMultiply` (7f12f0): 22 -> 6 lines with nine single-operand brackets, found by a greedy search scored by the first
  difference's address and then the line count. #2254's commute log showed the rank tie it breaks. Searching on the line
  count alone found nothing, because each fix renumbers VC6's temporaries further on.
- `RwD3D9DynamicVertexBufferLock` (7f5b10): the index stored in the loop's break arm gives the original's block (71 -> 66);
  allocator: VC6 splits the enregistered global into low-priority pieces and gives ebp to vertexSize.
- `rxD3D9SubmitNode` (80e270): the index loops are plain for loops again, since VC6 doesn't unroll them (252 -> 248);
  allocator: the entry piece of `vertices` takes ebx ahead of the constant 0.
- Notes only: `_rwStringStreamFindAndRead` and `RxLockedPipeUnlock` (frame: the original shares RwError slots across
  the caller's and the inlined helpers' error blocks), `ImagePathForAllFullNames` (code generator, not an allocator
  node), `CameraBuildParallelViewMatrix` (operand order, ranks from the commute log), `VectorMultPoints` (scheduling: no
  bracket-counted region cut in VC6), `PlaneSectorStreamRead` (the scratch register of a lea isn't an allocator node),
  `_rwD3D9DecompressDXT5` (DXT3's row-counter priority), the two instance callbacks (allocator priorities).

**Learned:** single-operand bracket searches under VC6 must be scored by how far the first difference moves, because a
bracket renumbers the temporaries after it. Without the commute log, a store before a jump-threaded test, a register
copy at a loop's start, or a store on a back edge each pointed to a statement in the original.

**Next:** MatrixMultiply's pos rows (matA->pos.y loads second); the bameshop.c drafts (759640, 759790) once #2241 lands;
81f360.
