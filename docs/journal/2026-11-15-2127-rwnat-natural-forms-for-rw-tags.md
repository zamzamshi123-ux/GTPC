# 2026-11-15: natural forms for the RW FAKEMATCH tags (rwnat)

**Done.** #2677's no-register rule (weight decides, Rule 4 drops a neighbour that loses its last register) and the
spill hook (ida/vc6spill/kit/sphook.py) were used to read what each tagged artifact does, then natural forms were
compiled against the SDK objects.

- 7ffff0 _rwD3D9ImageFindFormat: FAKEMATCH #2667 REMOVED. The true-colour arm reads `height = image->height;` first
  (before width, pixels and `alphaBits = 0`) and its row loop runs to `y < height`; the palette arm keeps reading
  height and passing it to the helper. height is then the third symbol VC6 numbers (after image and depth), which is
  what `(void)height;` gave, with code only: 0 against rwcore.lib's d3d9convrt.obj. alphaBits initialised where
  declared, or width read before height, leave the 2-line swap. The helper itself keeps #2547.
- 752320 _rpD3D9VertexDeclarationInstWeights: UBYTE4N's volatile read is not needed (0 without it, as long as
  D3DCOLOR's two stay). D3DCOLOR's are still needed (36 lines without them): the SDK object loads dst[1] and dst[0]
  into al, where VC6 folds each plain load into `sub bl, [mem]`. No cast, constant spelling, bracketing or `-=` form
  stops the fold.
- 74ca90 RpGeometryCreate: both volatile reads stand for ONE requirement. Plain, numVerts' piece over the tests and
  sizes (weight 6, prio -14) and numTriangles' piece (weight 2, prio -26) both take edx, which drops the constant 1
  of `numTexCoordSets > 1` (weight 2, prio -25; the SDK's `mov edx, 1`). The volatile reads give those pieces weight
  0 / a memory operand, so the 1 takes edx. No natural form found: VC6 folds every non-volatile copy of numVerts.
- 80e270 rxD3D9SubmitNode (226 off): `RwUInt32 primCount = 0;` gives 182 (96 masked) and the SDK's length, with the
  zero in ebx as there, but adds its own entry store of 0, which the SDK object lacks. `lockedVertices = NULL`: 197.
  So the zero's piece does want one more memory use of 0, but not from an initialiser.
- 761170 (197): where the link locals are declared changes nothing; one `lighting = FALSE` for both arms is worse.
- 816a80: its gap is a round-robin scratch pick (vc6rot), not colouring, so the weight rule doesn't reach it. Not
  retried.

Scratch: the worktree's build/rn (rv.py, fx.sh to cut one function's colour log, the s*.py variant specs).
