# 2026-12-04: the pool game at high frame rates: the shot is the script's, the english is the game's (GTA_FIXES, pool1, #4956)

Part of #4427 and #4956. The user, playing the 64-bit Linux port uncapped: in the pool game "balls do not move"
when CJ shoots. The reference for these fixes is 25 fps (the user's choice).

**Measured.** A scratch hook added to `scene-hook.patch` (not committed) puts CJ by the pool table of the Lil'
Probe Inn (interior 18, `countn2_stream1.ipl`'s `k_pooltablesm` at -225.74, 1396.24), ends the new game's mission
scripts so a game can start, and drives a real game: triangle (the table brain `pool_script.scm` launches main.scm's
mission 9, POOL2), SPACE past the wager and the aiming, then the mouse pulled back for 1 s at 400 units a second and
pushed at 1000 units a second (the same movement a second of game time at every rate). It logs POOL2's locals and
the balls every frame. The rate is held by `$GTASA_SCENE_FPS`; uncapped is the headless i386 port's own rate. The
shot's speed (what POOL2 gives `SET_OBJECT_VELOCITY` for the cue ball):

| rate | shot |
| --- | --- |
| 25 fps | 1.63 m/s |
| 30 fps | 1.36 m/s |
| 140 fps | 0.126 m/s |
| 300 fps | 0.047 m/s |
| uncapped (~2700 fps) | 0.005 m/s |

The game's ball physics aren't it: two balls made on a table by the hook, the cue ball given 2 m/s, roll, collide
and stop the same at 25 and 140 fps (`CPhysical`'s pool-ball code, `ApplyFriction`'s table friction, the cushions
and the pockets are all per time step, and pool balls never go static).

**Cause: POOL2 (main.scm).** The cue's target is the summed mouse movement (`246@ = 0.2 - 0.2 * sum / 128`); every
frame the drawn cue `247@` follows it by a third of the gap (at least 0.01) and snaps to it under 0.05; when the
target passes 0.25 the shot is `(246@ - 247@) / 0.1` m/s. The shot is the cue's lag, and the lag is a frame's: above
~31 fps the cue snaps every frame and the shot is one frame's mouse movement, 1/fps. Also per frame there: slow balls
(under 0.05 m/s) damped by 0.9, the cue ball's english decayed by 0.98, the cue tip cursor moved 5 units. main.scm's
own bugs are out of scope here (#5055, written up there with offsets); no game-side change fixes the lag without
bending other scripts.

**The game's part.** Two script commands scale a one-off speed by the frame's time step, as if it were an
acceleration: `SET_OBJECT_ROTATION_VELOCITY` (POOL2's cue ball spin from the cue tip; DRUGS4) and
`ADD_VELOCITY_RELATIVE_TO_OBJECT_VELOCITY` (only POOL2: the cue ball's english, added once when it first touches a
ball). With the shot's lag held at 0.15 by the hook (so every rate gets a 25 fps shot), the english added, logged in
the handler, against what POOL2 asked:

| rate | PC | fix |
| --- | --- | --- |
| 25 fps | 2.0 x | 2.0 x |
| 140 fps | 0.37-0.39 x | 2.0 x |
| 300 fps | 0.18-0.19 x | 2.0 x |

(the time step; the set rotation speed goes the same way: 2.0 x at 25 fps, the time step at any rate).

**The change.** Under `#if defined(GTA_FIXES)`, in script8.cpp: both handlers scale by `SCRIPT_ONE_OFF_TIME_STEP`,
2.0, PC's 25 fps frame, in place of `CTimer::GetTimeStep()`; at 25 fps nothing changes. `SET_CAR_ROTATION_VELOCITY`
(script11.cpp; DRUGS1, DRUGS4, CAT2, DESERT9, FINALEC) has the same scaling and is left for its own check. This
doesn't make the balls move at high rates: that's POOL2's, #5055.

SilentPatch was checked (its source and changelogs): nothing on pool.
