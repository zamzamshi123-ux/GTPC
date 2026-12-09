# 2026-11-30: Linux port: the world no longer runs at half speed (lxp, #4645)

**What the user saw:** the GL ES build on Wayland, radeonsi, RX 5700 XT, windowed at 2560x1440: the world "waaaay too
slow".

**Which slowness:** a low frame rate, not a slow clock. `GTASA_PORT_RATE=1` (new, osw_linux.cpp) printed, in play on
Xvfb (llvmpipe) and offscreen on the user's own RX 5700 XT (SDL's offscreen EGL driver, `/dev/dri` bound in bwrap, no
window): 7-8 fps on both, with the game's clock at 1000 ms a real second. A frame took ~130 ms, but `CTimer` caps the
time step at 3 (60 ms), so the world moved 60 ms per 130 ms frame: under half speed. At 2560x1440 the cost below
grows with the rows, so it was worse on the user's screen.

**Why:** the main thread waited on the render queue 97% of the time (1,000 ms of each second), the GL thread was
mostly asleep, and no thread was busy (1.4 of 24 cores). Counting the queue's flushes: 9,600 a second, all from
`emu_glReadPixels`'s two flushes, 600 calls a frame. `CPostEffects::Render` copies the camera into its front buffer
every frame (`RwRasterRenderFast`); RWMBR's `OpenGLLockAndCopyRasters` locks the camera, whose lock reads it back one
`glReadPixels` a row, each row a full round trip to the GL thread (whose idle loop sleeps 30 us between polls), then
the front buffer's texture is uploaded again on the unlock. The GPU was idle: it is a latency problem, the same on any
hardware.

**Done** (port code only, nothing in `src/`):

- `basprigl.cpp` (`PC:`): `OpenGLCopyCameraToTexture` copies a camera into a texture raster on the GPU: a new queue
  command, `rqTextureFromBackBuffer` (`RenderQueue.h`, `RQCommands.inl`, the command arrays sized `RQC_MAX`;
  `RQTexture::CopyFromBackBuffer` and its handler in `RQES2Texture.cpp`), blits the back buffer into the texture
  through a framebuffer of the port's (`PortRendererBlitFromBackBuffer` in `rwmbr_os.cpp`). Same pixels as the CPU
  copy: matching formats, the clip to the destination's parent (#4637), the texture's first row the camera's top one.
  The texture is made once as the unlock makes it. Without `glBlitFramebuffer` (GL ES 2.0 only), or a locked
  destination, the CPU copy runs as before.
- `osw_linux.cpp`: `GTASA_PORT_RATE`.

**Verified:**

- the copy: a temporary check (not committed) read the texture back after each blit and compared it with the back
  buffer flipped: 0 pixels of 480,000 differ, every 100th frame through a minute of play;
- screenshots of the intro's cutscenes through the post effects look as before (no flip, no offset);
- rates, `GTASA_PORT_PLAY=1`, after the intro's start:

| | before | after |
|---|---|---|
| RX 5700 XT (offscreen EGL), frame limiter on (PC's default) | 7.2-8.1 fps, time step 3.0 | 25 fps (PC's limiter), time step 1.7-2.35 |
| RX 5700 XT, limiter off (a temporary override) | 7.1 fps | 110-130 fps |
| llvmpipe (Xvfb), limiter on | 5-8 fps | 25 fps |
| llvmpipe, limiter off | | 37 fps (llvmpipe's own drawing) |

  The game's clock stays at real time (960-1000 ms a second). Queue flushes went from 9,600 a second to about 30.

**Left:** with the GPU copy, a perf profile on the RX 5700 XT (limiter off) is mostly the game's own `Idle` timing
loop; nothing in the port stands out. Not changed: the swap ignores `rwRASTERFLIPWAITVSYNC` (always interval 0;
PC's limiter caps at 25 fps without it), and the GL thread polls its queue with a 30 us sleep.
