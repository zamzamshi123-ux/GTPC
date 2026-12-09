# 2026-11-12: RenderWare under VC6, pass 5 b (rw5b)

**Done:** a pass over half of the 102 RenderWare drafts left on main (the rw5pb list, 51 drafts), starting from what
was new in the brief. Matched `_rpMatFXD3D9AtomicMatFXDefaultRender` (812ac0) by reading the effect data through
MATFXMATERIALGETDATA as Android does instead of through a local (symptom file of the same time). Fixed
`_rpMatFXD3D9AtomicMatFXBumpMapRender` (814460) to read the environment map from the second effect,
`data[rpTHIRDPASS]`, as Android's bump-env case does (the draft read data[rpSECONDPASS], the bump map's; 30 -> 29
instructions, now with the original's `add ebx, 0x18`).

A generic sweep over all 50 other drafts (block-scope declarations hoisted to the top, hoisted and split, and the
first assignments after the declarations turned into initialisers) moved none of them closer.

**Learned:** VC6 lays out early-exit blocks itself: BumpMapRender's DefaultRender fallback stays right after the tests
whether written as an early return, an else after the body, one combined condition or a goto to the end of the
function. In _rwD3D9Im3DRenderOpen the original keeps TRUE in ebp and FALSE in esi (two registers for the result),
which neither a single return nor separate returns reproduce. Notes at the top of each tried draft's comment.

**Next:** DualRender (6 instructions, a register rotation around the uvAnim call), assignindex (2, lea operand order),
DestroyVertexBuffer (4, which epilogue the not-found exit shares) and _rwTextureOpen (1 byte, lea order) are the
closest; all have had four or five passes.
