# 2026-12-04: CJ swims at the same speed at every frame rate (GTA_FIXES, fps1, #4956)

Part of #4427, from #4956's list of reported high-frame-rate problems: players report swimming "2-4x slower" at
60-110 fps and barely possible above 200 fps, and not being able to dive from about 45 fps. PC's own limiter gives
30 fps.

**Measured.** A scratch addition to `scene-hook.patch` (not committed) puts CJ in the sea off Santa Maria Beach
(330, -2000) and holds the pad's stick forward for 8 s (`CPad::UpdatePads`' state set at the top of
`CGame::Process`), the fixed camera behind him, logging his position every frame. The frame rate is held by
`$GTASA_SCENE_FPS`; uncapped is the headless port's own rate. Headless i386 port, same code as PC. Swimming speed
over seconds 2-7 (m/s):

| rate | breaststroke, PC | breaststroke, fix | crawl (sprint tapped 5 a second), PC | crawl, fix |
| --- | --- | --- | --- | --- |
| 30 fps | 3.85 | 3.84 | 5.42 | 5.42 |
| 60 fps | 1.93 | 3.84 | 2.32 | 4.63 |
| 140 fps | 0.84 | 3.84 | 0.99 | 4.58 |
| 300 fps | 0.43 | 3.84 | 0.48 | 4.60 |
| uncapped (800-1300 fps) | 0.17 | 3.84 | 0.24 | 4.61 |

PC's speed goes as 1 / frame rate.

**Cause.** `CTaskSimpleSwim::ProcessSwimmingResistance` builds the swimming speed from the ped's
`m_extractedVelocity`, which is how far the animation moved the root bone this frame (`RpAnimBlendClumpUpdateAnimations`
writes the translation's change into it), and takes it as a speed in units a time step. On land
`CPed::CalculateNewVelocity` divides the same value by the time step; the swimming code doesn't (Android's does; PC's
comment there already says so). So a frame's move, shorter at a higher rate, becomes a lower speed. Underwater the
stroke is built the same way, while `SWIM_UWATER_FLOAT_UP` is a speed, so at high frame rates the float up outweighs
the stroke: the reports of not being able to dive.

**The change.** Under `#if defined(GTA_FIXES)`: the extracted move is multiplied by (50/30) / the time step (below
0.01 the time step is taken as 0.01, as on land), turning it into the speed PC gives it at 30 fps, in the surface,
dive and underwater states (AI peds' swimming goes through the same function). At 30 fps nothing changes.

Left as found:
- **Crawl at 30 fps is 15% faster than at 60 fps and above** (5.42 against 4.6 m/s, with the fix). The sprint
  counter (`CPlayerPed::ControlButtonSprint`) adds a tap's 4.0 on the frame the button goes down and skips that
  frame's hold subtraction (0.7 a time step), so a tap is worth one 30 fps frame's subtraction (1.2) more there than at
  300 fps (0.1). The same holds for sprinting on foot and pedalling.
- **Diving deep**: in the test spot the sea bed is 3 m down, and at 60-140 fps (PC and fix alike) CJ came up within
  8 s where at 30 fps he stayed down. The underwater surfacing speed is damped by a per-frame factor
  (`m_fDiveSurfaceSpeed *= SWIM_SURFACE_SPEED_DECAY`); not followed further here.
