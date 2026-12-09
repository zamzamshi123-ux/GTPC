# 2026-12-03: open car doors swing shut by game time, not by frame (GTA_FIXES, lx52, #4850)

Part of #4427. The user, playing the Linux port (i386, Vulkan on RADV, 95-110 fps), found that open car doors don't
swing shut when turning fast, as they do in the normal game. Their `gta_sa.set` has the frame limiter **off** (byte
2869, seven bytes after the first check byte 0x54, is 0), so the game runs at the GPU's rate. PC's limiter runs at
25 fps (lx49's note, #4799).

**Measured.** A scratch addition to `scene-hook.patch` (not committed) holds the scene's Infernus 4 m in the air.
Every frame it sets the car's heading, `m_vecMoveSpeed` (20 m/s along the heading) and `m_vecTurnSpeed` (w rad/s), with
no friction, so `CDoor::Process` gets a steady turn's centripetal push. Ten frames in, the front left door is set
swinging free and half open (`Open(0.5f)`), and its angle, speed and status are logged each frame. The time step is
forced to 50/fps for the frame's `PreRender`, a virtual frame rate, so both builds get the same inputs whatever their
real rate. These are the times until the door latches (status back to intact), 2 s per case:

| turn | 25 fps | 30 fps | 60 fps | 100 fps |
| --- | --- | --- | --- | --- |
| 1.0 rad/s | 0.400 s | 0.367 s | never | never |
| 1.5 rad/s | 0.320 s | 0.300 s | never | never |
| 2.0 rad/s | 0.280 s | 0.267 s | 0.183 s | never |
| 3.0 rad/s | 0.240 s | 0.200 s | 0.150 s | 0.120 s |

"Never" means the door reaches its frame too slowly to latch: it bounces (x -0.4), stays swinging free and is left
open. The Windows build (cl 13, `build.py --nonmatching --link7`, under wine) and the port give this same table, and
their 1736 logged angles agree to the log's 1e-6. So the port does what PC does at the same frame rate: the frame
rate itself is the cause.

**Cause.** `CDoor::Process` keeps `m_fAngVel` in radians per frame. Each frame it multiplies it by 0.97 (0.98 for a
boat's door, 0.92 for the fire truck's ladder), caps it at 0.5, adds it to the angle once, and latches a door only if
it shuts faster than 0.1 (`DOOR_SLAM_SHUT_SPEED`). The push is the change in the car's velocity over the frame, so it
goes with the time step. At 100 fps the damping is 4x harder per second, and a door has to shut at 10 rad/s instead of
2.5 rad/s to latch. `CAutomobile::ProcessSwingingDoor`'s bonnet drag is added once a frame too.

**The change.** Under `#if defined(GTA_FIXES)`, with the original in `#else`: `m_fAngVel` counts radians per 2.0 of
time step (1/25 s, the limiter's rate, as #4799's rain). Let `fFrames` be the time step / 2. The per-frame damping
factors are raised to the power `fFrames`, the angle moves by `m_fAngVel * fFrames`, the test for starting to move
compares the push with `DOOR_SPEED_MIN_LIMIT * fFrames`, and the bonnet's drag is multiplied by `fFrames`. The
caps, the latch speed and the bounces stay as they were, since they're in the same units. The swinging chassis
(`DOOR_FLAG_SPRING`) already damped by `Pow(rate, timestep)` and pushed by the time step; with the angle's step scaled
it's frame-rate independent too. At 25 fps (`fFrames` 1) nothing changes: the port's 25 fps logs with the fix on are
the same as with it off, except the door state left over from the case before.

With the fix (port, `GTASA_FIXES` on), the same cases at 25 / 30 / 60 / 100 fps:

| turn | 25 fps | 30 fps | 60 fps | 100 fps |
| --- | --- | --- | --- | --- |
| 1.0 rad/s | 0.400 s | 0.400 s | 0.400 s | 0.400 s |
| 1.5 rad/s | 0.320 s | 0.333 s | 0.317 s | 0.320 s |
| 2.0 rad/s | 0.280 s | 0.267 s | 0.283 s | 0.280 s |
| 3.0 rad/s | 0.240 s | 0.233 s | 0.233 s | 0.230 s |

The Windows build compiled by cl 13 with the fix gives the same logs (2240 angles, to 1e-6). That build needed a `#define GTA_FIXES` at the top of both files: `build.py --nonmatching --link7 --fixes` and `link7.py --nonmatching --fixes` compile a fully matching unit as the matching build does, without the define (#4851). 0.5 rad/s doesn't latch at either 25 or 100 fps. A bonnet half open at 25 m/s straight ahead flies open and off in
0.4 s at both 25 and 100 fps.

Left as it was: `CDoor::ProcessImpact` (a door popping open) compares each frame's change in velocity with a fixed
limit. A crash's impulse lands in one frame at any frame rate, but steady braking or turning pushes less per frame at
high fps, so doors pop open a little less readily there.

Docs: the `GTA_FIXES` table in docs/decompiling.md.
