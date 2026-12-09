# 2026-12-04: LA1FIN2's Ballas van tumbles the same at every frame rate (GTA_FIXES, la1, #4956)

**Done.** `ADD_TO_CAR_ROTATION_VELOCITY` (script11.cpp) adds its spin per time step under `GTA_FIXES`
(`SCRIPT_CAR_SPIN_PER_TIME_STEP` 0.5, script.h), the user's choice after la1's recordings.

**Cause.** main.scm's one use of the command is LA1FIN2 ("End of the Line"), at offset 7163: once the Ballas' backup
van (a Pony, `46@`) is damaged and has swerved past a heading, the script adds (0, -0.35, 0.2) every frame for 800 ms,
a scripted roll-over. PC adds it once a frame with no time step, so the tumble grows with the frame rate.

**Measured** (la1's stand-in: the same van at the script's speed, the real handler every frame for 800 ms, fixed frame
times): peak spin 4.9 / 14.7 / 37.8 / 78.9 rad/s at 25 / 60 / 140 / 300 fps with PC's code (14.5 turns of yaw at 300),
4.3-4.9 at every rate with the fix; the 25 fps runs are identical. The grid video is in the maintainer's cache
(la1-spin-grid.mp4), not committed.

**Note.** A mod script calling the command once would now get a frame-length-scaled amount with the fixes on.
