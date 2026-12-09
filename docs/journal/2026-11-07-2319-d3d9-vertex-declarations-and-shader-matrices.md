# 2026-11-07: d3d9's vertex declarations, vertex shader matrices and world pipelines

**Done:** part 5 of #341 (branch `chunk-341-d3d9-part5-zsrv`, on top of #956, #971, #996 and #1033): three rpworld.lib
objects whose bytes are the game's. `wrldpipe.c` (in the existing `src/RenderWare/world/pipe/p2/mbr/`) 8 of 9 more,
`d3d9vertexshaderutils.c` 8 of 16, `d3d9vertexdeclaration.c` 4 of 17: 20 match, 20 are drafts each saying what differs,
and `_rpD3D9VertexDeclarationInstWeights` and `_rpD3D9VertexDeclarationInstTangent` are still in asm.

**Learned:** the D3D9 matrices are 16-byte aligned, and cl gives a function that writes one an ebp frame as the 9044
compiler did, which matched most of `d3d9vertexshaderutils.c` and explains three of #996's d3d9device drafts (their
comments are updated). cl folds every one-bit `(flags & C) == C` into `test`, which the 9044 compiler doesn't, so the
eight functions testing `rwMATRIXINTERNALIDENTITY` that way are drafts. `while (n-- > 1)` keeps cl from unrolling a loop.
The big instancing switches inline RW's `__asm` float-to-int helper in both compilers, but cl unrolls their copy loops
and keeps the helper's temporaries in locals where the 9044 compiler reuses dead argument slots.

**Decided:** wrldpipe's three statics are `extern` (#967's family) and its `D3D9OldRestoreDeviceCallback` takes the SDK's
name over `unk_c9251c`. `D3D9MatrixInvertOrthoNormalized` is external (#457's family) so cl doesn't give it registers.
The vertex shader utilities' pointer statics stay `static`, as they matched that way.

**Next:** `InstWeights` (the first weight is what's left of 255 after the others) and `InstTangent`, then the rest of
#341: `d3d9vertexshader`, the skin and matfx D3D9 objects, `nodeD3D9SubmitNoLight` and `d3d9dxttex`.
