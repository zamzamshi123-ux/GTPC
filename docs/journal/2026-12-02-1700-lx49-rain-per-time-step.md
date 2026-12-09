# 2026-12-02: the rain's particles by game time, not by frame (GTA_FIXES, lx49, #4799)

Part of #4427; asked for by the user after lx48's finding (#4799): `CWeather::AddRain` adds one `prt_sand2` haze
sprite and `Rain * 5` drops of 15 + `Rain * 2` `prt_splash` particles each frame, and they age by the time step, so
grove-rain is far hazier at 90 fps than at 30.

**The change.** In `AddRain` (src/Game/Renderer/weather.cpp), under `#if defined(GTA_FIXES)`, a `for` in front of
the original `if (Rain > 0.1f || rainAlpha != 0.0f)` block runs it once per 2.0 of `CTimer::GetTimeStep()`, the
fraction carried in a static to the next frame (0, 1 or more times a frame, deterministic). 2.0 is 1/25 s: PC's
default frame limiter (osw.cpp waits until 1000 / `RsGlobal.maxFPS`, 33.3 ms, have gone, then flips on vsync) runs at 25 fps, as
lxp and lx23 measured on the port with the limiter on (time step 1.7-2.35). The original text is untouched (the `for`
and its counter are the only additions), so matching builds and `GTASA_FIXES=OFF` are PC's. `rainAlpha`'s ramp is
inside the block, so it now ramps by game time too. `StreamAfterRainTimer`, the sand storm and `RenderRainStreaks`
are as they were.

**Measured.** The x64 port with `scene-hook.patch` on the RX 5700 XT (GL ES 2, offscreen, only /dev/dri in the
sandbox), `GTASA_FIXES` on and off, frame rate held by `$GTASA_SCENE_FPS`, 2 runs x 6 frames each; frame means in
docs/linux-port.md ("The rain's frame-rate fix"). On: 96.9 / 96.0 / 96.5 / 98.1 / 95.5 at 25 / 30 / 60 / 90 / no
limit (103-108 fps). Off: 101.0 / 99.1 / 121.4 / 132.3 / 131.5, lx48's numbers again.

Docs: the `GTA_FIXES` table in docs/decompiling.md, and docs/linux-port.md.
