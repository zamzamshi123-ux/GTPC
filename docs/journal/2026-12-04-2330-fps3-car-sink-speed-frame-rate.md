# 2026-12-04: a car in the water goes under and sinks at the same time and speed at every frame rate (GTA_FIXES, fps3, #4956)

Part of #4427 and #4956 (row 31). The user, after #4998: "shouldn't the Infernus go under at the same speed on both
fps?" The reference for these fixes is 25 fps (the user's choice).

**Measured.** fps2's scene (the scene hook of `scene-hook.patch`, not committed): an Infernus made 3 m above the sea
off Santa Maria Beach (330, -2800), dropped in during the 4 s settle, its position, buoyancy constant, buoyancy fraction
and vertical speed logged every frame for 40 s with a fixed camera. The rate is held by `$GTASA_SCENE_FPS`; uncapped is
the headless i386 port's own rate (about 1,500 fps). #4998 and #4996 in. Seconds from the scene's ready point:

| rate | PC: 3 m under at | PC: sinking, once under | PC: first 12 s | fix: 3 m under at | fix: sinking | fix: first 12 s |
| --- | --- | --- | --- | --- | --- | --- |
| 25 fps | 21.9 s | 0.77 m/s | -1.04 to +0.33 m | 21.9 s | 0.77 m/s | -1.04 to +0.33 m |
| 30 fps | 21.2 s | 0.89 m/s | -1.06 to +0.32 m | 21.9 s | 0.77 m/s | -1.04 to +0.33 m |
| 140 fps | 18.6 s | 1.35 m/s | -1.14 to +0.27 m | 21.9 s | 0.76 m/s | -1.04 to +0.34 m |
| 300 fps | 18.2 s | 1.42 m/s | -1.15 to +0.27 m | 21.9 s | 0.76 m/s | -1.05 to +0.34 m |
| uncapped | 17.9 s | 1.47 m/s | -1.16 to +0.26 m | 21.9 s | 0.76 m/s | -1.05 to +0.34 m |

("sinking": 26-36 s, the buoyancy at its 0.8 floor.) With the fix the whole 40 s track is within 0.06 m of 25 fps's at
every rate. The buoyancy loss of #4998 already runs the same at every rate (0.8 of the weight at 21.7 s everywhere).

**Cause.** Nothing left in `CAutomobile::ProcessBuoyancy` is counted in frames: the water's drag is
`Pow(Max(0.5, 1 - 0.05 * fraction), ts)`, gravity and the buoyancy are so much a time step, and the `-0.1` clamp
(5 m/s) never bites. It's their order. `CPhysical::ProcessControl` adds the frame's gravity to the speed, then
`ProcessBuoyancy` damps the speed and only then adds the buoyancy. Over a long frame the drag takes a share of that
frame's gravity off and none of the buoyancy: at 25 fps (2 time steps) about a tenth. Logged once under: the speed
swings each frame between -0.031 (after gravity) and -0.015 a time step (after the buoyancy, what moves the car),
0.77 m/s. Uncapped there's no swing and the car sinks at the continuous rate, 1.47 m/s. Afloat it's the same effect:
the car rides where the buoyancy equals the gravity the drag leaves, so at high rates it floats lower and goes under
sooner. As a fixed point: 25 fps settles at `2 (b - g P) / (1 - P)` a time step (P = a 25 fps frame's drag,
`base^2`), a step h at `h (b - g base^h) / (1 - base^h)`.

**The change.** Under `#if defined(GTA_FIXES)`, after the drag: the vertical speed is moved to where 25 fps's frames
would take it over this time step: the change they settle towards (`2 (b - g P)`), to the share of it this step's
drag gives (`(1 - fPow) / (1 - P)`), in place of PC's `(b - g fPow) h`. `WATER_DRAG_FRAME_TIME_STEP` (2.0, PC's 25 fps
frame in time steps) names the reference. At 25 fps the correction is 0. Cars, quad bikes, planes and helicopters go
through it (the Vortex's hover branch, which skips the drag, doesn't).

**Bikes and boats.** `CBike::ProcessBuoyancy` adds the buoyancy before the drag, so the drag takes gravity and
buoyancy alike and the depth a bike floats at doesn't depend on the rate (and bikes don't lose buoyancy). Headless,
an empty NRG-500 dropped in the sea stopped dead wherever it slowed (vertical speed 0, 3 m up at 25 fps, 2.4 m under
at 140): its abandoned-bike handling, not followed here. A Dinghy (`ProcessBoatControl`) bobs the same at every rate:
-0.82 to +0.32 m at 25 fps, -0.85 to +0.29 m uncapped over 40 s.
