# 2026-11-30: Linux port, phase 1: the platform layer and a first link (lp1, #4427)

**Done:**

- Guarded seven units' DirectX SDK includes for `PLATFORM_LINUX` in `src/` (Building, carctrl, conversations,
  gamelogic, Main, RwCam, RenderWare's badevice). The matching builds are byte for byte the same: both exes start
  23343eaae1b8ec10, the normal exe equals config/gta_sa_normal.sha256, try-func 0 failed, the non-matching link,
  check-relocation, LINK 7's check, gen-ide, check-build-tools and the count windows (-2:2) all pass.
- Wrote the platform layer in `port/linux/platform/`: osw.cpp's replacement (`main`, WinMain's state machine, the `ps*`
  functions, video modes, focus, keys, the mouse), an SDL2 window layer and a headless one, settings in an ini file in
  the XDG user folder, a pthread CD stream, cooperative `SuspendThread`, path resolution without case for
  `fopen`/`chdir`/`mkdir`, MSVC's text-mode reads, and forwarders for two of config/aliases' functions.
- Stubbed phases 2-5 behind their interfaces in `port/linux/stubs/`: a RenderWare device that draws nothing, the D3D9
  driver's and the game's D3D9 entry points, a silent 48-channel audio device, no movies, and libvorbisfile when it's
  missing.
- Built the game's third-party libraries from `thirdparty/` with the game's patches (`tools/thirdparty.py`, on
  `tools/libsource.py`).
- **First link**: `gta_sa`, i386 ELF, with clang 21. 426 of 426 port units compile with clang, 422 with gcc 16.
- **First headless run** on the game's files: splashes, movies skipped, all of the game's data loaded
  (`GS_INIT_ONCE`), 3,000 front-end frames, exit 0. With `GTASA_PORT_PLAY` (leave the menu at once) it loads the
  level and runs 3,000 frames of the game itself (`GS_PLAYING_GAME`), exit 0.
- Added `nix/linux-port-shell.nix`, an i686 shell with the approved dependencies, and the install commands for
  Debian, Fedora and Arch in docs/linux-port.md.

**Learned:**

- Pad.cpp, ControllerConfig.cpp and Frontend_PC.cpp need no `src/` change. A `DIDEVCAPS` and a two-method device
  interface in the port's `dinput.h`, and three user32 cursor calls in its `windows.h`, are enough.
- MSVC's text-mode `fopen` matters. `LoadEventIndices` (Init_overlay.cpp) skips blank lines by testing for `"\n"`, so
  a `"\r\n"` line on Linux leaves `iEventType` unset and writes the decision table out of bounds. The stack protector
  caught it in `LoadDecisionMaker`.
- Win32 drops a path component's trailing spaces and dots, and the game relies on it: default.dat's lines, read in
  binary, end in a CR that the parser turns into a space ("DATA\DEFAULT.IDE ").
- Win32's `DeleteCriticalSection` takes a section that was never initialised (CAEStreamThread's destructor when the
  stream thread never started), so the port's does too.
- Two functions the port links exist only as aliases in the matching build (config/aliases): `CPed::GetWantedLevel`
  and the GxtChar `CMessages::AddMessage`.
- This machine has no multilib toolchain. It links with the i686 glibc and libstdc++ runtimes already in the nix store
  and `libgcc_s.so.1` (its `libgcc_s.so` script asks for the missing `libgcc.a`), plus a one-line `__dso_handle`.

**Decided:**

- clang is the port's compiler. gcc's four failures are TaskSeekEntity.h's, and its headers are count-fragile.
- `PLATFORM_LINUX` stays the port's OS switch. The CMake build also defines #4421's `GTA_PORT` (x64's request on
  #4427), for the portable, architecture-dependent forms: pointer-wide ids and the pools' slot checks, which hold on
  i386. The compat header gives gnu++98 a `static_assert` for them.

**Next:**

- Phase 2: the renderer. See docs/linux-port.md.
- Phase 4: SDL game controllers behind `CapturePad`, and relative mouse mode in the game.
- With SDL2 installed, link `window_sdl2.cpp` and check focus, modes and keys in a window.
