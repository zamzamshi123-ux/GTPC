# 2026-12-04: boats plane and the Skimmer takes off the same at every frame rate (GTA_FIXES, fpsB, #4956)

Part of #4427 and #4956 (row 14: "the Skimmer's take-off speed differs with the limiter"). The reference for these fixes
is 25 fps.

**Measured.** A scratch addition to `scene-hook.patch` (not committed): the scene's vehicle made on the sea off Santa
Maria Beach (330, -2800), CJ put in it as its driver (`CCarEnterExit::SetPedInCarDirect`, status player, engine on),
then 2 s later the throttle held (the pad's Cross, set after `CPad::UpdatePads`) with the stick centred for 40 s,
the vehicle's forward speed and height over the water logged. The rate is held by `$GTASA_SCENE_FPS`; uncapped is the
headless i386 port's own rate. Headless port at origin/main (GTA_FIXES on), with and without the change. The Skimmer
counts as airborne once it is 2 m above where it floated:

| rate | PC: Skimmer airborne at | PC: speed after 5 s | fix: airborne at | fix: speed after 5 s |
| --- | --- | --- | --- | --- |
| 25 fps | 7.1 s | 22.0 m/s | 7.2 s | 21.9 m/s |
| 30 fps | 8.0 s | 18.9 m/s | 7.4 s | 21.6 m/s |
| 60 fps | never (7.2 m/s at most) | 4.2 m/s | 7.7 s | 21.5 m/s |
| 140 fps | never (5.3 m/s) | 3.1 m/s | 7.7 s | 21.2 m/s |
| 300 fps | never (4.9 m/s) | 2.8 m/s | 7.9 s | 21.2 m/s |
| uncapped (~1,850 fps) | never (4.7 m/s) | 2.6 m/s | 7.8 s | 21.2 m/s |

A build without GTA_FIXES gives the Skimmer 7.0 s at 25 fps, 7.9 s at 30, 20.7 s at 60 and never at 140. Boats go
through the same code. A Speeder the same way:

| rate | PC: top speed | PC: after 5 s | fix: top speed | fix: after 5 s |
| --- | --- | --- | --- | --- |
| 25 fps | 52.3 m/s | 47.6 m/s | 52.5 m/s | 47.1 m/s |
| 30 fps | 52.7 m/s | 46.8 m/s | 52.8 m/s | 46.8 m/s |
| 60 fps | 51.8 m/s | 46.3 m/s | 52.7 m/s | 46.3 m/s |
| 140 fps | 32.4 m/s | 27.4 m/s | 53.2 m/s | 47.0 m/s |
| 300 fps | 26.8 m/s | 23.9 m/s | 52.6 m/s | 47.4 m/s |
| uncapped (~2,050 fps) | 23.8 m/s | 23.6 m/s | 51.3 m/s | 47.1 m/s |

**Cause.** `CVehicle::ProcessBoatControl` (boats, and the Skimmer through `CAutomobile::ProcessControl`) lifts a planing
hull by `fAquaplaneForce * BuoyancyForce.z * speed² * time step * 0.5`, capped at `fAquaplaneLimit` of the weight a time
step. `BuoyancyForce.z` is already an impulse of so much a time step (`cBuoyancy`'s buoyancy times the time step), so
the lift is the time step squared: per second it falls with the frame rate. At 25 fps the extra factor is 1. With less
lift, more of the hull stays in the water, and `ApplyBoatWaterResistance`'s drag (the volume under water squared) holds
the boat back. A Speeder is hardly slowed at 60 fps, and loses 40% of its top speed at 140 fps, 55% uncapped. The
Skimmer can't climb out of the water from 60 fps, and crawls along at under 7 m/s.

**The change.** Under `#if defined(GTA_FIXES)`: the lift takes half 25 fps's time step (`AQUAPLANE_TIME_STEP`, 2.0)
in place of half the frame's. At 25 fps nothing changes.

Left as found: with the fix, the Skimmer's climb after take-off is a little slower at high frame rates (135 m in 40 s
uncapped against 154 m at 25 fps), and a boat at rest floats higher at high frame rates (a Speeder sits 0.31 m higher
uncapped than at 25 fps), with or without the fix.
