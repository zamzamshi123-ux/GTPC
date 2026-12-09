# 2026-12-04: The game clock keeps its millisecond fractions at high frame rates (#4937, clk1)

**Done.** Under `GTA_FIXES` (PC's code in the `#else`), `CTimer::UpdateVariables` and `CTimer::Update` carry each
frame's fraction of a millisecond to the next frame for `m_snTimeInMilliseconds`, `m_snTimeInMillisecondsNonClipped`
and `m_snTimeInMillisecondsPauseMode`, and add the whole milliseconds as integers. `CTheScripts::Process` does the same
for the scripts' `TIMERA`/`TIMERB` step. The time step, the 300 ms clamp (a clamped frame drops its fraction with the
rest of it) and the pauses (no time added, the fraction kept) are PC's. Found by cam1 in #4933; the user asked for the
fix on 2026-12-03.

**Learned.** PC loses each frame's fraction in four places, not one:

- `m_snTimeInMilliseconds += MIN(300, (uint32)millisecondsElapsed)`: the conversion truncates.
- `m_snTimeInMillisecondsNonClipped += millisecondsElapsed` and the pause-mode clock's `+=` in `Update` are float sums
  converted back to `uint32`. That truncates too, and past 2^24 ms (4.7 hours of play) the float's step is 2 ms or more,
  so the sum also rounds to it (D3D9 also leaves the FPU at single precision). The fix's integer adds don't have this.
- The scripts' `TIMERA`/`TIMERB` don't use the clocks. They add `GetTimeElapsedInMillisecondsNonClipped()`, the time
  step's whole milliseconds, so they drifted the same way on their own. Script `WAIT`s go by `m_snTimeInMilliseconds`.

The Doppler fix (#4923, `CAESound::SetPosition`) has its own clock built from the time steps, and the rain and door
fixes go by the time step, so this change doesn't touch them. No other `GTA_FIXES` code reads the millisecond clocks.
The clocks' other users compare an interval's crossing (`now / N != previous / N`, `now - last > T`) or take
differences over frames (record.cpp's playback speed). None of them depends on the drift. The drift was never a fixed
amount anyway: about 1% at PC's own 25-30 fps, more at higher rates. PC's other per-frame `GetTimeElapsedInMilliseconds`
countdowns (139 uses) still truncate the time step. They are not part of this change.

Measured headless with a scratch hook (never committed). The hook logs the three clocks, the scripts' summed step, the
time of day and the real time (QueryPerformanceCounter) every frame. Slot 0 of a copy of the user's save, CJ standing,
about 40 s a run. The port: bwrap, Xvfb :200+, null audio, Vulkan on lavapipe. The PC exe: `build.py --nonmatching
--fixes` under wine, on llvmpipe. #4933's limiter set each rate. Game clock milliseconds per real second (all four
clocks agree within 1 ms), and a game minute's real length:

| run | fps | before: ms / real s | before: game minute | after: ms / real s | after: game minute |
| --- | --- | --- | --- | --- | --- |
| port, 30 | 30.0 | 990 | 1.011 s | 1000 | 1.000 s |
| port, 60 | 60.0 | 960 | 1.042 s | 1000 | 1.000 s |
| port, 140 | 140.0 | 979 | 1.022 s | 1000 | 1.000 s |
| port, 300 | 300 | 895 | 1.117 s | 1000 | 1.000 s |
| port, uncapped | 632 / 963 | 697 | 1.434 s | 1000 | 1.000 s |
| PC `--fixes` (wine), 30 | 30.0 | 989 | 1.010 s | 1001 | 1.001 s |
| PC `--fixes` (wine), 60 | 60.0 | 961 | 1.042 s | 1000 | 1.001 s |
| PC `--fixes` (wine), 140 | 140 | 982 | 1.021 s | 999 | 1.001 s |
| PC `--fixes` (wine), 300 | 299 | 885 | 1.129 s | 999 | 1.000 s |
| PC `--fixes` (wine), uncapped | 699 / 501 | 722 | 1.384 s | 1000 | 1.002 s |

(±1 ms is the endpoints' frame. Uncapped rates are before / after; they vary with the host's load.) 60 fps loses more
than 140 because a 16.67 ms frame drops 0.67 ms and a 7.14 ms frame drops 0.14 ms.

Gates (after #4914) on the final tree: listed in the PR.
