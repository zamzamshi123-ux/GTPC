# 2026-11-13: rwsdk2, more RenderWare drafts against the SDK's own objects

**Done**
- Extracted every SDK library into `build/sdkobj/` again (`.wt/sdk` is gone) and re-ran #2312's triage
  (`helpers/rwsdk2/`, see its README) against main after #2314.
- `MatFXMaterialStreamRead` (811410) matches. The SDK object works out the bump map data pointer at the top of the
  bump map case, before the coefficient is read (Android reads it after the textures). Moving that one statement
  took it from 173 instructions off to none. It keeps #2312's forms for VC6's inline budget, which are now
  FAKEMATCH #2316: the replay needs the function's inliner size to be 515-527, and Android's form is 488.
- `MatFXMaterialCopy` (810d20): 107 -> 102. RWRETURN's bracket on the env map coefficient getter gives the original's
  `fld`/`fstp` copy (symptom 2026-11-13-2130). Left: the UV transform arm (the SDK object keeps the getter's two
  pointer tests and gives the locals slots of their own), srcMaterial's register and the frame.
- `RpTriStripMeshTunnel` (75b780): 171 -> 69 (62 -> 21 masked), with every call now the SDK object's.
  `_rpTriStripTunnelEdges`' toggle is now an if/else, rw4's form for the budget. numTunnels is zeroed ahead of the pow
  call and again at the end of each pass, as the SDK object's two zero stores before `call _pow` and its loop's
  trailing zero show. Left: the SDK object reads mesh and tunnelData from their slots in the loop.
- `_rwD3D9RasterSetFromImage` (8001e0): 79 -> 78 (`raster != raster->parent`). The SDK object loads three byte
  fields into al before testing them, which nothing else in its file does. "Head 2" in the note means: flags zeroed
  first, rasExt assigned after them, image assigned after the compressed test.
- `_rwD3D9RWSetRenderState` (7fe420), code unchanged, with a new note on the inline budget. The fog enable, colour and
  density cases as static setters, plus RENDERSTATESETCHANGED without its do/while, give 21 of the SDK object's 22
  calls (366 -> 200 off). The replay then wants the function's body at 537-572 against 637.
- `PlaneSectorStreamRead` (763310), code unchanged, with a note: the SDK object has one bad-version error block for
  all four arms. Per-arm error blocks merge pairwise instead.
- Looked at without a change: `_rwStringStreamFindAndRead` (80a510; `break` after the bad-version error gives the same
  code) and `_rwD3D9ImageFindFormat` (7ffff0; the depth's register decides the threading, so it's allocator work).

**Learned**
- The SDK object can show where a statement sits in PC's revision when Android's doesn't, as 811410's bump map
  pointer did. Diff the SDK object against ours side by side before any budget work: one misplaced statement can
  account for most of a draft.
- The SDK object's stores of 0 ahead of a call put the source's zero assignments ahead of that call (VC6 doesn't move
  stores across calls), and a zero store at a loop's bottom is a reset at the end of the loop body.
- RENDERSTATESETCHANGED's do/while is ours, not the SDK's. Without it, every other function of d3d9rendst.c still
  compiles to the SDK object's code, so its 5 nodes per use are free to drop if 7fe420 needs them.

**Next**
- 7fe420: find 65-100 fewer body nodes with the three fog statics. The linear fog block is 48 of them.
- 75b780: what makes the SDK object read mesh and tunnelData from their argument slots in the loop.
- 811410's FAKEMATCH #2316: a form with evidence that brings the function's size to 515-527.
