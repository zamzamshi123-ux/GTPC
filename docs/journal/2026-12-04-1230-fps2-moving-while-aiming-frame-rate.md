# 2026-12-04: CJ can move while aiming at every frame rate (GTA_FIXES, fps2, #4956)

Part of #4427, item 16 of #4956's list: players report that they can't move while aiming above about 70 fps. The
reference for these fixes is 25 fps (the user's choice).

**Measured.** A scratch hook added to `scene-hook.patch` (not committed) gives CJ an M4 at Grove Street, lets the
game's own camera follow him, holds the target button from 1 s and the stick forward (or forward and right) from
2 s, and logs his position every frame. The frame rate is held by `$GTASA_SCENE_FPS`; uncapped is the headless i386
port's own rate. Same code as PC. Walking speed over seconds 3-7, aiming:

| rate | PC: forward | PC: diagonal | fix: forward | fix: diagonal |
| --- | --- | --- | --- | --- |
| 25 fps | 1.67 m/s | 1.17 m/s | 1.67 m/s | 1.17 m/s |
| 30 fps | 1.67 m/s | | 1.67 m/s | |
| 34 fps | 1.67 m/s | | 1.67 m/s | |
| 37 fps | 0 | | 1.67 m/s | |
| 60 fps | 0 | 1.17 m/s | 1.67 m/s | 1.17 m/s |
| 75 fps | | 1.17 m/s | | 1.17 m/s |
| 140 fps | 0 | 0 | 1.67 m/s | 1.17 m/s |
| 300 fps | 0 | | 1.67 m/s | |
| uncapped (~1400 fps) | 0 | 0 | 1.68 m/s | 1.17 m/s |

**Cause.** `CTaskSimpleUseGun::ControlGunMove` moves the gun task's move command towards the stick by at most
`USE_GUN_MOVE_MAX_ACCEL` (0.07) a time step on each axis. `CTaskSimpleUseGun::SetMoveAnim` then treats a command
whose `|x| + |y|` is under `USE_GUN_MIN_MOVE` (0.1) as no move: the stance animation, and the command zeroed. So the
ramp starts from 0 again every frame, and the ped only moves if one frame's step reaches 0.1: a time step of 1.43
(35 fps) on one axis, of about 0.71 (70 fps) with both axes stepping. The 75 fps run's diagonal still moved: its
13-14 ms frames give some steps over.

**The change.** Under `#if defined(GTA_FIXES)`: while the command is under the minimum, its step is at least
25 fps's (0.14), so it starts as at 25 fps, then ramps at the usual rate. A stick under the minimum still gives no
move (the command reaches the stick's value and is zeroed as before). At 25 fps nothing changes. AI peds moving
with a gun go through the same function.
