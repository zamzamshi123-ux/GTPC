# 2026-12-01: Linux port: PC's gamma ramp, and the rest of #4451 decided (lx28)

**Done:**

- **Main.cpp's D3D9 (the gamma ramp).** PC's brightness slider is the D3D9 device's gamma ramp: `CGamma::setGamma`
  fills it with `pow((i + 1) / 256, 1.2 - 0.7 * brightness / 512)` and `Terminate3D` puts the saved one back. The port
  had no device, so neither did anything, and the port's frames were missing what every PC frame goes through: at the
  default brightness the exponent is 0.85, so the darks are lifted (64 shows as 80). Now:
  - `osw_linux.cpp`'s `CGamma::init`/`setGamma` are osw.cpp's code; the caps test is whether there's a device;
  - `RwD3D9GetCurrentD3DDevice` gives the port's device (`render_null.cpp`, GL ES 2 build only) with the stand-in
    `<d3d9.h>`'s `SetGammaRamp`/`GetGammaRamp`;
  - the swap (`rwmbr_os.cpp`) applies the ramp as the back buffer goes to the window: the back buffer is blitted into a
    texture and drawn into the window's rectangle through a 256-entry table, with the render queue's GL state
    (program, textures, buffer, vertex attributes, blend/depth/cull/stencil, colour mask) put back. The identity keeps
    the plain blit. The back buffer is unchanged, as D3D9's is.
  - `GTASA_PORT_SCREENSHOT_WINDOW` makes `GTASA_PORT_SCREENSHOT` read the window (scaled, through the ramp);
    `GTASA_PORT_PLAY`'s menu exit sets the ramp, as the menu's exit does.
- SDL's `SDL_SetWindowGammaRamp` was the first idea: it's the display's ramp, as D3D9's, but SDL2 has it on X11 only
  with a DirectColor visual and never on Wayland, so the slider would still do nothing for nearly everyone.
- **Decided, kept as stand-ins** (docs/linux-port.md, phase 2): `d3d9raster.c`/`d3d9texdic.c` are RenderWare's D3D9
  raster driver and native-texture stream code; RWMBR's raster driver follows their semantics since #4579 (lx26,
  #4698), and compiling them would mean emulating D3D9 textures and surfaces. `TexturePool.cpp` pools only the D3D9
  textures and index buffers those files make: dead code on the port, so its entry points stay empty. RwCam.cpp
  already compiles as it is (#4637 fixed what `CameraSize` needed).

**Verified** offscreen on an RX 5700 XT (SDL `offscreen`, sandboxed: own `/dev` with only `/dev/dri`, empty
`/run/udev`, private `/tmp`, `--unshare-net`, null sound), `GTASA_PORT_PLAY=1`, a test pad FIFO pressing Return
through the movies, full screen 800x600 in a 1024x768 window. In one run (a debug switch, not committed, wrote both)
the back buffer and the window of the same frames (2300, 2700, 3100 in Grove Street on the BMX): the window equals the
back buffer through the ramp to a mean of 1.1 levels (92% of samples within 2; the rest is the window's linear
scaling), against 15 levels between the two. The HUD, text and world draw as before with the ramp on (the state
restore), and at the exit `Terminate3D` sets the identity back. The null-renderer build links. Note: SDL's offscreen
driver keeps a 640x480 surface whatever the window's size, so only that corner of a window shot is read back.

**Left:** see #4451's comments; #4624's frames.
