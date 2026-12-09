# 2026-12-03: The camera's flicker and the frame limiter's uneven frames are PC's pacing; a frame limit to pick (#4932, cam1)

**Done.** The user saw the Linux port's camera flicker and lag behind CJ while walking (frame limiter off, Vulkan,
RX 5700 XT), and uneven frame times with the limiter on. Measured headless (Xvfb :200+, bwrap, null audio) with a
scratch hook (never committed): slot 0 a copy of the user's save, CJ moved to Grove Street, a scripted walk and run
through the pad's state, and per frame CJ's position, `TheCamera`'s, the active `CCam`'s source and front, the RW
camera's matrix, `CTimer`'s time step and the real time. The same hook in the cl 13 non-matching exe under wine gave
PC's. The first fix (every frame at least `MIN_FRAME_TIME`) became, at the user's choice, a frame limit to pick under
`GTA_FIXES`: Display Setup's "Frame Limiter" cycles through 25, 30, 60, 90, 120, 140, 300 fps and uncapped, and the
main loop (osw.cpp's and osw_linux.cpp's `WaitForFrameLimit`) starts each frame 1000 / limit ms after the one before
on QueryPerformanceCounter / `CLOCK_MONOTONIC`, sleeping and then spinning through the last millisecond or two;
uncapped doesn't wait, and `Idle` no longer does. gta_sa.set keeps PC's on/off byte (on is 30, off any other limit);
the limit is `FrameLimit` beside the registry values (the ports' settings.ini). A headless pass through the menu
(Options, Display Setup, Advanced, right arrow eight times, left once) cycled 25 ... 300, Uncapped, back to 300, with
settings.ini and the .set byte following.

**Learned.** PC's limiter waits until CTimer's time since its last update (`GetCurrentTimeInCycles`) passes 33 ms, and
`Idle` then compares the same time with the previous frame's value of it, unsigned: after a long frame the difference
wraps and nothing waits, after a short one it waits that frame's length plus 14 ms. Frames alternate, 1 and 15 ms with
the limiter off, 33 and 47 ms with it on (25 fps, not 30). The follow camera (mode 4, `Process_FollowPed_SA`) trails CJ
by an amount that depends on the time step, so it jumped back and forth every frame. "zigzag" below is the CJ-camera
distance's second difference per frame while running (0 for a steady or steadily changing distance):

| run (walk + run, ~35 s) | frame times | fps | zigzag median / p90 | game clock per real s |
| --- | --- | --- | --- | --- |
| port, limiter off, before | 0-2 ms: 2922, 12-16 ms: 2921 | 130 | 114 / 147 mm | 966 ms |
| PC exe (wine), limiter off, before | 0-8 ms: 4169, 14-16 ms: 2072 | 145 | 79 / 134 mm | |
| port, limiter on, before | 33 ms: 353, 47 ms: 363 | 25.0 | | |
| PC exe (wine), limiter on, before | 33 ms: 506, 47 ms: 515 | 24.9 | | |
| port, 30 | 20-34 ms: 1257 of 1257 (mean 33.33) | 30.0 | 2 / 17 mm | 990 ms |
| PC exe `--fixes`, 30 | 20-34 ms: 1273 of 1294 (mean 33.33) | 30.0 | 2 / 17 mm | 990 ms |
| port, 60 | 16-20 ms: 2634 of 2638 (mean 16.67) | 60.0 | 1 / 4 mm | 960 ms |
| PC exe `--fixes`, 60 | 16-20 ms: 2613 of 2661 (mean 16.66) | 60.0 | 1.4 / 10 mm | 960 ms |
| port, 140 | 4-8 ms: 6283 of 6286 (mean 7.14) | 140.0 | 1 / 2 mm | 980 ms |
| PC exe `--fixes`, 140 | 4-8 ms: 6058 of 6185 (mean 7.15) | 139.9 | 1.0 / 2.9 mm | 977 ms |
| port, 300 | 2-4 ms: 13407 of 13427 (mean 3.33) | 300.0 | 0 / 2 mm | 900 ms |
| port, uncapped | 0-2 ms: 34503 of 36455 (mean 1.24) | 809 | 1 / 2 mm | 643 ms |
| PC exe `--fixes`, uncapped | 0-12 ms, spread (mean 2.67) | 375 | 29.5 / 65 mm | 834 ms |

PC's own high-frame-rate behaviour seen (not fixed here):
- `CTimer::UpdateVariables` adds whole milliseconds to the game clock, so it runs slow by each frame's fraction: 1% at
  30 fps, 4% at 60, 2% at 140, 10% at 300, 36% at ~800 fps uncapped (17% on wine's ~375). Movement uses the float time step and
  is right at every rate (CJ runs 5.6-5.75 m/s in all runs); what the game clock drives (the day's clock, script
  waits, timers) runs slow.
- The follow camera's trail depends on the time step, so uneven frames bring the zigzag back: uncapped on wine, where
  frames vary 1-12 ms with the work, it is 29.5 mm (median). An evenly paced limit avoids it.
- The time step's floor (0.01, a 0.2 ms frame) wasn't reached: the shortest frame was 0.43 ms (0.021).

**Decided.** `GTA_FIXES`, not `GTA_PORT`: the bug is PC's own (the 2026-11-30 ruling kept PC's pacing in the ports;
the user asked for this on 2026-12-03, and `-DGTASA_FIXES=OFF` gives PC's pacing back). The limiter no longer turns
vsync on (a 30 fps limit under vsync on a 144 Hz display would step between 4 and 5 refreshes); the loading screens
keep it. A replay's playback and a beat (dances, lowriders) keep PC's 30 at most. The values' text is ASCII ("60 FPS",
"Uncapped"; the menu font shows it in capitals): in Spanish the entry's long label runs into it.

**Next.** The user's check in play at 2560x1440; the game clock's whole milliseconds, if wanted, as another fix.
