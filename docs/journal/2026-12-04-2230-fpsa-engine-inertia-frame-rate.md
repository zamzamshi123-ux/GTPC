# 2026-12-04: cars accelerate the same at every frame rate (GTA_FIXES, fpsA, #4956)

Part of #4427 and #4956 (item 11: "vehicles slower uncapped", a weak report). The reference for these fixes is 25 fps.

**What item 11 is.** Off the throttle, PC's cars slowed much harder at high frame rates (item 7, fixed by #4963). With
`GTASA_FIXES=OFF` an Infernus coasting from 50 m/s lost 5.4 m/s² over 2 s at 30 fps and 11.1 at 140. That's the
"slower". At full throttle it's the other way round, and on main (with every fix so far) it still is: cars accelerate
faster the higher the frame rate. The gear-change jolts of #5149 also slow a car uncapped (an Admiral got 14 jolts
where 25 fps gives 2), so the runs below with both fixes are the cleanest.

**Measured.** Same scratch hook as #5149's journal entry (scene hook plus forced pad inputs, not committed): LS
airport's south runway heading east, nothing for 2 s, full throttle for 8 s, then nothing. The rate is held by
`$GTASA_SCENE_FPS`; uncapped is the headless i386 port's own rate (2,300-3,200 fps). Times are from the throttle
going on. Speeds are in m/s. "ef" is the transmission's engine force factor (`m_fEngineForce`), averaged over 2nd
gear.

Infernus (411):

| rate | main: ef 2nd | main: 0-100 km/h | main: 2 s | main: 8 s | fix: ef 2nd | fix: 0-100 km/h | fix: 2 s | fix: 8 s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 25 fps | 0.764 | 2.64 s | 23.2 | 50.0 | 0.764 | 2.68 s | 23.2 | 49.9 |
| 30 fps | 0.796 | 2.57 s | 23.9 | 50.5 | 0.763 | 2.70 s | 23.1 | 49.8 |
| 60 fps | 0.888 | 2.33 s | 25.6 | 52.0 | 0.762 | 2.68 s | 23.0 | 49.7 |
| 140 fps | 0.950 | 2.21 s | 26.3 | 52.9 | 0.761 | 2.72 s | 22.6 | 49.6 |
| 300 fps | 0.976 | 2.15 s | 26.6 | 53.2 | 0.761 | 2.72 s | 22.6 | 49.6 |
| uncapped | 0.996 | 2.11 s | 26.9 | 53.1 | 0.763 | 2.72 s | 22.6 | 49.6 (with #5149) |

Admiral (445):

| rate | main: 0-100 km/h | main: 8 s | fix: 0-100 km/h | fix: 8 s |
| --- | --- | --- | --- | --- |
| 25 fps | 4.44 s | 37.0 | 4.48 s | 36.9 |
| 60 fps | 4.07 s | 38.2 | 4.42 s | 37.0 |
| 140 fps | 3.87 s | 38.8 | 4.39 s | 37.0 |
| 300 fps | 3.81 s | 39.0 | 4.39 s | 37.0 |
| uncapped | 4.20 s (14 jolts) | 38.2 | 4.39 s (with #5149) | 37.0 |

At 25 fps the two builds differ only by the runs' own spread. At 25 fps the logged speed moves 0.3-0.4 m/s a frame,
and the real clock's frame lengths vary. Without #5149 the fixed build uncapped got 25 jolts in the Admiral (5.02 s
to 100 km/h, 33.9 m/s at 8 s). That's why the uncapped rows are with both fixes.

**Cause.** `cTransmission::CalculateDriveAcceleration`, for a car (bikes pass no revs pointer), works out the new
revs from the speed and takes the drive force down by the engine's inertia: `1 - (new revs - last revs) *
m_fEngineInertia`, clamped to 0.1-1. The revs' rise there is since the last frame. It then smooths the factor,
keeping `TRANSMISSION_SMOOTHER_FRAC` (0.85) of the last frame's. Both are once a frame. At high frame rates the revs
rise less a frame, so the inertia takes less off, and the smoothing reaches that value sooner. Uncapped the factor
is 1 and a car has all its force.

**The change.** Under `#if defined(GTA_FIXES)`: the revs' rise is scaled to a 25 fps frame at this frame's rate,
times `ENGINE_INERTIA_FRAME_TIME_STEP / time step` (2.0, PC's 25 fps frame in time steps). The smoothing keeps
`TRANSMISSION_SMOOTHER_FRAC_PER_TIME_STEP` to the power of the time step (0.9219544, the square root of 0.85: #5137's
rule for a factor once a frame). At 25 fps nothing changes. At a gear change down the revs jump within one frame and
the factor is 0.1 for that frame at any rate. The smoothing gives that frame only its time step's share, as 25 fps's
frames would.
