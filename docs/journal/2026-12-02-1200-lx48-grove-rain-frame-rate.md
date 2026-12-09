# 2026-12-02: grove-rain's haze on real D3D9 is PC's frame-rate dependence (lx48, #4799)

Part of #4427. lx43's laptop runs (#4798) had grove-rain much hazier on real D3D9 than the port: 8x8 41.5 (GTX 1050)
and 29.6 (HD 630), frame means 137 and 125 against the port's 96 (llvmpipe) and wine's 103. The laptop ran it at 90
and 81 fps, the port and wine at 25-38.

**The code.** `CWeather::AddRain`, called once a frame from `CWeather::Update`, adds per frame: one `prt_sand2`
sprite (the haze: `FxPrtMult_c` alpha `rainAlpha`, up to `Rain * 0.2`; life 5 s in effects.fxp) and `Rain * 5` drops,
each hit on the ground giving 15 + `Rain * 2` `prt_splash` particles (life 3.5 s). `Fx_c::Update` ages them by
`CTimer::GetTimeStepInSeconds()`, so the number alive is proportional to the frame rate. `rainAlpha`'s ramp (0.0025 a
frame) and `StreamAfterRainTimer` are per frame too, but only change how fast things settle. `RenderRainStreaks`
draws all `NUM_RAIN_STREAKS` every frame (their fall and fade are per frame, so they fall faster at a high frame rate,
but the number drawn is fixed). Android's `AddRain` has the same per-frame calls.

**The measurement.** The x64 port on the RX 5700 XT (GL ES 2, radeonsi; offscreen, only /dev/dri in the sandbox),
built with #4798's `scene-hook.patch` and a test-only switch that holds the real frame rate (`GTASA_SCENE_FPS`: a
wait in the hook's frame, from the scene's applied frame on). Three runs at each rate, 6 frames 1.5 s apart after
ready; frames with a lightning flash (mean over 170) left out. Medians in docs/linux-port.md ("grove-rain's haze goes
with the frame rate"): 103.5 at 30 fps, 130.9 at 78-81, 134.7 at 90, 131.4 uncapped (107-112). Against lx43's laptop
frames the 8x8 is 13-15 at 78-112 fps, the same as the laptop's two GPUs against each other (15.1), and 23-34 at 30.

**The control.** The same build with `AddRain` skipped on two frames of three (a local test switch), at 90 fps: frame mean 102.8 (95.2-123.2), 8x8 34.5 / 22.7 against the laptop, the same as at 30 fps (103.5, 33.7 / 22.9).
So the extra haze is all `AddRain`'s per-frame particles, not the renderer.

**Outcome.** Not a port difference; nothing changed in src/. grove-rain compares only at equal frame rates. The
frame-rate switch is now in `scene-hook.patch` (`$GTASA_SCENE_FPS`, which `side-by-side.py`'s runs
pass on from its environment). A `GTA_FIXES` fix (particles per time step) would change
the rain's look at most frame rates, so it's left for the user to ask for.
