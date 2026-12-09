# 2026-11-15: four RW drafts accepted with FAKEMATCH tags (rwtag)

**Done.** Under the tagged-accept policy, every closest RenderWare draft was retried for ANY exact form against its SDK
object. Four now match the SDK object and the exe:

- 749f70 RpClumpClone: 12 unused `extern RwInt32 _rpClumpPadN;` after `_rpClumpLightExtOffset` (window 5-20), which
  moves DestroyClumpCamera's freed-constant bucket (#2606). FAKEMATCH #2663.
- 74ca90 RpGeometryCreate: the range tests read numVerts through one volatile copy, and numTriangles' size is read
  through volatile; numVerts' range is then split as in the SDK object. FAKEMATCH #2666.
- 7ffff0 _rwD3D9ImageFindFormat: `(void)height;` at the top and height passed into the palette helper; the early
  first reference gives height a range number below the image's, so its reload comes first. FAKEMATCH #2667 (the
  helper keeps #2547).
- 752320 _rpD3D9VertexDeclarationInstWeights: volatile byte reads in the D3DCOLOR and UBYTE4N remainders keep the
  SDK object's subtraction order; rwsdk3's probe bracket is dropped. FAKEMATCH #2668 (the dst copy keeps #563).

**Not reached** (notes in each draft): 816a80 (a ?: with identical arms makes dispatch a coloured range: 6 -> 4, 0
masked), 763310 (71), 75e5e0 (79), the skin blends (volatile first operands: 7ca330 42 -> 28, the term order still
sorted by rank).

**Levers:** symptoms 2026-11-15-1939-vc6-volatile-read-splits-a-range-or-keeps-a-byte-order and
2026-11-15-1939-vc6-first-reference-sets-a-locals-range-number. The variant specs are in the worktree's build/rs/specs
(rv.py from helpers/rwcol3).
