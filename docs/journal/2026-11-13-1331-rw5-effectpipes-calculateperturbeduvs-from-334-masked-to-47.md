# 2026-11-13: rw5, effectPipesD3D9.c: CalculatePerturbedUVs from 334 instructions off (registers masked) to 47

Task: carry on rw3's and rw4's pass over RenderWare's drafts, starting with what rw4 didn't reach. Claimed on #341.

**Done**
- `CalculatePerturbedUVs` (8149e0, 4672 bytes, about 1300 instructions) stays a draft: 334 instructions off with
  registers and slots masked to 47, 1099 unmasked to 325, the first differing byte from +2 to +27, and the original's
  frame (0x1f0). Nothing is tagged, as it isn't accepted; the forms and what in the asm shows each are in its comment.
- Five things read off the original, four of them new mechanisms with a symptom file each
  (docs/symptoms/2026-11-13-1331-vc6-*):
  - the light search's NULL test, which VC6 drops for a pointer it has read through, is kept when the type is read
    through the link macro again;
  - `normal` and `tangent` are each block's own (offsets differ between the blocks; the triangles' scaled tangent is
    never stored): 222 to 94 on its own;
  - one float variable for both reciprocals and both v differences (one stored and read from memory, the other left on
    the stack until the next statement is done);
  - index0 read back through a pointer to the current index, which is the only form of over twenty that VC6 doesn't merge
    with the processed test's read of `indices[i]`;
  - smaller ones: the LTM in a local per arm and the at vector through a pointer, data assigned ahead of type in the
    declaration searches, member by member copies to the vertex, the vertex count read from the instance twice, the
    unlock loop on `i`.

**Learned**
- A scratch C file with the function's skeleton, compiled with the logging VC6 and a table of variants, answers a
  yes/no question about the optimiser (does this form merge, does this test survive) in one run for ten forms; the
  light search and the index read were both settled that way before touching the draft.
- VC6 packs stack slots by what can be live together, so a slot shared by two variables of different blocks (the
  original's `tangentType` and `processed`, `numIndex` and the last block's `numVertices`) is no sign of one variable.
- A form that matches only until an unrelated edit elsewhere in the function (the difference written in the macro's
  argument) is luck; the form that survives was the one with a reason (one variable assigned again).

**Left**
- In both triangle blocks the vertex pointer's integer instructions start one x87 instruction earlier in the original
  (after the cross product's last `fmul`, ours after its `fsubp`); the vertex statement anywhere after the cross
  product gives ours, and ahead of it gives them far too early.
- The texture coordinates' stride and type take each other's register (eax and edx) in the declaration search.
- The last block's normal copy loads two members ahead of the first store, and its zero arm stores 0xc, 0x14, 0x10.
- The scalars' stack slots differ throughout, which is most of the 325.

**Next**
- bameshop.c's `TriStripStripTris` and `SortPolygons`, then d3d9vertexdeclaration.c, palquant.c, bamatrix.c and
  bacamera.c, as the task orders them.
