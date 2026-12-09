# 2026-11-13: RW drafts with the VC6 logs, the bottom half of the ranking (tri4)

**Done:** ranked the 77 RenderWare drafts with helpers/draft-scores.py and worked down from the closest end of the bottom
half (rank 39), skipping drafts claimed in the last 6 hours, files with rwl's claims (baclump, d3d9device, d3d92drend,
d3d9dxttex, d3d9vertexdeclaration, palquant, baresamp, bamatrix, bacamera, bamemory, bameshop, p2define, rpskin) and
skind3d9.c (rw4). With the VC6 log:

- TextureDefaultRead (7f40f0), inliner: Android's rwstrncpyChecked (with its block locals) in RwTextureSetName and
  RwTextureSetMaskName makes the last mask call out of line as in the original. 103 -> 54 differing instructions; what's
  left is the allocator (the zero in ebx and image in esi, where the original has the zero in esi and image in memory).
- _rpD3D9SkinAtomicCreateVertexBuffer (7c9680): allocator, numStreams coloured (weight 38) where the original keeps it
  in memory.
- The four skin generic blends (7ca240, 7ca330, 7ca410, 7c9da0): registers and frame already right (Blend1Matrix);
  only the term and operand order of the float sums, which no VC6 log stage covers.
- HeapFreeBlocksNewEntry (8099f0): allocator, heap 61 against freeBlocks 65; worked out block by block (in its comment):
  one range more in the entry block or one fewer in the realloc block makes a tie heap wins.
- _rpWorldPipelineOpen (75e310): the constant 0's range covers only the stores; the original keeps it through the tests.
- _rwD3D9Im3DRenderOpen (80e020): allocator, result's TRUE range set before the calls in the original (ebp).

**Learned:** a helper written from the asm as the statements an SDK macro expands to is smaller, to VC6's inliner, than
the macro with its block locals, which moves the budget of every caller that expands it (symptom 2026-11-13-1230).

**Next:** 7f5b10 (RwD3D9DynamicVertexBufferLock, nd 65, structure: the original caches the global index in a register
in its loop), 80a510, 80f0d0, 80e270, 7cdf60 weren't reached.
