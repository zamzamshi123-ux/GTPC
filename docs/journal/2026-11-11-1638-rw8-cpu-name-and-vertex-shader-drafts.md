# rw8: _rwCPUGetCPUName, the vertex shader lighting callback and the atomic vertex shader node

## Done

- `_rwCPUGetCPUName` (80d680, #380) is a draft in cpuext.c: the brand string or the vendor's name by inline `cpuid`,
  then names by vendor, family and model. Everything but AMD's family 6 switch is the original's (new symptom file).
- `_rxD3D9VertexShaderDefaultLightingCallBack` (761170, #341) is a draft in d3d9vertexshader.c, built from
  `_rwD3D9AtomicDefaultLightingCallback`'s light walks. The frame keeps each count before its 15 lights, so they're a
  struct; the rest is the 9044 compiler's allocation.
- `_rxD3D9VertexShaderAtomicAllInOneNode` (7582f0, #341) is a draft in nodeD3D9AtomicAllInOne.c, from the atomic
  node's instancing and the sector vertex shader node. It has the 9044 bitfield decrement, so it can only be a draft.
  The vertex shader node data struct and its two externs moved from nodeD3D9WorldSectorAllInOne.c to D3D9pipe.h
  (still under `NONMATCHING`), as both nodes' drafts use them.

## Learned

- The SDK object's `$L` labels say which cases share a block, which settled the AMD switch's source.

## Next

- Still plain asm in #341: D3D9AtomicDefaultInstanceCallback (7578c0), rpD3D9GenerateVertexShader (75f0b0),
  rwD3D9CameraBeginUpdate (7f8f20), _rpMatFXD3D9AtomicMatFXDualPassRender (812d40), CalculatePerturbedUVs (8149e0),
  sub_81f360.
