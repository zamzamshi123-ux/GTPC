# 2026-11-13: rw3, effectPipesD3D9.c: three of the five render drafts match, from the original's block order

Task: RenderWare's largest drafts, effectPipesD3D9.c first (five, 12.3 KB). Claimed on #341.

**Done**
- `_rpMatFXD3D9VertexShaderAtomicEnvRender` (816310, 1904 bytes), `_rpMatFXD3D9AtomicMatFXEnvRender` (813a10, 2144) and
  `_rpMatFXD3D9AtomicMatFXBumpMapRender` (814460, 1408) match and are accepted. No FAKEMATCH.
- What they needed was the source's statement order, read off the original's block order
  (docs/symptoms/2026-11-13-1006-vc6-pulls-*):
  - the palette test a statement of its own after the textures are set, under `useBaseTexture &&`;
  - the three ways written `if (!usePixelShader && !useMultitexture) { draw } else if (usePixelShader) {...} else {...}`,
    and the blended pass after it under the same test again, with no `return`;
  - the fixed-function one with the pixel shader path under a `usePixelShader` flag like the vertex shader one's,
    which VC6 threads away entirely;
  - the shinyness packed into the colour in place and tested with `<` (-vc6-a-value-packed-back-*);
  - BumpMapRender: the default render as the `else` of `if (bumpTexture != NULL)`, the plain pixel shader draw written
    in both places it's reached from, and `zWriteEnable` declared with the lock's locals (-vc6-packs-the-frame-by-block-*).
- `_rpD3D9GetVertexShader`'s declaration in the file is no longer under `#ifdef NONMATCHING`, as a matched function
  uses it.

**Learned**
- VC6 has cl 13's `pull`: a jump's target, when it's later and not fallen into, is laid out behind the jump as far as
  its own first jump, and what was in between moves down. With jump threading through known flags that's enough to
  read a function's statement order from where its out-of-line blocks are. The earlier passes had tried the else arm
  every way round (an inverted test, nested ifs, a flag set first); none moves it, as it's the statement *after* it
  that differs.
- A second data point in a sister function is worth more than variations: the vertex shader render keeps its two
  flags in memory, which showed what the fixed-function one's threaded tests had been.

**Left**
- `_rpMatFXD3D9VertexShaderAtomicDualRender` (816a80): still 6 bytes (the eax, ecx, edx rotation at the UV animation
  matrix). The uvAnim test as a statement after the if/else loses the NULL test again (663 lines off), so the
  re-read through `MATFXMATERIALGETDATA` stays.
- `CalculatePerturbedUVs` (8149e0): read only. Its start differs in source order: the original calls `RwFrameGetLTM`
  before it pushes the other arguments of the light's transform (a local for the matrix), keeps the light and its
  type from the search loop and tests them after it, and pushes ebx, ebp and edi only after the frame's test.

**Next**
- The same reading for the other drafts whose comments say a block is "out of line" or "at the end" in the original.
