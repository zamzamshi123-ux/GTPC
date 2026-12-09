# The vertex shader pipeline's environment map and dual passes

## Done

- `_rpMatFXD3D9VertexShaderAtomicEnvRender` (`816310`) and `_rpMatFXD3D9VertexShaderAtomicDualRender` (`816a80`),
  #341, were the last of matfx's vertex shader passes in plain asm. Both are written from the asm and are drafts in
  effectPipesD3D9.c.
- The dual pass is 8 bytes short of the original: everything matches but a NULL test cl drops (symptoms file) and two
  registers right after it. The environment map pass has the original's flow and calls, but another frame and
  registers.

## Learned

- Locals declared at the top get slots of their own where the same locals in a late block go into dead argument slots
  (symptoms file). With that and #563's copy of `dispatch`, the dual pass's frame is the original's.
- cl drops `if (p != NULL)` when `p` was just read through; the 9044 compiler keeps it (symptoms file).
- The environment map pass shares slots more than cl does: its last pass keeps three locals in the slots of arguments
  cl still has live, and neither copies of the arguments nor declaration order or scope got cl there.

## Next

- The fixed-function `_rpMatFXD3D9AtomicMatFXEnvRender` (`813a10`) and `_rpMatFXD3D9AtomicMatFXDualPassRender`
  (`812d40`) are still plain asm; the dual pass's selection of texture stages is the same as the vertex shader one's.
