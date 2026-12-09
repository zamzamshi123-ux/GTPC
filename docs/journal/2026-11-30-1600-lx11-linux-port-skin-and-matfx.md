# 2026-11-30: Linux port: skin2's and matfx's pipelines on RWMBR's; CJ and the peds draw whole (lx11, #4450)

**Done:**

- Android's `RWMBR/SDK/plugin/skin2/mbr` (`skinmbr.cpp`, `x86matbl.cpp`) and `plugin/matfx/mbr` (`effectPipesMBR.cpp`,
  `matfxplatform.h`) copied into `port/linux/renderer/RWMBR/SDK` with their layout (Android at eab64cba). PC's
  `rpskin.c`, `skind3d9plain.c` and `rpmatfx.c` stay and call the platform functions by name; the shims for
  `plugin/skin2/skin.h` and `plugin/matfx/effectPipes.h` include PC's own headers inside `extern "C"`, so the copies
  work on PC's `RpSkin`, `SkinGlobals` and matfx data (PC's D3D9 platform structs have Android's fields under PC's
  names: `lastHierarchy`, the four pipeline slots; no platform `maxWeights`, `vertexMaps.maxWeights` stands for it).
  `rwmbr_pipes.cpp` answers `_rpSkinD3D9CreatePlainPipe` (PC's plain pipe, which `skind3d9plain.c` makes the generic
  skin pipeline of) with skinmbr's GPU-skinned pipeline and the default render callback, as PC's has; the matfx and
  skin2 stand-ins in `render_null.cpp` are only for the null renderer now.
- `PC:` edits in the copies: `_rpSkinInitialize` is PC's (weights sorted, used bones sorted), no native skin;
  matfx's environment map at every effects setting and not for a shinyness of 0, as PC's; the shaders'
  `SHADERFLAG_ENVMAP` (only matfx uses it in the port) adds the map times the shinyness at the camera-space normal
  through PC's texture matrix (D3D9's `D3DTOP_MULTIPLYADD`, `ApplyEnvMapTextureMatrix`), where Android mixed it in at
  a reflection vector.
- Why CJ still had no arms with skinning in: his skin is the clothes builder's blend of the player's TXD textures,
  which are `D3DFMT_X8R8G8B8` (format 888, alpha flag 0) with an X byte of 0. Two driver differences from D3D9:
  - Android's reader gave X8R8G8B8 alpha, and #4449's 32-bit 888 → 8888 made every such raster 8888, so its X byte was
    alpha-tested away. A 32-bit 888 raster now stays 888 (no alpha, as `_rwGLHandleBlend` and the sprite code read it)
    with 4 bytes a pixel stored as RGBA 8888 (`GetRQFormatForRaster`, the lock's pixel size, the stride, the raster
    clear), and X8R8G8B8 takes the TXD's alpha flag (`texcreate.cpp`).
  - RWMBR keeps no pixels after a texture is uploaded (`rwRASTERMAINTAINCPU` was 0), so the builder's locks read
    garbage: CJ's arms came out black. D3D9's managed textures can always be read back, so every texture raster keeps
    its pixels: `rwRASTERMAINTAINCPU` is 0x40, a bit PC's 8-bit `privateFlags` doesn't use (0x01 gamma, 0x02-0x20 the
    locks), set in `_rwOpenGLRasterCreate` for textures; the TXD reader keeps level 0 of uncompressed textures.
- Cars: once matfx's pipeline drew, their DFFs' environment maps (shinyness 1) washed them out. PC never draws them
  with matfx: `CCustomCarEnvMapPipeline::CustomPipeAtomicSetup` sets their pipeline to the car pipeline's. The
  stand-in now does too (`ObjPipeline`, NULL until #4451: the default pipeline, as before).

**Verified** on Xvfb (Mesa llvmpipe), windowed 800x600, `GTASA_PORT_PLAY=1`, `GTASA_PORT_SCREENSHOT` at frames
1500-2300 of five runs: the intro cutscene's cops draw with their arms (skinned), CJ draws whole with his blended skin
and the vest over it, cars as before; the matfx environment pass ran on car DFFs before they went to their own
pipeline; no other env-mapped matfx surface was in the frames reached. #4601's crash still ends each run about
2,400 frames in. The `-DGTASA_PORT_RENDERER=null` build still builds. Nothing in `src/` changed.

**Left:** matfx's environment map frame, bump map and dual passes in PC's forms, and a non-car env-mapped surface
checked against the Windows exe (#4615); the skin's specular ×0.125 (shader item 3, #4453); a raster with
`rwRASTERFORMATAUTOMIPMAP` makes its mips over its kept level-0 pixels on a write unlock (Android's in-place mip
loop; before, the pixels were dropped anyway, #4579); #4601's crash.
