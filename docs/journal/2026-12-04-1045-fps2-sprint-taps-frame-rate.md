# 2026-12-04: a sprint tap is worth as much at every frame rate (GTA_FIXES, fps2, #4956)

Part of #4427, item 30 of #4956's list (found by fps1 while fixing the swimming speed): tapping the sprint button
gives more at low frame rates. The reference for these fixes is 25 fps (the user's choice).

**Measured.** A scratch hook added to `scene-hook.patch` (not committed) puts CJ in the sea off Santa Maria Beach
(330, -2100) with the fixed camera behind him, holds the stick forward for 8 s and taps the sprint button 5 times a
second from 1 s (`CPad::UpdatePads`' state set at the top of `CGame::Process`), logging CJ's position and
`m_fSprintControlCounter` every frame. The frame rate is held by `$GTASA_SCENE_FPS`; uncapped is the headless i386
port's own rate. Same code as PC, swimming fix (#4964) in. Over seconds 2-7:

| rate | PC: crawl | PC: counter | fix: crawl | fix: counter |
| --- | --- | --- | --- | --- |
| 25 fps | 5.17 m/s | 6.9 | 5.17 m/s | 6.9 |
| 30 fps | 5.34 m/s | 7.7 | 5.38 m/s | 7.9 |
| 140 fps | 4.59 m/s | 1.4 | 5.23 m/s | 7.3 |
| 300 fps | 4.61 m/s | 1.4 | 5.21 m/s | 7.2 |
| uncapped (~790 fps) | 4.60 m/s | 1.4 | 5.20 m/s | 7.2 |

Repeat runs gave the same figures to 0.01 m/s. 30 fps sits a little above 25 fps either way: at 25 fps a 100 ms
press is held for three 40 ms frames (120 ms), at 30 fps for three 33 ms frames, so its taps differ in their hold and
release time, not in the tap. Sprinting on foot (Grove Street, the same taps) ran 6.70 m/s at every rate, PC and fix
alike: the run's speed doesn't grow with the counter past the threshold.

**Cause.** `CPlayerPed::ControlButtonSprint` adds `fTapAdd` (4.0) on the frame the button goes down and the held
button's `fHoldSub` (0.7 a time step) on every other frame it's down. The press frame skips its hold subtraction, so
each tap is worth one frame's subtraction more than the held button: 1.4 at 25 fps, 1.2 at 30, 0.25 at 140, 0.1 at
300. Five taps a second at 140 fps net about 6 less a second than at 25 fps, and the counter falls to the held floor
of 1.

**The change.** Under `#if defined(GTA_FIXES)`: the tap adds `fHoldSub * (50/25 - time step)` more, a 25 fps frame's
subtraction less this frame's, so a tap is worth what it is at 25 fps at every rate. At 25 fps nothing changes; below
it the extra is negative, as a lower rate's tap is worth more. The swimming crawl, underwater sprint, sprinting on
foot and pedalling all count through this function.
