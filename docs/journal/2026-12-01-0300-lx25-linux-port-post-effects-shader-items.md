# 2026-12-01: Linux port: PC's post effects on an X8R8G8B8 front buffer, shader items 1, 6, 8 and 9 (lx25, #4453)

The user's ruling (2026-11-30): prefer PC's own code. Port code only; nothing in `src/`, the matching builds untouched.

**Where the post effects stood.** `CPostEffects::Render` is PC's and was already compiled as it is; since #4645 the
camera goes into its front buffer on the GPU. Every effect was forced in turn, at 13:00 and 01:00, with a debug switch
(not committed: `LX25_SEQ` in `Render`, a cutscene and movie skip, the clock held), in play at Grove Street: the colour
filter, night vision (green, grain), infrared vision (heat objects red, `SetFilterMainColour`'s `rwBLENDDESTALPHA`),
grain, heat haze, the underwater ripple and tint, the speed blur (`SpeedFX` at speed 1, the on-foot camera's
`SpeedFXDisableForThisFrame` overridden), the darkness filter and radiosity. All drew, through PC's own Im2D passes.

**What wasn't D3D9's: the front buffer's format.** `CPostEffects::RasterCreatePostEffects` asks for a camera texture
with the default format. D3D9's is X8R8G8B8 (`d3d9raster.c`: `rwRASTERFORMAT888` at 32 bits, no alpha); RWMBR's
was 8888, and `OpenGLCopyCameraToTexture` made an 8888 texture of its own for the copy, which took the back buffer's
alpha (PC's back buffer is A8R8G8B8 too, `d3d9device.c`, so that alpha is real: translucent and alpha-tested pixels
leave less than 1, measured 0.45 at the least). Two differences from PC followed:

- the colour filter adds `texture × colour` at `rwBLENDSRCALPHA`, the texture's alpha times the colour's: where the
  back buffer's alpha was below 1 (the blue marker cone's translucent top, foliage edges) it added less. D3D9's
  StretchRect into an X8R8G8B8 surface leaves an alpha of 1;
- an 8888 texture turns on blending by itself (`rasExt->alpha`, `_rwD3D9RWSetRasterStage`); PC's X8R8G8B8 doesn't, so
  a pass with vertex alpha off (`Radiosity`'s) draws opaque on PC.

Now (`PC D3D9:`): a camera texture's default format is 888 at 32 bits (`baintogl.cpp`; 8888 asked for is still
taken), so `rasExt->alpha` is 0, and the copy goes into the camera texture's own render target texture, which is
`GL_RGB` (RWMBR's `TCT_RGB_565` target, a `GL_RGB` texture): its alpha samples as 1. Camera textures used as render
targets (the real-time shadow) keep the same texture as before; CJ's shadow still draws. The CPU copy (no
`glBlitFramebuffer`) takes 8888 into 888 too and writes 255 into the X byte: checked with the blit switched off for a
run (same frames, 23.6 fps).

**PC's `Radiosity` draws nearly nothing**, on PC too: its quads are two vertices each, drawn as one triangle strip, so
nearly every triangle is degenerate (the downsample's corners all lie on one diagonal), and `pe_bRadiosity` is off in
PC's `stream.ini`. Forcing it changed 0.25% of a frame's pixels. Not changed: it's PC's code.

**Shader items** (docs/linux-port.md's Android differences, `PC:`):

- 1, the 2D "gamma" boost: `emu_GammaSet` is empty (PC's game never called it) and the shader line is gone;
- 6, the mip LOD bias: `texture2D(Diffuse, Out_Tex0)` with no bias (D3D9's `D3DSAMP_MIPMAPLODBIAS` stays 0 on PC;
  Android's was -0.5, -1.5 with enhanced detail). Textures at a distance are a little softer, as on PC;
- 8, detail textures and the water detail shader: `emu_TextureSetDetailTexture` and `emu_SetWater` set nothing (PC has
  no texture database and its `CWaterLevel` never calls them), and the shaders lose both branches;
- 9, the Mali, Tegra, Adreno and low-memory branches: desktop caps forced (24-bit depth, packed depth-stencil, RGBA8
  render targets: GL ES 3.0's core), no Qualcomm hints, the desktop polygon offset. Before, a driver without S3TC was
  taken for a Mali (its CPU triangle-strip path).

**Verified** offscreen on the RX 5700 XT (SDL's offscreen EGL, `/dev/dri` bound, bwrap with its own `/dev`, no udev, a
private `/tmp`, no network, null sound), `GTASA_PORT_PLAY=1`, 800x600, `GTASA_PORT_SCREENSHOT` frames of every effect
before and after, day and night (PNGs in lx25's scratch). Not compared with the Windows exe (#4464).
