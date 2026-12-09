# 2026-11-30: (mrwd) magic numbers: RenderWare's D3D9 driver (#4550, part of #4452)

## Done

- d3d9 states, offsets and sizes by the SDKs' own names:
  - d3d9rendst.c's cache sizes are `D3DRS_BLENDOPALPHA + 1`, `D3DTSS_CONSTANT + 1` and `D3DSAMP_DMAPOFFSET + 1`
    (d3d9types.h). The driver's anisotropic filter mode, 7, is `rwFILTERLINEARMIPLINEAR + 1` (rwplcore.h).
  - d3d9device.h's adapter name is `MAX_DEVICE_IDENTIFIER_STRING` long (d3d9types.h; the old comment said d3d9.h
    lacked it).
  - The Im3D vertex declarations' offsets are `offsetof` the vertices they describe: `RwIm3DVertex` (rwcore.h) and
    the node's own `_rwD3D9Im3DVertexTex`/`NoTex`.
  - palquant.c's splice table is `1 << RWPALQUANT_MAXDEPTH` long (rwcore.h), and its `+ 7` is
    `RWPALQUANT_MAXDEPTH - 1`.
- Invented, each marked `real name unknown`:
  - palquant.c: the tree's 4 bits and 16 branches a level, the default depth 6, the red and blue weights and their
    inverses, and the node free list's block size;
  - D3D9pipe.c: the default render callback's texture and material colour flags, and its "none yet" 0x80000000;
  - D3D9lights.c: the lists' growth steps, a new light's quadratic attenuation, the "no limit" light count and the spot
    cone's margin;
  - d3d92drend.c (texture memory needed for the driver's own Im2D buffer), d3d9vertexbuffer.c (free list block sizes),
    d3d9vertexdeclaration.c (the tangent's determinant epsilon), d3d9convrt.c (palette sizes 16 and 256),
    d3d9vertexshader.c (the shader versions 10/20/25 and the 256-constant cap).

## Learned

- `offsetof` and `enum + 1` give the same constants, so the stores and array sizes keep their bytes.

## Next

- d3d9dxttex.c (DXT block arithmetic) is left; it was held by #4552 when this started.
- d3d9vertexshader.c's `_rxD3D9VertexShaderConstants[128]`, its effects' constant counts and the fog's log2(e); the
  all-in-one nodes' `- 10` constant margin and 20-entry declarations.
- Left as format arithmetic: pixel channel shifts and masks, the D3DDECLTYPE normalisation scales (255, 32767, 65535,
  511), depth cases, 0xff alpha and 0xffffffff colours and masks, and the D3DDECL_END entries.
