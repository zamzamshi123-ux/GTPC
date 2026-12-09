# rw8: _rwD3D9CameraBeginUpdate

## Done

- `_rwD3D9CameraBeginUpdate` (7f8f20, #341) is a draft in d3d9device.c: the view and projection matrices, then
  `_rwD3D9CameraClear`'s window and camera texture handling (the same code, with the render targets set instead of
  cleared), the viewport and `_rwD3D9BeginScene`. The SDK object's relocations name the globals
  (`_RwD3D9ActiveViewProjTransform` is the one set to NULL).

## Learned

- cl inlines `_rwD3D9BeginScene` here but not the `_rwD3D9TestState` inside it, which the original also inlines: that's
  most of the 0x187 bytes the draft is short by.
- `_rpMeshSize`'s `push esi` / `test edx, esi` / `pop esi` isn't the crack's: the Steam exe and the SDK's bamesh.obj
  have the same bytes, so it's the 9044 compiler's own code.

## Next

- Still plain asm in #341: D3D9AtomicDefaultInstanceCallback (7578c0), rpD3D9GenerateVertexShader (75f0b0),
  _rpMatFXD3D9AtomicMatFXDualPassRender (812d40), CalculatePerturbedUVs (8149e0), sub_81f360.
