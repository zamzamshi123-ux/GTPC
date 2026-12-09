# 2026-12-01: the clang Windows exe's colour filter after a resolution change (rv11, #4780)

Reported by the user playing the clang Windows exe (win1's `tools/modern.py --link` build, Vulkan on the Intel HD 630,
1920x1080 desktop): after setting the resolution in the menu, in play "a rectangle is lit up properly and the rest is
darker"; more changes moved the lit area, and part of the screen looked stretched. Screen captures can't take a Vulkan
full-screen window there, so it was reproduced under wine. Port code only (`port/windows/renderer/window_win32.cpp`);
nothing the matching builds compile changed.

**Reproduction.** The -O0 clang exe with Vulkan, `port/linux/tools/scene-hook.patch` (Grove Street at noon, no HUD) and
a scratch-only hook in `CGame::Process` (never committed): `$GTASA_TEST_MODES="frame:WxH,..."` does what the menu's
resolution entry does (Frontend_PC.cpp: `m_PrefsResolution`, `CSettings__SetCurrentVideoMode`,
`CPostEffects::DoScreenModeDependentInitializations`) and prints the camera raster's size afterwards. Wine 11 wow64 in
a prefix of my own, wine's virtual desktop at 1920x1080 (wine lists only the screen's mode without it) on an Xvfb of my
own from :200 with openbox, the game in bwrap with its own /dev and an empty /run/udev, lavapipe. Shots of the root
window every 4 s. Changes in play: 800x600 (the start), 1920x1080, 1024x768, 1280x1024, 640x480, 1920x1080.

- **Before:** 800x600 -> 1920x1080 showed a 1024x1024 rectangle at the top left with the colour filter and the rest
  of the frame darker and bluer: the user's picture. 640x480 -> 1920x1080 showed a 1024-wide lit rectangle, with the
  frame zoomed in. The trace said the camera was still the old mode's size when the mode changed:
  `mode 14 1920x1080 camera 800x600`, then `1024x768 camera 1920x1080`, `1280x1024 camera 1024x768`, and so on.
- **After:** `camera` is the new mode's size at every change, and every frame after a change is evenly filtered.
- OpenGL (llvmpipe), the same sequence: the same lit 1024x1024 rectangle before the fix, and clean frames after it.

**Cause.** PC's `CSettings__SetCurrentVideoMode` (osw.cpp) calls `RwD3D9ChangeVideoMode`, then
`CPostEffects::SetupBackBufferVertex`, which sizes the post effects' front buffer from the camera raster: the next
power of two above it. Its quad (`pe_vertex`) is that size too. On PC the D3D9 device shows the mode in a window of the
mode's size. That `SetWindowPos` sends a `WM_SIZE` at once, and `MainWndProc` resizes the camera from it
(`rsCAMERASIZE`) before the front buffer is sized. The clang exe's window layer covers the monitor with a full-screen
window whatever the mode, so its `SetWindowPos` sends no `WM_SIZE` when the window keeps its size (or sends one of the
monitor's size). The camera only took the new size at the next frame's `CameraSize`. So the front buffer and its quad
kept the old mode's size: 1024x1024 from 800x600. The colour filter drew only over that rectangle of a 1920x1080
frame. From 640x480 (1024x512) it also copied a clipped screen and stretched it. On the way down, the front buffer was
too large, which shows nothing wrong. The renderer doesn't matter: GL and Vulkan both draw the front buffer as the
game sizes it. The Linux port already had this fix in its own `CSettings__SetCurrentVideoMode` (osw_linux.cpp, #4637).
The Windows exe compiles PC's osw.cpp, which has no such step.

**Fix.** `PortWindowSetVideoMode` (window_win32.cpp) sends the mode's own `WM_SIZE` last, as D3D9's window of the
mode's size would.

**With #4778** (rv10's real display mode change, merged while this was under way), checked with its port changes and
no fix of mine: when the display really changes, the window covers a monitor of the mode's size, the system's `WM_SIZE` has
the mode's size, and the camera followed at every change (1024x768, 1280x1024, 640x480). On its borderless path
(`GTASA_PORT_BORDERLESS=1` here; also a mode of the desktop's own size, or a failed change) the bug is the same as on
main: 640x480 -> 1280x1024 drew most of the frame darker, and 800x600 -> 1280x1024 left a darker band right of 1024,
with the trace's camera one mode behind. So the fix is still needed after #4778, whose `PortWindowSetVideoMode` now ends with the `SendMessageA`; after a
real change the extra `WM_SIZE` changes nothing. (With #4778 the D3D9 list's index 0 is the
desktop's windowed mode, and my hook picked it for 1920x1080. The menu offers only full-screen modes, so those
changes aren't counted.)

**After the fix, on main with #4778** (rebuilt, `GTASA_PORT_BORDERLESS=1`, Vulkan and OpenGL): 640x480, 1280x1024,
800x600 and 1280x1024 again. The camera is the new mode's size at each change, and the frames are evenly filtered, with
no band or rectangle. 0 faults in every wine run.

**Linux port:** the same changes on its Vulkan and GL backends (Xvfb 1920x1080, lavapipe/llvmpipe, `GTASA_PORT_PLAY`)
have the camera at the new size at each change (osw_linux.cpp's `rsCAMERASIZE`), with no lit rectangle. It was
already fixed there and is unchanged.

**#4741 (gray WASTED frames):** no link found. This bug is persistent after a mode change, not intermittent, and the
front buffer's size has nothing to do with a death.

**Learned:** a front-buffer quad that is too small shows up as a sharp edge at 1024 (or 512/2048) pixels: the next
power of two above the old mode, not the old mode's own size.
