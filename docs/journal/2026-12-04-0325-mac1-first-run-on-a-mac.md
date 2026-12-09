# 2026-12-04: the macOS port's first run on a Mac (#4674)

**Done.** macOS work started again (user, 2026-12-04), on the user's Mac (arm64, macOS 27.2.1). The port's CMake build
(`port/linux` with `port/macos/bundle.cmake`) built at once with Apple clang against Homebrew's libraries: no compile
or link error, 514 steps in 11 s. With the game's files:

- headless (`-DGTASA_PORT_WINDOW=headless`, `GTASA_PORT_PLAY=1`): into a new game (state 9), 1,800 frames, exit 0;
- the SDL2 build with the null renderer: the window failed, because `window_sdl2.cpp` always made it for a GL ES 2.0
  context and macOS has no GL ES. A null-renderer build (`GTASA_PORT_RENDERER_NULL`, set by CMakeLists.txt when no
  GL ES 2 renderer is built) now makes a plain window. Then the selection window, the front end, Return on "Start
  Game" and "New Game" through the test pad's FIFO, loading, and 60 s of play (state 9), exit 0.

The macOS CI workflow runs on pull requests again (port, src, thirdparty), as its comment asked when macOS resumed.

**Learned.** Installed on the Mac: cmake, ninja, pkgconf, openal-soft, ffmpeg (Homebrew's ffmpeg-full is keg-only),
spirv-cross (for #4680). Xcode's Metal toolchain (the offline `metal` compiler) isn't installed; runtime MSL compilation
doesn't need it. The selection window (`select_dialog_sdl2.cpp`) draws on cocoa as on X11.

**Next.** #4680: the Metal backend, so the window draws.
