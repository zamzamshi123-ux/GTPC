# 2026-12-01: Linux port: side-by-side frames with the Windows build, and saves moved between them (lx31, #4464)

**Done:**

- `port/linux/tools/side-by-side.py`: the same scene from the Windows build under wine (wined3d on Mesa's llvmpipe,
  Xvfb) and from the port (Xvfb, bubblewrap sandbox, no sound), an image comparison (per-region means, mean absolute
  difference, share of pixels > 24 apart, PSNR, and the difference of 8x8 block means, which leaves out edges a pixel
  off), picture pairs with the difference, and a saves test (each build saves, each save is loaded by both).
- `port/linux/tools/scene-hook.patch`: the scene hook, never in `src/` (applied in a scratch worktree): fixed camera,
  clock, weather, no peds/traffic/HUD, the player and a car of fixed colours, a ready file; `$GTASA_SAVE_SLOT` and
  `$GTASA_LOAD_SLOT`. Both builds take the same patch: the port by CMake, the Windows exe by
  `build.py --nonmatching --link7`.
- `tools/playtest.py`: importable (its `main()` behind `__name__`), `prepare_prefix` takes the prefix's path, and its
  Xvfb is on an explicit free display from :200 up instead of `-displayfd` (the X-display rule after #4668), stopped by
  SIGTERM so it removes its own socket; wine's environment drops `DISPLAY` until the private one is set, so wineboot
  can't open anything on the desktop.
- docs/linux-port.md, [Side by side with the Windows build](../linux-port.md#side-by-side-with-the-windows-build-4464):
  how to run it, what wine is worth as a reference, and the results.

**Learned:**

- Six scenes in Grove Street and over Ganton (noon, evening, night, FOGGY_SF fog, a car up close, the skyline): the
  channel means agree to 1.5 levels a region, the 8x8-block difference is 1.7-2.8 levels. Lighting, the day/night
  colours, skin, the car's env map and specular, the colour filter match. **Fog doesn't**: in FOGGY_SF the port is
  10-25 levels lighter at middle distance (block difference 11.5). wined3d's table fog may take depth where a Windows
  driver takes eye distance, so which side is right needs a real machine.
- The gamma ramp can't be compared under wine on Xvfb: wine sets it on the X screen, after the framebuffer that's
  grabbed. The port's window equals its back buffer through PC's ramp formula.
- build.py's own `--nonmatching` link places only the original's functions and data: a new function or static
  (`_local_..._SceneHook`, a function's static) is an undefined reference there. LINK 7's non-matching link
  (`--link7`) takes them.
- A new game starts in area 14 (the intro's interior), so the hook sets area 0 or the world doesn't draw.
- A save made while a mission script runs (the new game's intro) crashes both builds when loaded (a call through
  `ScriptsArray`, 0x3f800000 as code): that's the save, not the platform, as the matching normal exe crashed the same
  way on it. The hook now ends the mission scripts as `TERMINATE_THIS_SCRIPT` does before it saves.
- Under wine a stall on the intro's loading text happened once in eight runs (the CdStreamSync race); the harness tries
  a Windows run up to three times.

**Next:** a real Windows machine for the reference (the fog, filtering, gamma ramp, full-screen mode); the fog
difference is the one open renderer item from these frames.
