# 2026-11-13: rwnum, RenderWare drafts whose difference is an operand order

**Done**
- Diffed every RW draft against its SDK object (rwcore/rpworld/rpskin/rpmatfx.lib, extracted with arx.py) and took the
  ones that differ in an add's or lea's operand order or base/index.
- `assignindex` (80b5d0) and `addvolume` (80b730) match: the origin's components read into named locals before width,
  so VC6 numbers them below width and sorts width first (symptom 2026-11-13-2129).
- `_rpD3D9SkinVertexShaderAtomicRender` (7c8060): 49 -> 15 lines off the SDK object (2 with registers masked). The
  constants' sum in one statement with the call, the byte initialisers in the original's store order, and a second
  counter for the RLE loop (the original copies numRLE into the counter inside the if). Left: meshRLECount's and the bone
  offset's scratch registers swapped.
- `_rwD3D9RasterSetFromImage` (8001e0): 79 -> 37 lines (30 -> 9 masked). The compressed flag read through
  RASTEREXTFROMRASTER(raster) makes VC6 keep rasExt itself in edi, as the original does (#1950's macro effect); image
  set after that test; the lock flags initialised first; `raster != raster->parent`.

**Left as they were**
- `RpSkinCreate` (7c75b0): the add order follows the size's register (spilled in the original); no form of the sums
  moves it. `_rpWorldPipelineOpen` (75e310) and `_rwD3D9DecompressDXT3` (81ea70) are allocator cases, not operand
  order. `CameraBuildPerspClipPlanes` (7ee740): reordering its corner loop makes VC6 stop with no object and no
  message (note in its comment). 7ef1f0 and 7ed670 are scheduler cases (#2296), and 7c90d0, 81e720 and 761170 differ
  by far more than an operand order: not taken.

**Learned**
- A call outranks a product in VC6's operand sort, so `n = f(); n += b * 3;` and `n = f() + b * 3;` give different
  lea/add forms.
- To get a named local ahead of a value read through a pointer, the read has to become a named local too (C2
  temporaries rank 64 times their number).
- Helpers: SDK objects under the worktree's build/sdkobj/<lib>/, variants via build/sw/py/vr.py (sdkreg's, repointed).
