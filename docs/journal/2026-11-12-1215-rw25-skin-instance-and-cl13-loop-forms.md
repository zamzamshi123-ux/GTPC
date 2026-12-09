# 2026-11-12: the skin plugin's D3D9 instance and two cl-13 loop forms under VC6 (rw25)

Looked for drafts in src/RenderWare/driver/ and plugin/ still carrying a cl-13 form. No `__forceinline` helper is
left there but d3d9dxttex.c's, whose plain-static form rw5b/rw6b/rw7 already measured, so went for loops written for
cl 13 instead.

**Done**
- `_rxD3D9SkinInstance` (7c8d60, skind3d9instance.c) matches and is accepted: the vertex stream loop a plain for (the
  do/while was a cl-13 FAKEMATCH that never got an issue), `numMeshes` a `RwUInt16`, the header worked out again from
  resEntry after the stream loop and before the triangle-list test, as the original reloads it. The Unlock reads
  through a copy of the header from before those (FAKEMATCH #1973, new).
- `_rpD3D9SkinGenericMatrixBlend2Weights` (7ca410, skind3d9generic.c), still a draft, closer: a plain for loop with
  matrixWeightsMap stepped in its increments gives the original's prologue and loop foot.

**Learned**
- docs/symptoms/2026-11-12-1215-vc6-a-pointer-worked-out-again-into-its-slot-is-a-reassignment-in-the-source.md
- docs/symptoms/2026-11-12-1215-vc6-a-cl13-do-while-behind-a-test-is-a-for-loop.md

**Left**
- `_rpD3D9SkinGenericMatrixBlend2Weights`: 90 instructions off, the float sums' term and operand order, and vertices
  and normals in each other's places. A coordinate search over each macro use's product brackets, operand order and
  term order got 88 at best (notes at the top of its comment).
- `_rpD3D9SkinGenericMatrixBlend` (7c9da0): the same float order, and the original walks the weights through a pointer
  to w2 (`lea edi, [eax + 8]`); not changed.
