# 2026-12-04: a car gets one gear-change jolt a gear change at every frame rate (GTA_FIXES, fpsA, #4956)

Part of #4427 and #4956 (item 8: "cars shake and keep braking at ~100 fps, undrivable at 200+"). The reference for
these fixes is 25 fps.

**Measured.** A scratch hook on top of `port/linux/tools/scene-hook.patch` (not committed) puts CJ in an Infernus
(411) on Los Santos airport's south runway (1500, -2593.5), heading east, and forces pad 0's driving inputs
(`GetAccelerate`, `GetBrake`, `GetHandBrake`, `GetSteeringLeftRight`): nothing for 2 s, full throttle for 8 s, then
nothing for 10 s. The camera follows the car. Each frame it logs the car's speed, gear, revs, wheel states and
suspension, its turn speed in its own axes, and a count of the gear-change jolts `CAutomobile::ProcessControl` applies
(a counter in the scratch tree). The rate is held by `$GTASA_SCENE_FPS`; uncapped is the headless i386 port's own
rate (2,300-3,200 fps). Main is the port with `GTASA_FIXES` (so #4963's coasting fix and #4965's turn damping are in).
From 2 s into the throttle to its end:

| rate | main: jolts | main: pitch rate, max | main: nose up, max | fix: jolts | fix: pitch rate | fix: nose up |
| --- | --- | --- | --- | --- | --- | --- |
| 25 fps | 2 | 0.37 rad/s | 1.2° | 2 | 0.37 rad/s | 1.2° |
| 30 fps | 2 | 0.37 | 1.1° | 2 | 0.37 | 1.1° |
| 60 fps | 2 | 0.37 | 0.9° | 2 | 0.37 | 0.9° |
| 140 fps | 4 | 0.37 | 1.1° | 2 | 0.37 | 0.8° |
| 300 fps | 5 | 0.48 | 1.6° | 2 | 0.37 | 0.7° |
| uncapped | 8 | 1.94 | 5.7° | 2 | 0.37 | 0.7° |

Uncapped, the eight jolts came together at the change into 4th: the car's nose went up 5.7° and came down again.
Nothing else in the run changes with the fix: the speed at the end of the throttle is the same to within the runs'
own spread (49.9-50.0 m/s at 25 fps, 53.1-53.5 uncapped).

**Cause.** `CAEVehicleAudioEntity::JustFinishedAccelerationLoop` reports the end of the player's acceleration sound
(the audio's gear change, which raises `m_AudioGear` and sets `bAudioChangingGear`) while that sound plays its last
`AE_TIME_BEFORE_END_TO_STOP_ACC` (120) ms, then waits `AE_MIN_FRAMES_BETWEEN_AC_LOOPS` (10) **frames** before
reporting again. At 25 fps 10 frames are 400 ms, longer than the 120 ms window, so a loop's end is reported once. At
140 fps they're 71 ms and the same end is reported twice, at 300 fps up to four times, uncapped eight times. Each
report sets `bAudioChangingGear`, and `CAutomobile::ProcessControl` turns each one into a pitch impulse
(`GEARCHANGE_MULT * min(m_fTurnMass, 2500)` at the nose), the "shake" at each gear change.

**The change.** Under `#if defined(GTA_FIXES)`: `m_FramesAgoACLooped` counts the game clock's milliseconds
(`CTimer::GetTimeElapsedInMilliseconds`, which keeps the frames' fractions since #4943) and the wait is
`AE_MIN_FRAMES_BETWEEN_AC_LOOPS` frames of 25 fps, `AC_LOOP_FRAME_MS` (40) each. `RequestNewPlayerCarEngineSound`'s
"past the wait" value is the same in ms. At 25 fps nothing changes.

**The rest of item 8.** The "keep braking" is item 7, fixed by #4963: with `GTASA_FIXES=OFF` (PC's code, which also
caps the port at PC's ~139 fps through `Idle`), the same Infernus, off the throttle, lost 5.4 m/s² over 2 s at 30 fps,
8.3 at 60 and 11.1 at 140, its wheels locked on half the frames at 140. On main it's 4.7-4.95 m/s² at every rate.
