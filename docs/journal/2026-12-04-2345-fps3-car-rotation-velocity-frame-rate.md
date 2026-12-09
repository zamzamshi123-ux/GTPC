# 2026-12-04: SET_CAR_ROTATION_VELOCITY spins a car as fast at every frame rate (GTA_FIXES, fps3, #4956)

Part of #4427 and #4956. pool1 (#5138) found that `SET_CAR_ROTATION_VELOCITY` (script11.cpp) scales a one-off speed by
the frame's time step, like the two object commands fixed there. The reference for these fixes is 25 fps.

**Measured.** A scratch hook (fps2's scene hook, not committed) makes an Infernus at Grove Street, lifts it 30 m with
no speed 1 s into the run and runs the real handler on it (a `CRunningScript` whose PC points at the command's
parameters: the car's handle, then 0, 0, 3 rad/s), logging the turn speed it set and the heading 250 ms later:

| rate | PC: set (x asked) | PC: turned | fix: set (x asked) | fix: turned |
| --- | --- | --- | --- | --- |
| 25 fps | 2.0 | 6.5 rad/s | 2.0 | 6.5 rad/s |
| 30 fps | 1.70 | 5.5 rad/s | 2.0 | 6.4 rad/s |
| 140 fps | 0.35 | 1.04 rad/s | 2.0 | 6.0 rad/s |
| 300 fps | 0.15 | 0.43 rad/s | 2.0 | 5.9 rad/s |
| uncapped (~1,500 fps) | 0.03 | 0.08 rad/s | 2.0 | 5.8 rad/s |

(the set speed is the time step times the asked one; the turn over 250 ms differs a little by the first frame's
length.)

**Who uses it.** Disassembled from main.scm (script.img's streamed scripts have none): 45 calls, each in a mission
state's block that moves the state on, so each runs once, as the car is let go of its recorded path:

| mission | calls | asked (rad/s) | runs |
| --- | --- | --- | --- |
| DRUGS1 | 31 | (3.5, 7.4, 8.1) and others like it | once each (state 2 then 3) |
| DRUGS4 | 2 | (-3, -2, 0.2), (-2, 3, 0.2) | once each (states 308@ / 307@ 4 to 5) |
| CAT2 | 1 | (0, 0, 0) | once; 0 either way |
| DESERT9 | 1 | (0, 23, 0) | once per car made |
| FINALEC | 10 | (3.5, 7.4, 8.1) | once each |

So a fixed 2.0 gives every one 25 fps's spin. `ADD_TO_CAR_ROTATION_VELOCITY` isn't scaled by the time step; its one
user (LA1FIN2) calls it every frame for 800 ms, so its turn grows with the frame rate: main.scm's own (#5055).

**The change.** Under `#if defined(GTA_FIXES)`: the asked speed is scaled by `SCRIPT_ONE_OFF_TIME_STEP` (2.0, PC's
25 fps frame in time steps, the name #5138 uses in script8.cpp) in place of `CTimer::GetTimeStep()`; at 25 fps
nothing changes.
