# 2026-11-26: d3d, the D3D9-only RenderWare tags against the SDK's own text: MACRO_START/STOP replaces #3039's join goto

**Done.** Round 4's pass over the D3D9-only tags, where libGTASA has no counterpart, using the RW SDK's text in deps/rw36
as the honesty test (its release-mode debug macros, MACRO_START/MACRO_STOP, its `static __inline` helpers,
RwRasterGetParent). #2864 was held by `l0s` and not touched.

- **#3039 (RwD3D9RasterStreamReadDDS, 81f360), the join goto: removed.** The cube map arms' `format = X; if (!check)
  return NULL; pixelFormat = Y;` is one statement macro, D3D9CUBEFORMATSET, in the SDK's MACRO_START/MACRO_STOP, used in
  all six RGB and RGBA cube arms. VC6 then keeps the X8R8G8B8 arm's copy of the check without the goto. The same macro in
  bare braces, or the plain statements, keep the R8G8B8 arm's copy (34 bytes). Name invented and marked.
- **#3039, the two label-copied tests:** unchanged. A MACRO_START clamp macro (per variable, for both, or also in the
  compressed path) is the plain form's 3199 bytes. The skip path's copy written as code, `if (levelWidth == 0) {
  levelWidth = 1; if (levelHeight == 0) levelHeight = 1; } else if (levelHeight == 0) levelHeight = 1;`, is 28 bytes off
  (26 with levelHeight's store first): only eax and edx swap on the raster->width/height loads at +86e. A lead.
- **#2167 (Open/Reset's cache clearing): unchanged, new evidence.** RWFUNCTION/RWASSERT leave empty statements in release,
  which cost the inliner 0 nodes; RWRETURNVOID() is `return;`, 1. With the clearers void, as the SDK's own
  D3D9ClearCacheShaders/Matrix are, four functions never fit: 1292 to 1299 after the caches against the 1287 to 1291
  needed, with or without closing returns in the clearers, Open and Reset. One `static __inline void` function does,
  with or without RWRETURNVOID() closings (1288 with them, whole file 0 failed). RWRETURNVOID() in every void function of
  the file makes RwD3D9SetRenderState 77, SetSamplerState 72 and SetTextureStageState 115 and fails Open, Reset and
  _rwD3D9RWSetRenderState. Not landed: one function needs `__inline` (238 nodes, two references), which the inline rule
  keeps tagged.
- **#2462 (the fog type helper): unchanged.** The compare-and-set split in two statics is 47 and 48 nodes, a
  pointer-parameter form 61, the whole body 76: none is 40 or less, so none is free. The SDK's release macros add no
  caller nodes.
- **#2892 (rwD3D9RasterCopyQuad's target walk, cl 13): unchanged.** The walks written with RwRasterGetParent (one or both
  walks, either test order, a first step through the macro) are the plain walk's 578 bytes: cl 13 folds the brackets.

**Learned.** See docs/symptoms/2026-11-26-0159-*: a MACRO_START/MACRO_STOP statement macro changes which copy VC6's
cross-jumper keeps; an empty statement costs 0 inliner nodes, `(void)0` 2, `do { } while (0)` 7.

**Next.** #3039's skip path: the 28-byte written-out copy, an eax/edx choice on two loads. #2167: whether the maintainer
accepts the SDK's own `static __inline` style for a .c file's static (rwplcore.h:487, 515) as the form the SDK
conventions point to.
