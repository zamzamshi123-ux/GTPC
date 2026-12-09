# 2026-11-14: rwcom, RenderWare drafts whose remaining difference is term order (VC6 commute ranks)

**Done** (notes only; no draft changed its code)
- `_rpD3D9SkinGenericMatrixBlend1Matrix` (7ca330): rows as `RwV3dDotProduct((const RwV3d *)&matrix->_11, v)` go
  42 -> 22, but the macro adds z last and the SDK object doesn't on three lines, so those are flat sums. A per-operand
  bracket descent on the normals from rwsdk3's point form reaches 10 (not kept: no natural text).
- `_rpD3D9SkinGenericMatrixBlend1Weight` (7ca240): the register swap (vertices/originalNormals in esi/edx) survives
  five forms of the bone lookup; an index local gives 45 -> 38 by term order alone.
- `_rpD3D9VertexDeclarationInstWeights` (752320): the bracket classes' vectors mod 4 show no count of them can give the
  last 4 lines (a parity argument); it needs a node of a new class.
- `CameraBuildPerspClipPlanes` (7ee740): reaching corners or planes through `camera->` instead of the locals changes
  the code (65-111).
- Blend2Weights (7ca410) and MatrixBlend (7c9da0) not tried: the one-bone blends didn't give a form to carry over.

**Learned**
- Measure each bracket class's vector once and solve mod 4 before searching combinations (symptom 2026-11-14-0007).
- `RwV3dDotProduct` fixes its z term last: if the original adds z earlier, the line isn't the macro.
- Helper scripts: build/cv in the rwcom worktree (ex.py runs a function variant against an SDK object; s1m.py/cdn.py
  generate and descend over the one-bone blends' line forms; lc.py prints the last commute line per sum).

**Next**
- 752320: look for a node that moves only UBYTE4N's dst[1] temporary by an odd amount.
- 7ca330: the normal half only (point half is exact with rwsdk3's form); 10 lines with probe brackets.
