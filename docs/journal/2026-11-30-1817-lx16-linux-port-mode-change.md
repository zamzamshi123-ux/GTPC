# 2026-11-30: Linux port: changing the video mode in play no longer overruns the heap (lx16, #4637)

**Root cause:** two heap overruns in RWMBR's CPU path for a camera raster, reached because a mode change grows the
camera after the post effects sized their front buffer for the old mode.

- The game's `CameraSize` (RwCam.cpp) resizes the camera by writing the camera raster's width and height alone. The
  stride stays the one set when the raster was created (800 * 4). `CPostEffects::Render` copies the camera into its
  front buffer each frame (`RwRasterRenderFast` -> `OpenGLLockAndCopyRasters`), and RWMBR's camera lock allocated
  `stride * height` but read `width` pixels into each row: at 2560x1440 the last row ran 7 KB past the buffer. That
  is the heap corruption behind the user's `_mid_memalign` assertion. The read runs on the GL thread, so a driver's
  thread can be the first to trip over it, which matches the signal 11 inside libgallium.
- The front buffer is the camera's size rounded up to powers of two, taken in `SetupBackBufferVertex`. On PC,
  `RwD3D9ChangeVideoMode`'s `SetWindowPos` sends `WM_SIZE` at once, and its `rsCAMERASIZE` resizes the camera before
  `CSettings__SetCurrentVideoMode` calls `SetupBackBufferVertex`. In the port, SDL's resize event arrives a loop
  later, and never while full screen, so the front buffer stayed 1024x1024 under a 2560x1440 camera. The copy, which
  isn't clipped, then wrote 1440 rows into 1024: a SIGSEGV in `memcpy` on the main thread under gdb.
- Android never resizes its camera, so neither path came up there. PC's D3D9 copy runs on the device, which clips.

**How it was found:** on Xvfb (2560x1440 screen, llvmpipe), windowed, `GTASA_PORT_PLAY=1`, with a temporary hook
(not committed) that called `CSettings__SetCurrentVideoMode` at a given game frame, as the menu does
(`CMenuManager::Initialise`). Changing 800x600 to 2560x1440 crashed straight away with "signal 11 in game state 9",
as on the user's machine. gdb (from the nix store) showed the main thread in `memcpy` <- `OpenGLLockAndCopyRasters`
<- `OpenGLRasterRenderFunc` <- `RwRasterRenderFast` <- `CPostEffects::Render`. Nothing raced with the render
queue's thread, and the glue's back buffer resize at the swap was fine.

**Done** (port code only, nothing in `src/`):

- `osw_linux.cpp`'s `CSettings__SetCurrentVideoMode` resizes the camera to the new mode's size (`rsCAMERASIZE`)
  before `SetupBackBufferVertex`, as PC's synchronous `WM_SIZE` does. SDL's later resize event of the same size
  changes nothing.
- RWMBR's camera lock (`baintogl.cpp`, `PC:`) takes the stride from the camera's width before it reads the
  pixels.
- RWMBR's raster copy (`basprigl.cpp`, `PC:`) is clipped to the destination's parent. This also covers a windowed
  resize that grows the camera without a mode change.
- docs/linux-port.md's Video modes section says how a mode change resizes the camera and why.

**Verified** on Xvfb at 2560x1440x24 (llvmpipe) with the hook, mode changes at game frames 300, 380, 460, 540, 620
and 700 to 2560x1440, 1024x768, 1920x1080, 640x480, 2560x1440 and 800x600 (up and down, several in a row):

- windowed (no WM): all changes after play began (380 onwards: frame 300 fell before state 9 on that run), with the
  window resized each time. No signal, and it exited 0 at the SIGTERM after 480 s;
- full screen with openbox (`SDL_WINDOW_FULLSCREEN_DESKTOP`): all six. No signal, exit 0 at the SIGTERM. The
  screenshots show each mode scaled into the 2560x1440 screen with its aspect kept (bars on the sides for 4:3, none
  for 16:9);
- before the fix, the same hook crashed at the first change (800x600 to 2560x1440) on both the plain run and the gdb
  run;
- after merging main (lx15's stencil shadows), full screen again: five changes at frames 250-530 (2560x1440,
  640x480, 1920x1080, 800x600, 2560x1440), no signal;
- the `-DGTASA_PORT_RENDERER=null` build still builds. Matching gates on the final tree (nothing in `src/`): build `matches`, both exes 23343eaae1b8ec10, normal exe equal to config/gta_sa_normal.sha256, try-func `0 failed`, non-matching `built`, check-relocation and link7 `--check` exit 0, count-windows `--shifts -2:2 --check` OK, gen-ide `--check` OK.

**Left:** in windowed mode the camera follows the window's size (`PORT_EVENT_RESIZE`), but the back buffer keeps
the mode's size. A window that a WM or the user makes a different size from its mode now no longer crashes (the
copy is clipped), but it draws a camera that doesn't match the back buffer, as before this change. Windowed mode is
for development only (PC has no windowed mode).
