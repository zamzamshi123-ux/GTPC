# 2026-12-04: a car in the water floats as long at every frame rate (GTA_FIXES, fps2, #4956)

Part of #4427, found here while following #4956's "deep diving and surfacing": no player report on the list, but a
car driven into the sea goes straight down at high frame rates. The reference for these fixes is 25 fps (the user's
choice).

**Measured.** A scratch hook added to `scene-hook.patch` (not committed) makes an Infernus 3 m above the sea off
Santa Maria Beach (330, -2800) at the scene's start (it drops in during the scene's 4 s settle), puts CJ on a
30 m away (in the water too), and logs the car's position every frame for 30 s with a fixed camera. The frame rate
is held by `$GTASA_SCENE_FPS`; uncapped is the headless i386 port's own rate. Same code as PC. When the car is 3 m
under (seconds from the scene's ready point), and how far it bobbed in the first 12 s:

| rate | PC: 3 m under at | PC: first 12 s | fix: 3 m under at | fix: first 12 s |
| --- | --- | --- | --- | --- |
| 25 fps | 21.9 s | -1.06 to +0.32 m | 21.9 s | -1.06 to +0.32 m |
| 30 fps | 17.6 s | -1.17 to +0.29 m | 21.2 s | -1.08 to +0.31 m |
| 140 fps | 2.6 s | -15.8 to -0.1 m | 18.8 s | -1.15 to +0.27 m |
| 300 fps | 0.1 s | -20.0 to -2.9 m | 19.6 s | -1.14 to -0.01 m |
| uncapped (~800 fps) | 0.0 s | -23.3 to -5.6 m | 20.2 s | -1.13 to -0.62 m |

(Uncapped the fixed car floats but bobs little: that is `cBuoyancy::CalcBuoyancyForce`'s rising-speed limit, fixed
separately the same day; with both fixes it bobs -1.16 to +0.26 m and goes under at 17.9 s.) Once under, the fixed
car sinks faster at high rates (about 1.4 m/s against 0.75 at 25 fps), not followed here.

**Cause.** `CAutomobile::ProcessBuoyancy`, for a car that's drowning (buoyancy at least its weight, or a wheel out of
its travel), takes `m_fMass * 0.001 * PHYSICAL_GRAVITY` off `m_fBuoyancyConstant` every frame until it's 0.8 of the
car's weight. An Infernus starts at its handling's buoyancy, so at 25 fps the loss takes about 20 s, at 140 fps some
3 s, and uncapped under a second. Cars, quad bikes, planes and helicopters go through it (bikes and boats don't lose
buoyancy).

**The change.** Under `#if defined(GTA_FIXES)`: the loss is times the time step over 50/25, 25 fps's a frame. At
25 fps nothing changes.
