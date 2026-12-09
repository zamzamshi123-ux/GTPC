# 2026-12-04: vehicles keep spinning in the air as at 30 fps (GTA_FIXES, fps1, #4956)

Part of #4427, from #4956's list of reported high-frame-rate problems: players report cars rotating far too slowly
in the air ("moon physics"), so that the driving school's "Alley Oop" 360 can't be done, and handbrake turns being
slow. PC's own limiter gives 30 fps.

**Measured.** A scratch addition to `scene-hook.patch` (not committed) lifts the scene's Infernus 60 m above Grove
Street at the scene's ready point, stops it and sets its turn speed to 0.05 rad a time step (2.5 rad/s) about the
world's x axis, then logs its up vector every frame. The frame rate is held by `$GTASA_SCENE_FPS`; uncapped is the
headless port's own rate. Headless i386 port, same code as PC. Total angle turned (degrees) and the turn speed left
(rad a time step) after 0.5, 1 and 2 s, before it lands:

| rate | PC 0.5 s | PC 1 s | PC 2 s | fix 0.5 s | fix 1 s | fix 2 s |
| --- | --- | --- | --- | --- | --- | --- |
| 30 fps | 71 (0.043) | 128 (0.037) | 219 (0.027) | 71 (0.043) | 128 (0.037) | 219 (0.027) |
| 60 fps | 64 (0.037) | 110 (0.027) | 168 (0.015) | 69 (0.043) | 126 (0.037) | 217 (0.027) |
| 140 fps | 52 (0.025) | 78 (0.012) | 96 (0.003) | 67 (0.043) | 125 (0.037) | 216 (0.027) |
| 300 fps | 37 (0.011) | 45 (0.002) | 48 (0.000) | 67 (0.043) | 124 (0.037) | 216 (0.027) |
| uncapped (~1200 fps) | 12 (0.000) | 12 | 13 | 67 (0.043) | 124 (0.037) | 215 (0.027) |

**Cause.** `CPhysical::ApplyAirResistance`, run once a frame from `CPhysical::ProcessControl`, damps the move speed
of vehicles (and of anything with an air resistance of 0.1 or less) by `Pow(1 - drag, time step)`, but their turn
speed by a flat `0.99` a frame. At 30 fps that's 26% a second; at 140 fps 76%, at 300 fps 95%, uncapped all of it
within a few frames. On the ground the same damping adds to the tyres' own, so a car's yaw (handbrake turns, spins)
dies faster at high frame rates too.

**The change.** Under `#if defined(GTA_FIXES)`: the turn speed is damped by 0.99 to the power of the time step over
50/30, 0.99 a frame of PC's 30 fps. At 30 fps nothing changes.
