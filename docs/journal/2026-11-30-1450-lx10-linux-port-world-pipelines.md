# 2026-11-30: Linux port: the world's, atomics' and Im3D's pipelines and the lights on RWMBR's; the world draws (lx10, #4578)

**Done:**

- Android's `RWMBR/SDK/world/pipe/p2/mbr` (`openglpipe`, `nodeOpenGLAtomicAllInOne`, `nodeOpenGLWorldSectorAllInOne`,
  `opengllights`) and `src/pipe/p2/mbr/nodeOpenGLSubmitNoLight` copied into `port/linux/renderer/RWMBR/SDK` with
  their layout (Android at eab64cba), through new one-line shims to `rwmbr_pc.h`. PC's generic `wrldpipe.c` and
  `im3dpipe.c` stay and ask for the D3D9 driver's nodes and lights by name; `renderer/glue/rwmbr_pipes.cpp` answers
  with RWMBR's. Android's own `wrldpipe.cpp`/`im3dpipe.cpp` build the same pipelines, so nothing in `src/` changed.
- `PC:` edits in the copies: Im3D reads PC's `RxObjSpace3DVertex` (D3DCOLOR swapped to RGBA), no index buffers or
  pre-instanced vertex buffers (Android's native geometry), lights from slot 0 (PC's `RpLight` has no
  `isMainLight`), `rwRASTERSKIPRENDER` 0, the lights' ×1.5 in `EmuLighting.cpp` dropped. The camera's begin update
  now gives the shaders the camera's position (Android's game does it in its `RenderScene`): without it the fog was
  measured from the world's origin and washed everything out.
- The instancing-structure question: no generic unit reads `RxD3D9ResEntryHeader`/`RxD3D9InstanceData`, so the default
  pipelines need no port set of `rpworld.h`; only skin2's `skind3d9plain.c` (#4450) and Pipes/MBR (#4451) do.
- What stood between `GTASA_PORT_PLAY` and a drawn game, all port code:
  - `GTASA_PORT_PLAY` left the menu without ending the user pause the menu started, so the clock stood still behind a
    dark fade over the last loading screen (lx9's "into the game, state 9" was this: no game frame ever ran). It now
    calls `CTimer::EndUserPause` as the menu's exit does.
  - With the clock running, #4569's crash came back: `CGeneral::GetRandomNumberInRange(int)` scales `rand() & 0xffff`
    by 1/32768, and glibc's `rand` goes to 0x7fffffff, so `CEntity::GetRandom2dEffect` read past its candidates. The
    compat header maps `rand`/`srand` to MSVC's generator (0..0x7fff, a seed per thread, `crt.c`).
  - The null audio device answered -1 (`STREAM_STATUS_STARTING`) for the track forever: `StopAmbienceTrack(true)`
    before the intro's cutscene looped. Tracks now go ready, play (milliseconds since started) and stop. Then
    `CAESound::UpdatePlayTime` divided by a 0 sound length (SIGFPE): every sound is a second long and doesn't loop.
- `GTASA_PORT_SCREENSHOT` takes several frames (`1500,1800:shot-%d.ppm`).

**Verified** on Xvfb (Mesa llvmpipe, GL ES 3.2), windowed 800x600, `GTASA_PORT_PLAY=1`: the intro cutscene draws
(Grove Street, the taxi, the police car, palms, lamps, the sky and the sun's glow, letterboxed), then the street
view after it. CJ's body draws without his arms: skinned geometry is #4450. About 2,400-2,700 frames in, the render
queue's thread crashes deleting a vertex buffer (#4601). The headless build's `-DGTASA_PORT_RENDERER=null` variant
still builds. Matching gates (nothing in `src/` changed): build `matches`, both exes 23343eaae1b8ec10, normal exe equal
to config/gta_sa_normal.sha256, try-func `0 failed`, non-matching `built`, check-relocation 0 bytes with no pointer,
link7 `--check` 0, count-windows `--shifts -2:2 --check` OK, gen-ide `--check` OK.

**Left:** the render queue crash (#4601); the default pipelines' render callback and lights to PC's D3D9 rules:
material colour on unlit meshes, lit materials, the shaders' three directional lights, fog (#4602); matfx and skin2
(#4450); PC's building and car pipelines (#4451: they fall back to the default pipeline now, so no night colours and
no env maps); the shaders' ×1.5 and other mobile looks (#4453, #4580).
