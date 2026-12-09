# 2026-12-04: the macOS port starts directly (mac3, #4682)

**Done.** The user decided (2026-12-04) that macOS, whose only renderer is Metal, needs no start-up selection window
just to pick a renderer. `PortSelectDevice` (`port/linux/platform/osw_linux.cpp`) now skips the window whenever the
build's renderer list has one entry (only macOS's has: `{"metal", "Metal"}`), taking what the window would have
preselected: the saved display, the menu's resolution from `gta_sa.set` (else 800x600, full screen on the desktop as
every mode is) and Metal. Linux's list has OpenGL and Vulkan, so the window stays there, unchanged. The game's Display
Setup menu still changes the mode. Recorded in docs/macos-port.md (Start-up).

**Checked.** CI's macOS jobs and Linux jobs on the PR; on the user's Mac, a headless start (no window, null sound) with
`GTASA_PORT_TRACE` printing `selection: one renderer, no window` and going on to the front end.
