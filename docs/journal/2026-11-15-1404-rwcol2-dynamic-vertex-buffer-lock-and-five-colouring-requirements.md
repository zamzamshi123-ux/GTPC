# 2026-11-15: 7f5b10 matches; colouring requirements for 80e270, 7c90d0, 761170, 7578c0 and 7c9680 (rwcol2)

**Done:** `RwD3D9DynamicVertexBufferLock` (7f5b10) MATCHES (0 against d3d9vertexbuffer.obj, try-func matches). The gap
was a priority: in VC6's first colouring pass the global CurrentDynamicVertexBufferManager's web (47) lost ebp to
vertexSize (57). Passing `DynamicVertexBufferManager[CurrentDynamicVertexBufferManager]` straight to the two
`IDirect3DVertexBuffer9_Lock` macros, which name the pointer twice, instead of through a `vertexBuffer` local gives the
global the SDK object's register. Then the inlined Destroy's hoisting and the zero's register follow (symptom
2026-11-15-1404). The form is backed only by the SDK object's bytes.

Notes added (drafts unchanged):
- 80e270 rxD3D9SubmitNode: not an overlap. The `lea edi` comes before the vertices load in the scheduler's input.
  Vertices' entry piece (84, weight 4) crosses calls and takes ebx as the last node of the fourth pass, before the
  zero's entry range. In the SDK object that piece has no register (vertices reloaded from its slot at the later
  reads), and its entry load is a round-robin scratch pick of eax.
- 7c90d0 _rpD3D9SkinGeometryReinstance: the SDK colours geometry, numStreams, resEntryHeader in that order (esi, edi,
  ebx). Here their split pieces come up in passes 6, 5 and 4, so the pass in which each range fails decides.
- 761170 _rxD3D9VertexShaderDefaultLightingCallBack: the SDK keeps `lighting` in ebx from its `= FALSE` in the atomic
  arm. Here it's in memory, so the zero's entry range follows its `prefer: ebx:2` into ebx. The requirement is
  lighting as one coloured range (prio -58 in pass 0).
- 7578c0: the SDK's geometry piece in ebx ends at the numMorphTargets tests (its call argument is reloaded from the
  slot), which frees ebx for numStreams. Ours keeps geometry in ebx up to the call.
- 7c9680: the SDK's numStreams is in edx after the stream-count if/else, which frees edi for the constant 4 and esi for
  declarationIndex.

**Next:** in a colouring draft that has a local copy of something worked out from a global, try the expression at each
use, especially inside macros that name an argument twice.
