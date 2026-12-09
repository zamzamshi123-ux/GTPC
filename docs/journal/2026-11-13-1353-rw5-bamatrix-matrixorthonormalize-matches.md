# 2026-11-13: rw5, bamatrix.c: MatrixOrthoNormalize matches; d3d9vertexdeclaration.c's tangent instancer read and left

Task: the step-1 files rw4 didn't reach. Claimed on #362 (7f1930 only) and #341 (754e20 only, released unchanged).

**Done**
- `MatrixOrthoNormalize` (7f1930, 976 bytes) matches and is accepted. Only its frame was left (0x34 against 0x3c):
  the three reciprocal lengths and the three dot products are the members of the two vectors Android's text declares
  and never uses (`RwV3d vInner, vOuter;`). No FAKEMATCH tag: the original's 12 bytes at `[esp+34h]`, with the third
  member never stored and nothing in the dead argument's slot, are a vector
  (docs/symptoms/2026-11-13-1353-vc6-floats-in-frame-slots-*). Which vector holds which isn't shown; either way round
  and one vector for both give the same bytes.
- A count for the drafts this task lists, with registers masked (instructions ours/original, sequence and multiset
  difference masked, sequence unmasked): InstWeights 752320 622/618 63 94 55; InstV3dMorph 753b60 755/754 46 91 126;
  InstTangent 754e20 323/316 93 61 330; RwPalQuantResolvePalette 80af60 398/410 121 40 328; assignindex 80b5d0
  122/122 0 0 2; addvolume 80b730 166/165 11 3 14; RwPalQuantMatchImage 80bf20 423/427 40 42 46; MatrixMultiply
  7f12f0 115/115 22 20 22; _rwMatrixIdentityError 7f1590 66/66 44 12 43; RwMatrixRotateOneMinusCosineSine 7f1d00
  212/212 13 2 13; CameraSync 7ee5a0 135/135 9 4 9; CameraBuildPerspClipPlanes 7ee740 592/592 24 12 24;
  CameraBuildParallelViewMatrix 7ef1f0 117/117 19 16 19; _rwD3D9RasterSetFromImage 8001e0 536/538 161 124 408;
  _rpD3D9SkinVertexShaderAtomicRender 7c8060 453/452 19 21 58; RpTriStripMeshTunnel 75b780 319/314 55 39 145.

**Read and left**
- `_rpD3D9VertexDeclarationInstTangent` (754e20): its calls are the original's on both sides now (InstV3d out of
  line), so there is no inlining question left in it; the original walks indices[n + 1] in ebp and indices[n + 2] in
  edx where ours has ecx and ebx, and its frame has one slot more. The order of the three index reads in each arm, and
  the third index's minVert added after the strip's two arms (the original reads minVert again there), don't improve it.
- `_rwMatrixIdentityError` (7f1590): the original copies the nine off-diagonal elements and pos.x into float locals
  with integer moves, keeps the three `- 1` terms and pos.y, pos.z on the x87 stack, and adds the four sums in the
  order x, w, z, y, each worked out as it is added, with the terms read from memory ahead of the ones on the stack.
  Twelve const float locals summed in one expression in four orders are no closer than the lines here (45 to 54
  against 44).

**Learned**
- A masked difference of two instructions with 161 unmasked is a frame question, and the frame's layout answers it:
  which bytes are next to each other, which are never touched, and what is missing from the arguments' slots.
- Unused declarations in Android's text are worth reading as the original's variables.

**Next**
- Step 2's `_rwD3D9RasterSetFromImage` (8001e0) and `_rpD3D9SkinVertexShaderAtomicRender` (7c8060); zsrv holds
  7578c0. The x87 operand order drafts (bamatrix.c's and bacamera.c's) are what zsrv's commute logging (#2254) is for.
