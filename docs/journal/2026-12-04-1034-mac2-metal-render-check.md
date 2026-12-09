# 2026-12-04: the Metal render check in the macOS CI (#4664)

**Done.** `GTASA_PORT_RENDER_CHECK` on macOS checks the Metal renderer, as it checks GL ES and Vulkan on Linux:
`platform/render_check_metal.mm` (mac1's, held until #4983 landed) makes the window with its Metal layer, takes the
system's device, clears and presents one frame and reads back a cleared 4x4 texture. `window_sdl2.cpp`'s
`PortWindowRenderCheck` calls it in a Metal build (`GTASA_PORT_METAL`). The macOS workflow runs it after the `.app`'s
checks on both runners. Exit status 2 means the machine has no Metal device: the step passes with a notice and doesn't
fail.

On the user's Mac (M4 Pro, macOS 27.2.1, screen locked): `Metal device Apple M4 Pro (unified memory)`, `drawable
1280x960, command buffer completed, cleared texture reads 00ff00`, `ok`, exit 0.

In CI both runners have a Metal device, `Apple Paravirtual device` (unified memory on `macos-15`, discrete on
`macos-15-intel`), and pass: drawable 640x480, the cleared texture `00ff00`. The `universal` job now runs the check on
both slices as well, the x86_64 one under Rosetta.

`GTASA_PORT_RENDER_CHECK_MODES` (CI only, since it takes over the display) adds a mode check: full screen, then an
800x600 window, as `PortWindowSetVideoMode` makes them, with the window's and the drawable's sizes checked. On the
runners: full screen 1024x768 (`macos-15`) and 1920x1080 (`macos-15-intel`), each runner's desktop, then 800x600, with
the drawable equal to the window in pixels each time.
