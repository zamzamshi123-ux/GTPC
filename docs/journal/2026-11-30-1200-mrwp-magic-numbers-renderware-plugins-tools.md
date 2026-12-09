# 2026-11-30: (mrwp) magic numbers: RenderWare's plugins and tools (#4550, part of #4452)

## Done

- The SDK's public headers (rpskin.h, rphanim.h, rpmatfx.h, rpuvanim.h, rtanim.h, rtslerp.h, rtbmp.h, rtpng.h) and
  Android's RWMBR have no names for any of these, so every new define is invented in RenderWare's style and marked
  `real name unknown`:
  - skin.h: `rpSKINMAXWEIGHTS` (4, RwMatrixWeights' four) and `rpSKINMAXBONES` (256, a bone index is a byte: the
    used-bone list and the matrix cache);
  - skind3d9.h: `rpSKIND3D9CONSTANTSPERBONE` (3, a bone matrix's vertex shader constants) and
    `rpSKIND3D9RESERVEDCONSTANTS` (12, the constants _rpSkinD3D9CreatePlainPipe leaves out of maxNumBones); skind3d9.c's
    `rpSKIND3D9NOOFFSET` (0xff, the offsets before the first mesh) and `WEIGHTONEBITS` (skind3d9generic.c's, 1.0f's
    bits);
  - stdkey.c: `rpHANIMSLERPEPSILON` (0.001) and `rpHANIMKEYFRAMESTREAMREALS` (8 streamed reals per key frame);
  - effectPipesD3D9.c: `MATFXD3D9DUALPASSSTAGES` (3 texture stages for the dual pass in one go);
  - rtanim.c: `rtANIMMAXINTERPOLATORS` (16); rtslerp.c: `rtSLERPNEARLYZEROCOS` (0.99999);
  - rtbmp.c: the read buffer (1024), the header read after the marker (14), the compression codes (Windows' BI_RGB,
    BI_RLE8, BI_RLE4) and the RLE8 escapes.

## Learned

- The skin's bone constants are a stride of three `RwV4d`s everywhere (the matrix cache, the shader constant offsets,
  the remap table and maxNumBones), so one define covers skind3d9.c, skind3d9instance.c and skind3d9pipesshared.c.

## Next

- Left as they are: the compiled pixel shader tokens (effectPipesD3D9.c), the `+ 15 & ~15` alignments, the stream
  sizes written as `sizeof(...) * n`, D3DVERTEXELEMENT9 buffer sizes and strides next to their D3DDECLTYPE, byte
  packing (skinInfo, matrix indices), uvanim's matrix component indices, degree conversions (rtquat, uvanim's param),
  image depths, and BMP's header field offsets.
- uvanim/stdkey.c waits for x6c's #4552.
