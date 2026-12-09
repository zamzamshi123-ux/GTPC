# The fixed function pipeline's environment map pass

## Done

- `_rpMatFXD3D9AtomicMatFXEnvRender` (`813a10`, #341) is written from the asm and is a draft in effectPipesD3D9.c,
  with the vertex shader pass's shape (#1686) and `ApplyEnvMapTextureMatrix`'s draft. The flow and calls are the
  original's, 5 bytes short.

## Learned

- Where the vertex shader pass sets a flag for its pixel shader path and jumps on it after setting the vertex shader,
  this one returns from inside the test, as the vertex shader is set before it.
- Its original keeps every local but the pixel shader constant in dead argument slots (a 0x10 frame). cl gets to 0x14
  only with five of the six arguments copied to locals and the last pass's locals in a block of their own, so the
  draft keeps the natural arguments.

## Next

- `_rpMatFXD3D9AtomicMatFXDualPassRender` (`812d40`) is the last of the file in plain asm; its texture stage selection
  is the vertex shader dual pass's (#1686), with the card's caps tested on top.
