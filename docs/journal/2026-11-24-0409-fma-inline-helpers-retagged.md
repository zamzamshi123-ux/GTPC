# 2026-11-24: inline helpers outside their own header tagged FAKEMATCH again (fma)

**Done.** The maintainer's second ruling of the day: "inlines outside of their own .h are most likely wrong and will
impact counts in the normal build". #4033 (RenderWare, merged as 1117602df) had accepted some of those as readable;
their `FAKEMATCH` tags are back as they were before it, comments only:
- #2547: the `static __inline` helpers `sub_7ffff0_inline` (d3d9convrt.c), `sub_81e720_inline` (d3d9dxttex.c) and
  `sub_7c78a0_inline` (skind3d9.c), with no evidence the original had them;
- #2167: d3d9rendst.c's `inlined_7fcac0`, the inferred helper shared by Open and Reset;
- #2462: d3d9rendst.c's `rwD3D9SetRenderStateInline`, a `__forceinline` copy of RwD3D9SetRenderState's body;
- #2291: bacamera.c's `RwV3dScale_7ee5a0`/`RwV3dIncrementScaled_7ee5a0`, variant copies of the SDK header's macros
  (both comment blocks).

#4033's other acceptances (#2265's, #2975's and #2715's brackets, and the brackets of #2762's and #2799's sums) aren't
inlines and stay accepted. #4035 (Control, merged) accepted no inline: its sites call header inlines (GetEntryExit,
GetState, SetBodyDirtLevel) or write reads out in the function body. CONTRIBUTING.md's "Readable is enough" now has
the exception.

**Decided.** The inline kind, kept tagged for step 2: a local copy of a header inline in a .cpp or .c, an inline in
another class's header or file (GetViewMatrix in Sprite.cpp and occlusion.cpp, #3962; GenericGameStorage's bodies in
Frontend.cpp, GenericGameStorage.cpp and PCSave.cpp, #3382), a variant or unbracketed copy, and an invented static
inline helper standing in for one (#2547, #2167, #2462, #2892, #3258's RemoveTxd/RequestTxd, #2781's ScaleAllForced).
