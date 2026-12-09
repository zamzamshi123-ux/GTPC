# 2026-12-02: the hang watchdog leaves the user's modal windows out

**Done.** The hang watchdog (#4843, #4845) reported a hang while the start-up selection window was open (game state 0,
frame 0: "the main thread has made no progress for 10.0 s", then "went on after 48.5 s"), as the window holds the main
thread until the user picks. `PortHangWaitForUser(true/false)` (platform.h, nesting) brackets the waits for the user:
osw_linux.cpp's `PortWindowSelectionDialog` call in `PortSelectDevice` and window_sdl2.cpp's message box
(`PortWindowMessageBox`: `psErrorMessage`/`psWarningMessage`, the renderer's failure note). The watchdog skips its check
while one is open, and the end counts as progress. Checked on Xvfb with `GTASA_PORT_HANG_SECONDS=3` and the selection
window left open 14 s before Return: main's osw_linux.cpp gave the report at 3.0 s, game state 0, frame 0; with the
change there's none, and the game went on into its states as before.

**Learned.** The Windows exes have no watchdog: modernrender.py's clang build uses the game's own osw.cpp, and
window_win32.cpp only stubs `PortWaitNote`. The headless window layer has no modal windows.
