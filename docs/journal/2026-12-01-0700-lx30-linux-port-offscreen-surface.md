# 2026-12-01: Linux port: the offscreen driver's surface holds every mode (lx30, #4701)

Part of #4427. Test tooling only (`port/linux/platform/window_sdl2.cpp`); nothing in `src/`, the matching builds are
unchanged.

**The problem.** On the real-GPU test runs (`SDL_VIDEODRIVER=offscreen`), the window's EGL surface is a pbuffer that
SDL's offscreen driver (here SDL3 under sdl2-compat 2.32.72) makes when the window is created and never resizes. The
window is created at 640x480, before `psSelectDevice` picks the mode, so after `PortWindowSetVideoMode` (800x600
windowed) the drawable size is 800x600 but the surface is still 640x480: the swap's blit or the gamma ramp's draw went
partly outside it, and `GTASA_PORT_SCREENSHOT_WINDOW` read black beyond the 640x480 corner.

**The fix.** On the offscreen driver only, `PortWindowCreate` makes the window at the desktop's size (the offscreen
driver's one display mode, 1024x768, which is also the largest mode the game offers) and then sizes it to what was
asked. The surface is then big enough for any mode; the drawable size stays the window's, so the swap draws into the
surface's lower left corner and `glReadPixels` from (0, 0) reads exactly the window. Recreating the surface on a size
change isn't possible from outside SDL (the offscreen window's EGL surface is the driver's own), and the full screen
mode is the desktop's size, so it's the same surface. Other drivers are untouched. `GTASA_PORT_TRACE` prints
`SDL2: offscreen surface 1024x768 for a 640x480 window`.

**Checked** offscreen on the RX 5700 XT (sandboxed: own `/dev` with only `/dev/dri`, empty `/run/udev`, private
`/tmp`, `--unshare-net`, null sound), `GTASA_PORT_PLAY=1`, windowed 800x600, `GTASA_PORT_SCREENSHOT_WINDOW=1`:
frame 2000's window shot (a loading screen's credits page) shows the whole 800x600 window, the text right of x = 640
included (before: black there).
