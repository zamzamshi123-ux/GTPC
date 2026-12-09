# 2026-12-04: CJ surfaces after a dive as fast at every frame rate (GTA_FIXES, fps2, #4956)

Part of #4427, item 3 of #4956's list ("can't dive", left by fps1: "deep diving and surfacing"). The reference for
these fixes is 25 fps (the user's choice).

**Measured.** A scratch hook added to `scene-hook.patch` (not committed) puts CJ in the sea off Santa Maria Beach
(330, -2800, deep enough that he never reaches the bed), the fixed camera behind him, holds the stick forward for
20 s and the fire button for 0.3 s at 1 s (a dive), logging CJ's position, speed and swim state every frame. The
frame rate is held by `$GTASA_SCENE_FPS`; uncapped is the headless i386 port's own rate. Same code as PC, the
swimming fix (#4964) in:

| rate | PC: under | PC: rise | PC: surfaced | fix: under | fix: rise | fix: surfaced |
| --- | --- | --- | --- | --- | --- | --- |
| 25 fps | 4.5 s | 0.83 m/s | 6.6 s | 4.5 s | 0.83 m/s | 6.6 s |
| 30 fps | 4.5 s | 0.84 m/s | 6.6 s | 4.5 s | 0.84 m/s | 6.6 s |
| 140 fps | 5.1 s | 0.55 m/s | 7.1 s | 4.4 s | 0.87 m/s | 6.5 s |
| 300 fps | 10.0 s | 0.24 m/s | 12.0 s | 4.4 s | 0.87 m/s | 6.4 s |
| uncapped (~800 fps) | 17.9 s+ | 0.04 m/s | still under at 20 s | 4.3 s | 0.87 m/s | 6.4 s |

("rise": the vertical speed 0.5-2.5 s after the deepest point, -3.3 to -3.5 m at every rate.) Left for 60 s, PC
uncapped kept CJ under for 34.7 s; he surfaced at 36.8 s, his health untouched. The swimming task asks
for 0.01 a time step up (`SWIM_UWATER_FLOAT_UP`) and the buoyancy carries him further; logging his speed through the
frame showed the buoyancy left out on one frame in three uncapped, gravity still on.

An Infernus dropped into the sea (with the car-sinking fix of the same day, so that it floats at every rate) shows
the same on cars: in its first 12 s it bobs between -1.1 and +0.3 m at 25 fps; without this fix, uncapped, between
-1.1 and -0.6 m (it can't rise back), with it -1.2 to +0.3 m.

**Cause.** `cBuoyancy::CalcBuoyancyForce` (every floating ped, car, bike, train and object) gives an impulse of
`VolumeUnderWater * BuoyancyConstant * time step`, and drops it (`Max(0, impulse - momentum)`, always 0 there) when
the thing's rising momentum is over 4 times that impulse. The impulse is so much a time step, the momentum isn't, so
the limit on the rising speed is too: for a ped fully under water 1.76 m/s times the time step, 3.5 m/s at 25 fps,
0.6 at 140, 0.3 at 300, under 0.1 uncapped. CJ's float-up (0.5 m/s plus the buoyancy) is over it from about 100 fps.

**The change.** Under `#if defined(GTA_FIXES)`: the momentum is compared with 4 times a 25 fps frame's impulse
(`VolumeUnderWater * BuoyancyConstant * 50/25`), so the limit is a speed, 25 fps's at every rate. At 25 fps nothing
changes.

Not followed: the surfacing turn's damping (`m_fDiveSurfaceSpeed *= SWIM_SURFACE_SPEED_DECAY` a frame, fps1's
suspect) is per frame too, but with this fix CJ surfaces at 6.4-6.6 s at every rate, so it shows little.
