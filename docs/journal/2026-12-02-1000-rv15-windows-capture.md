# 2026-12-02: the clang Windows exe's GL and Vulkan full screen, visible to screen capture (rv15, #4766)

On the user's laptop (Windows 11, GTX 1050 + HD 630, 1920x1080), the clang exe's full-screen Vulkan, and OpenGL on
the HD 630, couldn't be captured. GDI's `CopyFromScreen` gave white boxes or a stale frame. The user's own Win+PrtScn,
taken in play with Vulkan, saved the intro's "Rockstar Games Presents" frame. Port code only
(`port/windows/renderer/window_win32.cpp`, RWMBR's Vulkan device, `tools/modernrender.py`'s renderer selection);
nothing the matching builds compile changed.

**Cause (inferred; there is no DWM under wine to watch it).** Since #4725/#4768 the full-screen window is a borderless
popup of exactly the monitor's size. NVIDIA's and Intel's GL and Vulkan drivers on Windows take such a window for a
full-screen one and flip its frames straight to the display, past DWM (PresentMon calls this "Hardware: Legacy Flip").
DWM's copy of the window then keeps the last thing drawn through it: the intro movie's frame, which DirectShow draws
into the window, or white where nothing was ever painted. Win+PrtScn, the Snipping Tool and GDI all read DWM's copy,
so they show what the user saw. PC's D3D9 exe is captured fine: Windows 10 and 11 run a D3D9 exclusive device on
DWM's own flip model ("full-screen optimizations"), so DWM always has the current frame.

**Choice.** Present through DWM, which then composes the frame or independent-flips it, and either way captures can
see it:
- Vulkan: `VK_EXT_full_screen_exclusive` with `VK_FULL_SCREEN_EXCLUSIVE_DISALLOWED_EXT` on the swapchain (and
  `VK_KHR_get_surface_capabilities2` on the instance), whenever the loader and device have them. This goes through two
  new window-layer hooks, `PortWindowVulkanDeviceExtension` and `PortWindowVulkanSwapchainNext`; SDL2's return NULL.
  The present mode isn't changed. FIFO or MAILBOX doesn't decide capture; the exclusive heuristic does.
- OpenGL can't ask for this, so its window isn't the monitor's size. It starts one row above the monitor, and that row
  is off the screen. The drawable is the rest of the window, so GL's bottom-left blit is 1:1 on the monitor. The first
  try, one row *taller* below the monitor with the drawable 1081 rows, scaled the frame 600 -> 601 under wine and
  blurred everything (|A-B| 3.0 against D3D9, was 0.6). Vulkan doesn't get the row: its swapchain extent has to be
  the client size, and the hidden row made it rebuild the swapchain every frame.
- The window layer learns whether the backend is Vulkan or GL from the selector `modernrender.py` writes, which now
  calls `PortWindowUseVulkan` as the Linux selector does.
- In full screen, the game's `WM_SIZE` carries the mode's size whatever the window's size. Without that, the 1081-row
  window would have resized the camera. This also fixes a latent bug: Alt+Tab back into a borderless window of
  another size resized the camera to the monitor.
- `$GTASA_PORT_EXCLUSIVE` restores the old behaviour, a window of the monitor's size with the driver's choice of
  exclusive mode. That's for A/B on the laptop, or for latency.

**Verified under wine** (the -O0 clang exe with Vulkan and `scene-hook.patch`, wine 11 wow64 in `side-by-side.py`'s own
prefixes on an Xvfb from :200, bwrap hiding /dev/input and udev, llvmpipe/lavapipe, 800x600): the traces show
`full-screen window 0,-1 800x601 on a 800x600 monitor (GL: a row above it, for DWM)` and `0,0 800x600 (Vulkan:
exclusive disallowed)`, and `VK_EXT_full_screen_exclusive not there` on lavapipe. Against the same commit without the
change, the menu frames are identical on both renderers (99 dB), and grove-noon is within run-to-run noise (8x8 means
0.1/0.2) with the same frame rate. The Linux port's objects compile. The Linux link in this worktree's nix shell fails
on a 64-bit libGLESv2, which has nothing to do with this change.

**Not verifiable here:** whether the drivers really stop flipping directly. docs/linux-port.md "Real Windows results"
lists what to re-check on the laptop: Win+PrtScn in play on OpenGL and Vulkan on both GPUs, the trace lines,
PresentMon's present mode, and `GTASA_PORT_EXCLUSIVE=1` as the control.
