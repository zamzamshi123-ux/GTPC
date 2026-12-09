# 2026-11-30: Linux port: linked against an i386 SDL2, windowed run into the front end (lx8, #4448)

**Done:**

- The nix shell (`nix/linux-port-shell.nix`) already listed `pkgsi686Linux.SDL2` and the other approved libraries.
  Phase 1 didn't use it. Entered, it fetched the i686 clang 21, glibc and the libraries from the nix binary cache,
  and `cmake -S port/linux` found SDL2 (sdl2-compat 2.32.72 over SDL3 3.4) through pkg-config. It built and linked
  `gta_sa` with `window_sdl2.cpp` on the first try, with no toolchain file. Nothing was vendored.
- Video modes: on Xvfb, as on Wayland, SDL2 lists only the desktop's mode (1280x1024). So psSelectDevice found no
  800x600x32 and stopped with its message box. The SDL2 layer now lists the display's modes plus the sizes a Windows
  desktop offers, up to the desktop's, ordered by width then height as a D3D9 adapter lists them. Each is full screen
  as on PC, shown as `SDL_WINDOW_FULLSCREEN_DESKTOP`: no mode change, and the renderer scales the back buffer. While
  full screen, the window's size changes don't resize the camera. `$GTASA_PORT_WINDOWED` gives a window of the
  mode's size instead.
- `PortWindowSetVideoMode` (platform.h) applies a mode to the window. The null device's `rwDEVICESYSTEMUSEMODE` and
  `RwD3D9ChangeVideoMode` call it; the headless layer ignores it.
- `GTASA_PORT_TRACE` prints SDL's version, video driver, the desktop and the game's mode list, and each mode set.
- `nix/linux-port-shell.nix --arg withXvfb true` adds Xvfb, xdotool, xwininfo and xprop for testing.
  `port/linux/tools/xvfb-check.py` runs the SDL2 build on a fresh Xvfb display with `WAYLAND_DISPLAY` dropped and
  `SDL_VIDEODRIVER=x11`. It reports the window, the game states and how the game ended. Options: a window manager,
  keys sent through XTEST, and a close by SIGTERM or Alt+F4.
- docs/linux-port.md: where it stands, a Video modes section, how to try it, the dependencies.
- Issue #4569: starting a game from the menu crashes in `CPopulation::GeneratePedsAtAttractors`.

**Verified** (port only: nothing in `src/` changed; the matching gates pass as before):

- `--windowed`: a viewable 800x600 window titled "GTA: San Andreas", game states 0-7 (the front end), and SIGTERM
  (SDL's quit event) ends it with exit 0.
- Full screen with openbox on the display (taken from the local nix store, not downloaded): the window is 1280x1024
  with `_NET_WM_STATE_FULLSCREEN`, and Alt+F4 through openbox closes it with exit 0. Without a window manager it stays
  640x480, because SDL's full-screen request needs one.
- Keys through XTEST: Return, Return (Start Game, New Game) starts a game (states 8, 9). The game then crashes in its
  first population update, every time (#4569). `GTASA_PORT_PLAY` runs 60 s into a game in the SDL2 build and 3,000
  frames headless, on the same tree.
- The headless build (`-DGTASA_PORT_WINDOW=headless`) still builds and runs.
- An early test without the Wayland guard opened the window on the real desktop of the machine, as SDL prefers
  Wayland. That's why xvfb-check.py drops `WAYLAND_DISPLAY`.

**Left:** the renderer (#4449: GL context, swap, scaling the back buffer into a full-screen window). The
menu-started game's crash (#4569). Pads (phase 4). Real display modes (a mode change rather than desktop full
screen) were not tried on a real X display.
