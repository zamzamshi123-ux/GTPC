# 2026-11-13: rw2, d3d9rendst.c with VC6's inliner logged: Open, Reset and SetSurfaceProperties match

Task: use the logging VC6's inliner lines (PR #2117) on the RenderWare drafts that differ in what VC6 inlines, closest
first. Claimed d3d9rendst.c's drafts on #341.

**Done**
- `_rwD3D9RenderStateReset` (7fd100), `_rwD3D9RenderStateOpen` (7fcac0) and `RwD3D9SetSurfaceProperties` (7fc4d0) match
  (529, 421 and 243 instructions off in rw1's table). `_rwD3D9RWSetRenderState` (7fe420) stays a draft, with the
  arithmetic in its comment.
- The log gave the sizes (Open 982, Reset 1087, `RwD3D9SetRenderState` 76, `RwD3D9SetSamplerState` 71) and the
  original's counts gave the budgets those need: 1287 to 1291 in Open and 1444 to 1514 in Reset, against 1964 and 2174.
  A statement moved into an expanded callee costs the budget three times its size, and the two functions' common start
  is 237: as a function of its own, `static __inline`, both budgets land in their windows (Open with `stage != 0`, 2
  units). The inlining then came out as the original's in both, and the registers with it.
- What was left was ordinary: `stage` signed, `LastMaterialDiffuse` and `LastMaterialAmbient` floats (which also
  fixed `RwD3D9SetSurfaceProperties`), the material cache's stores after the memset, one store ahead of its call, and
  in `RwD3D9SetSurfaceProperties` the stores in source order and a `RwReal diffuse` local in its last branch.
- FAKEMATCH #2167: the common function's placeholder name, its extent and `__inline`, and `stage != 0`. Other forms have
  the same sizes and the binary can't tell them apart.

**Learned** (docs/symptoms/2026-11-13-0717-*, three files)
- Two callers that share a start and expand fewer calls than ours: the start is a function of its own.
- A function of 175 or more is offered for expansion only if it's `__inline` or a static with one caller, which narrows
  what 2026-11-13-0349 says.
- A global zeroed with the memset's `eax` beside floats is a float.

**Not done**
- `_rwD3D9RWSetRenderState`: the budget before `_rwD3D9RenderStateTextureAddress` has to be 493 to 568 and ours is
  1498. The fog enable, colour and density cases as statics leave 688; the fog type case can't be one. No form found
  whose sizes fit unpadded.
- The other files in rw1's list (`RpGeometryStreamRead`, `TextureDefaultRead`, the MatFX getters,
  `_rwD3D9RasterSetFromImage`) weren't reached.

**Next**
- For each of those: run the log, take the budget the original's calls need, and look for the statements or the helper
  that make up the difference, as here. #967's five statics (`rwD3D9RenderStateZWriteEnable` and the others) can be
  static again once `_rwD3D9RWSetRenderState` leaves them out of line by budget.
