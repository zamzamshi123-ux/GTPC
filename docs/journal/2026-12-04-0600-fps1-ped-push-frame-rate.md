# 2026-12-04: CJ no longer shoves parked cars along at high frame rates (GTA_FIXES, fps1, #4956)

Part of #4427. The user, playing with the frame limit off, saw CJ move vehicles and other things by walking into
them. PC's own limiter gives 30 fps.

**Measured.** A scratch addition to `scene-hook.patch` (not committed) holds the pad's stick forward from the scene's
ready point (`CPad::UpdatePads`' state set at the top of `CGame::Process`), with the fixed camera behind CJ, who stands
1.5 m from the side of a parked Infernus (status abandoned, as parked cars are) at Grove Street. It logs the car's and
CJ's positions every frame for 13 s (10 s pushing). The frame rate is held by `$GTASA_SCENE_FPS`; uncapped is the
headless port's own rate. Headless i386 port, same code as PC. Car speed while CJ runs into it (m/s; fastest
1-second window, then the car's whole travel):

| rate | PC: fastest second | PC: travel in 13 s | fix: fastest second | fix: travel |
| --- | --- | --- | --- | --- |
| 30 fps | 0.27 | 2.5 m | 0.27 | 2.5 m |
| 60 fps | 0.63 | 2.9 m | 0.26 | 2.3 m |
| 140 fps | 2.1-2.4 | 3.7 m | 0.26 | 2.2 m |
| 300 fps | 3.6 | 8.3-8.8 m | 0.32-0.38 | 2.2-2.6 m |
| uncapped (~1400 fps) | 4.9 | 11.8-12.3 m | 0.44-0.56 | 2.6-2.8 m |

Three runs of each gave the same figures to 0.05 m/s. At 140 fps and above PC's car shoots off at nearly CJ's running
speed until CJ loses it; with the fix it creeps along as at 30 fps. Sprinting (5 taps a second): PC 0.32 / 2.8 / 5.9
m/s at 30 / 140 / uncapped, the fix 0.32 / 0.37 / 0.54. Walking moves the car 0.06-0.07 m/s at every rate either way,
and a Patriot (2500 kg) 0.15-0.18 m/s at every rate either way: friction holds them at every rate.

**Cause.** A standing ped's speed is its animation's, given back every frame (`CPed::UpdatePosition` sets
`m_vecMoveSpeed` to `m_vecCurrentVelocity`), so a ped walking into a car hits it again every frame.
`CPhysical::ApplyCollision`'s branch for a ped against anything but a ped (and `ApplySoftCollision`'s twin) treats
each hit as an inelastic collision and gives the car the speed of one, `Vb2`. At 30 fps the car's tyres
(`CVehicle::ProcessWheel`, grip of so much speed a time step) take all of it off again by the next frame, so the car
moves at that one hit's speed, about 0.27 m/s. Logged: 1.5 hits a frame at 30 and 60 fps, the same impulse a hit; the
impulse a second doubles at 60 fps. At high frame rates the hits come more often and the tyres' grip a frame gets
smaller, so the speed left over from each hit adds up, and the car is driven towards CJ's own speed.

Scaling the hit by the time step (an impulse a second, the usual fix) was tried and is wrong here: with the tyres
taking a frame's speed off at once, the car then moves 0.08 m/s at 60 fps, 0.04 at 140 and nothing uncapped.

**The change.** Under `#if defined(GTA_FIXES)`: above PC's frame rate (a time step under 1.5, about 33 fps), a
standing ped's hit gives the thing no more speed along the normal than the same hit would from rest, which is what
every 30 fps hit gives it, and nothing if it's already moving away that fast (`PedPushSpeed` in Physical.cpp:
`Vb2 = max(Vb2, min(Vb, Vb2 from rest))`, normals pointing at the ped). The ped's own response, impacts (a ped not
standing: falling, thrown, ragdoll), peds against peds and anything with moving infinite mass are PC's. At 30 fps and
below nothing changes. Objects (bins, boxes) go through the same branch.

Left as found: uncapped (1000+ fps) the car still gets about 0.3-0.5 m/s, a little over 30 fps's 0.27.
