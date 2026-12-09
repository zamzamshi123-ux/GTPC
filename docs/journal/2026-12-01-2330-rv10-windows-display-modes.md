# 2026-12-01: the clang Windows exe's full screen, mode list and screen grab (rv10, #4767, #4768, #4769)

Three bugs win1 found on the user's laptop (docs/linux-port.md "Real Windows results"), in `tools/modern.py --link`'s
exe. Non-matching port code only (`port/windows/renderer`, RWMBR's `render_null.cpp`, osw.cpp under
`GTASA_RENDER_SETS`); nothing the matching builds compile changed.

**#4768 and #4769: rv8's paused #4725, finished.** rv8's branch (draft #4730) had the code: a full-screen mode is a
real `ChangeDisplaySettingsEx` (`CDS_FULLSCREEN`) at `GetRefreshRate`'s rate, the desktop's mode back on
`WM_ACTIVATEAPP` off (the game minimised), at `WM_DESTROY` and at exit, and `psGrabScreen` reading the camera raster
when RWMBR renders. It's cherry-picked onto main here and checked with Vulkan, which it hadn't been.

- Why the grab was black: psGrabScreen asked the stand-in `IDirect3DDevice9` for its front buffer, a black surface by
  design. RWMBR's camera lock reads its own back buffer (GL's framebuffer object, Vulkan's back buffer image). Both
  keep the last frame after the swap, so a grab between frames (the scene hook's `CGame::Process` and menu points)
  gets the frame just presented, as D3D9's `GetFrontBufferData` does.

**#4767: the cause.** gta_sa.set keeps the menu's resolution as an index into the driver's mode list. The device
dialog selects the saved index, and the matching exe, cl's exe and the clang exe all share the file. RWMBR's Windows
list was the display's 32-bit sizes only (640x480, 800x600, ...). D3D9's is the desktop's mode in a window, then
every R5G6B5 size, then X8R8G8B8, then A2R10G10B10. The OpenGL/Vulkan runs saved 800x600 as index 1, and the D3D9 run
read index 1 as 640x480x16. Reproduced under wine: gta_sa.set's index 1 on D3D9 plays at 640x480.

- Fix: `PortWindowGetVideoModes` (window_win32.cpp) makes D3D9's list as RenderWare's driver does
  (`D3D9CreateDisplayModesList`: same formats, order, deduplication from index 1, highest rate), through `d3d9.dll`
  (loaded, not imported) on the window's monitor's adapter. It falls back to the display's list without D3D9.
  `render_null.cpp`'s `MAX_MODES` goes from 64 to 256 for three formats of each size. A 16-bit entry still renders
  at 32 bits on RWMBR, and the display change asks for 32 bits.

**Verified** (the -O0 clang exe with Vulkan and `scene-hook.patch`, under wine 11 wow64 in my own prefixes, wine's
virtual desktop at 1024x768, an Xvfb of my own from :200, bwrap hiding /dev/input and udev, llvmpipe/lavapipe):

- OpenGL, first start: the trace's list is wined3d's (window + 9 R5G6B5 + 9 X8R8G8B8), the same as a standalone
  D3D9 enumeration in the same prefix. The dialog's 800x600 changed the display (`display mode 800x600 at 60 Hz:
  changed`), and the wine desktop shrank to 800x600 with the menu over it. The menu's `RwGrabScreen` shot is the
  800x600 menu (it was black on the laptop).
- Vulkan, first start: the same change, the swapchain remade at 800x600. notepad taking the focus restored 1024x768.
  Activating the game set 800x600 again and the game drew on. Its menu shot is the frame.
- #4767: OpenGL in 1152x864 saved index 14. D3D9's next start (the dialog's own choice, `GTASA_SCENE_NODIALOG`)
  played at 1152x864, and its shot is 1152x864. Before the fix, an index from RWMBR's list meant another mode there:
  index 1 played at 640x480.
- 0 faults in every run. Gates on the final tree are in the PR.

**For a real Windows run** (the laptop, not used here): full screen on OpenGL and Vulkan at 800x600 on the 1920x1080
120 Hz panel. Check that the panel really switches, that 120 Hz or the fallback rate is taken, that Alt+Tab gives
1920x1080 back and restoring brings 800x600, and that the end of the game restores the desktop. Check D3D9 after an
OpenGL/Vulkan run (the resolution chosen there, not 640x480; note the laptop's existing gta_sa.set may still hold an
old RWMBR index and needs one choice in the dialog). Check `GTASA_SCENE_SHOT` on OpenGL and Vulkan, which should be
the frame. NVIDIA (`gta_sa.exe`) and Intel lists may differ in length, which this fix makes irrelevant.

**Learned:** a test resolution must pass the dialog's aspect filter (0.75, 0.8, 0.6, 0.625). 960x540 isn't offered,
and an unoffered saved index silently falls back too.
