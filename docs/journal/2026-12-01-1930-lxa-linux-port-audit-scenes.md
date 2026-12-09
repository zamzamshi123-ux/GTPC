# 2026-12-01: Linux port: #4427's open sub-issues audited, the last forms seen side by side (lxa)

The user wanted the Linux port finished first: audit #4427's open sub-issues (#4451, #4453, #4464, #4580, #4602,
#4615, #4624, #4625, #4651), close what's done, finish what isn't, and put what needs a real Windows machine in one
issue (#4735).

**What each had left**, from the issues, their PRs and journals:

- #4451: every unit it names decided (#4628 pipelines, #4639 StencilShadows, #4700 gamma ramp; d3d9raster/texdic and
  TexturePool kept as stand-ins with reasons). Left: the Windows side-by-side, done in #4710.
- #4453: post effects and shader items 1-9 done (#4656, #4692); the colour filter matched in #4710's scenes. Left: the
  other effects against a D3D9 driver (#4735; lx25 checked each one draws).
- #4580: render states done (#4656), desktop caps (#4692), fog settled (#4711). Left: the front end and HUD against
  the Windows build: done here (menu, grove-hud).
- #4602, #4625: done in #4656; matched in #4710's scenes (lighting, car-close's specular).
- #4615: the four effects in PC's forms (#4694, #4707). Left: frames. The restaurant's dual pass and the Four
  Dragons' env map are compared here. The bump map and a dual pass without a base texture aren't reachable in PC's
  data (lx30's scan), and `dwBumpEnvMapPixelShader`'s one pass is drawn as two (no third texture in the emulator);
  no surface shows either.
- #4624: car env map 1 and the building env maps never compared: done here (copcar-envmap, casino-envmap,
  flamingo-envmap). lx30's MatFX scan (scratch) found the building-pipeline atomics with env maps: `casroyale01-04_lvs`
  and `flamingo04/05_lvs` (pipeline 0x53f2009c), `flamingo01_lvs` and others with night colours.
- #4464: harness, six scenes and saves done (#4710). Left: a real Windows machine.
- #4651: needs a Windows machine only.

**The scene hook** (`port/linux/tools/scene-hook.patch`, never in `src/`): `$GTASA_SCENE` takes two optional values,
the area (an interior's: the restaurant FDREST1 is 1, the Four Dragons 10; it was always 0) and 1 to keep the HUD.
`$GTASA_SCENE_MENU` starts no game: the main menu writes "applied" 100 frames after it shows and "ready" 200 later.
`side-by-side.py` has seven new scenes (copcar-envmap, casino-envmap, flamingo-envmap, restaurant-dual,
fourdragons-env, grove-hud, menu); for the menu, wine's run doesn't press Return and waits for "ready" (the 10 s
before its first look can pass "applied").

**Results** (both hooked builds from 679c12c5f; 800x600, llvmpipe; table in docs/linux-port.md): every new scene's
8x8-block difference is 0.4-3.1 levels, the difference pictures edges only. The Buddha's gold, the env-mapped domes,
the cop car's reflections, the restaurant's dual-pass walls, the HUD and the menu are the same in both.

**Learned:**

- Building the port in a `--arg withXvfb true` nix shell fails to link: that shell's `PKG_CONFIG_PATH` lists the
  x86-64 libglvnd first, so CMake takes a 64-bit `libGLESv2.so`. Configure and build in the plain shell; run in the
  Xvfb one (as docs/linux-port.md has it).
- The hooked Windows exe needs `build/obj/gta_sa.map` from a matching build of the unpatched tree first (build.py
  fails on the patched one), then the patch, then `build.py --nonmatching --link7`.
- The Four Dragons' Buddha (radius 4.7 at 1956, 993.4, 993.9) is behind a curved wall seen from the south: the
  scene's camera is north of it.

**Next:** #4735 on a Windows machine.
