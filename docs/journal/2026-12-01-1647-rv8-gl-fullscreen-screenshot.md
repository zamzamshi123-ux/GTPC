# 2026-12-01: OpenGL in the clang Windows exe: a real full-screen mode change, and the GL frame's screenshots (rv8, #4725)

Part of #4682 (renderer options, non-matching builds only), on rv5's OpenGL in `modern.py --link` (#4726).

**Done:**

- **Full screen** (`port/windows/renderer/window_win32.cpp`): a full-screen mode now changes the display's mode
  (`ChangeDisplaySettingsEx` with `CDS_FULLSCREEN`, on the window's monitor) and covers the monitor with the window
  without borders, as D3D9's exclusive mode does. The rate is `osw.cpp`'s `GetRefreshRate`'s, which psSelectDevice
  gives `RwD3D9EngineSetRefreshRate` after the mode is set: RWMBR's copy of it (`render_null.cpp`, Windows only) hands
  it to `PortWindowSetRefreshRate`, which sets the mode again at that rate (and without it if the display refuses).
  As D3D9 does for its focus window, the window layer subclasses PC's window (`WindowProc` ahead of `MainWndProc`):
  on `WM_ACTIVATEAPP` off (alt-tab, another program) the desktop's mode comes back and the game is minimised; on
  again the game's mode is set and the window restored over the monitor; `WM_DESTROY` and an `atexit` restore the
  desktop's too. The list is every 32-bit mode of the monitor (no longer capped at the desktop's size).
  The borderless window over the desktop (back buffer scaled) stays for a mode of the desktop's own size and rate
  (nothing to change), when the change fails, and with `GTASA_PORT_BORDERLESS=1`.
- **Screenshots**: `psGrabScreen` (osw.cpp, under `GTASA_RENDER_SETS`, which only modern.py --link defines) takes the
  camera raster's pixels when the selected renderer isn't D3D9 (`PortRenderSetSelected`), as the Linux port's does:
  RWMBR's camera lock reads the frame back (`emu_glReadPixels` through the render queue, in D3D9's X8R8G8B8 order,
  #4579). The stand-in device's front buffer stays black; nothing reads it now.

**Verified** (the -O0 clang exe under wine 11 wow64, a fresh prefix under the scratchpad, an Xvfb of its own at :200
and up with openbox, llvmpipe): in wine's virtual desktop (800x600) with OpenGL chosen and 640x480 full screen, the
trace says `display mode 640x480 at 0 Hz: changed, the display is 640x480 at 60 Hz`, then at 60 Hz once
GetRefreshRate's rate came; the root window's screenshots show the desktop shrunk to 640x480 around the game. Starting
notepad took the focus: `the desktop's display mode restored`, the desktop back at 800x600 and the game minimised;
activating the game again (SetForegroundWindow from a test program) set 640x480 again and the game drew on. It went on
through the menus, the intro cutscene and into the world. A photo (CWeapon::ms_bTakePhoto set from outside, as the
camera does) wrote `Gallery\gallery1.jpg`, 640x480, the frame without the HUD, as PC's are (it was black before).
Without the virtual desktop, wine on Xvfb lists only the screen's own mode (Xvfb's RandR has no other), so that run
showed the borderless path (desktop size, no change), and its photo was 1024x768 and right too.

**Not done:**

- A run on real Windows drivers and a real monitor (#4713): wine's virtual desktop resizes a window, not a display.
- PC's own D3D9 photo was black under wine in these runs (wined3d's `GetFrontBufferData`); not looked into.

**Learned:**

- wine's virtual desktop is the way to test display mode changes on Xvfb: wine lists the standard modes up to the
  desktop's and resizes the desktop on a change; without it the mode list is Xvfb's one size.

**State:** paused 2026-12-01 for the Linux port; finished by rv10 (#4768, #4769: Vulkan's runs, the D3D9 mode list,
gates), see docs/journal/2026-12-01-2330-rv10-windows-display-modes.md.
