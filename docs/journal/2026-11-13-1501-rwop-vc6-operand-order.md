# 2026-11-13: VC6 operand order from the commute log (rwop)

**Done:** worked on RenderWare drafts whose first difference is x87 operand order, using VC6's commute log (#2254).
- `_rpD3D9VertexDeclarationInstV3dMorph` (753b60) matches. The scale argument is scaled in place, so its weight ranks
  below invScaleK's (60 -> 12 bytes). The x blends of USHORT2N, USHORT4N and DEC3N keep a bracket (FAKEMATCH #2265).
- `MatrixMultiply` (7f12f0) matches from #2262's 6-line form. Three more bracket pairs ahead of the pos rows renumber
  matA->pos's address temporaries, and the pos.z product is bracketed in the pos.y and pos.z rows (FAKEMATCH #2273).
- `CameraBuildPerspClipPlanes` (7ee740) goes from 25 to 11 bytes with the SDK's `RwCameraGetNearClipPlane` in the loop.
- `CameraBuildParallelViewMatrix` (7ef1f0) goes from 33 to 23 bytes. Every product now has the original's operand
  order; RwMatrixOptimize's pushes and one fstp st(0) are scheduled differently.
- `_rpD3D9SkinGenericMatrixBlend1Matrix` (7ca330): its comment now records what the log shows. It is unchanged in code.

**Learned:** with `[tv<n>+0]` operands, list the temporary numbers from the last commute line. From them, work out how
far (mod 4) the later-made group has to move, then add that many paren nodes between the two groups' first uses
(symptom 2026-11-13-1501-vc6-bracket-pairs-*). The prediction held for all three: 7ee740 needed one pair, 7ef1f0 one
before the at temporaries are made, and 7f12f0 three. A paren node can come from an SDK getter macro (`((camera)->nearPlane)`), not
only from brackets written by hand. A weight kept in a parameter's slot can be the parameter itself
(symptom 2026-11-13-1501-vc6-a-weight-*).

**Next:** 7ee740 can't be fixed by one shift. Plane 0's x and y products want the corners moved by different amounts
(2 against 0 mod 4), so the fix has to change the spacing between corner 4's x and y temporaries. 7ca330's per-line orders
differ under one macro text.
