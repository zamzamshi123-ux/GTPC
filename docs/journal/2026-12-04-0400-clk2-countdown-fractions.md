# 2026-12-04: per-frame countdowns keep their millisecond fractions (#4943, clk2)

**Done.** Under `GTA_FIXES` (PC's code in the `#else`), `CTimer::UpdateVariables` works out each frame's whole
milliseconds of the time step once, after `SetTimeStep`, and carries the fraction to the next frame (the same carry
#4942 gave the clocks). `GetTimeElapsedInMilliseconds` returns that value, and `GetTimeElapsedInMillisecondsNonClipped`
returns the same thing worked out from the unclipped step. `GetTimeElapsedInSeconds` goes through the first one, so it
follows. That is one central change for the 108 call sites in 24 files: 104 clipped, 4 unclipped. clk1 counted 139,
which may include the inlined copies in the exe. `CTaskSimpleIKChain::ProcessPed` truncates the time step itself
(`(int32)(GetTimeStepInSeconds() * 1000.0f)`), so under the fix it calls the inline instead. The user asked for this
on 2026-12-04, after clk1's #4937.

**How.** The inline returns the frame's value only while `ms_fTimeStep` is still the step it was worked out for
(`ms_fTimeStepOfElapsed`). Three things set another step partway through a frame: `CPhysical`'s collision sub-steps,
which set it and put it back exactly; the replay's restore; and a loaded game's restore. While one of them has, the
inline gives PC's truncated value of that step, and the carry doesn't move. Within a frame every call returns the same
value, so `if (t > elapsed) t -= elapsed` stays consistent. A paused frame's step is `SetTimeStep`'s least, 0.00001,
which gives 0 ms and keeps the fraction. The 60 ms clamp, the 0.01 minimum and slow motion are all in the time step
already, and the countdowns have always followed it. The matching builds don't see the change: every new line is
under `#if defined(GTA_FIXES)`, and the build still matches, with the count windows intact.

**Caller audit.** I read every call site:

- **Countdowns and counters (about 90).** They add or subtract the value each frame, sometimes scaled (`* 0.3f` for
  the HUD's fades, `* rate` for CStats, `* 0.2f` for a plane's blow-up in the air, `* 0.06f` for gang wars outside LA).
  They include the HUD's message, zone and vehicle-name timers, `CPlayerInfo`'s wheelie and stoppie counters, CStats'
  counters, the task timers, vehicles' blow-up timers, the gang war timers, the stunt jump timer, the upside-down car
  check, the onscreen script clock, explosions' fuel time, the car alarm, the idle camera's ticker and the
  gun-flash blend. The central change is right for each one: their sum now follows the time step.
- **A few frames' length as a span or threshold:** `CTaskComplexFallAndGetUp`'s damage age (`now - damageTime >
  3 * elapsed`), `m_nAttackTimer = 2 * elapsed`, `SetLookTimer(5 * elapsed)`, `m_nPauseCountdown = MAX - elapsed` and
  `m_nShotWhizzingCounter = len - elapsed`. Each is a frame-sized amount, and the new value is within 1 ms of the
  exact one where PC's ran up to 1 ms short. Fine as they are.
- **A divisor:** watercannon.cpp's `k / timeSince`, the particles' time offset. A zero divides by zero (NaN or inf).
  PC's value is 0 only when the step is under 1 ms, and then it's 0 every frame. The carried value can be 0 only when
  the step is under 1 ms too (`floor(step + fraction)` is at least 1 once the step is 1 ms or more), and less often.
  No new case.
- **A scale and a random bound:** Camera.cpp's hand-held shake uses the unclipped value over 33.3 ms. It scales the
  shake's angle step and the bound of `GetRandomNumberInRange(1, scale * twitchFreq)`. The value now averages right,
  where PC's was low by the dropped fractions, and from frame to frame it moves by 1 ms. Fine.
- **Modulo, seed or a test for exactly 0:** none.
- **The scripts' `TIMERA`/`TIMERB`:** script.cpp keeps clk1's own carry from #4942. It no longer calls the unclipped
  inline under `GTA_FIXES`.

**The other frame-rate fixes.** None of them reads `GetTimeElapsed*`. Rain (#4799, weather.cpp) and doors (#4850,
door.cpp, Automobile.cpp) go by `GetTimeStep`. The Doppler fix (#4923) builds its own clock from
`GetTimeStepNonClipped`. The limiter (#4933) uses the real clock. The clocks (#4942) are untouched, and the logs
below show the game clock at 1000 ms per real second before and after.

**Measured** headless with a scratch hook (never committed): the scene hook plus a per-frame log. It loads slot 0 of a
copy of the user's save, teleports CJ out to Grove Street, and 8 s later spawns a Landstalker 25 m away with 249
health, so it burns and its blow-up timer runs from 0 to 5000 ms. CJ stands still. Logged against real time
(QueryPerformanceCounter): the sum of `GetTimeElapsedInMilliseconds()` each frame, which is what all 104 clipped sites
add (the unclipped sum was the same); the idle camera's `idleTickerFrames` (`CIdleCam::ProcessIdleCamTicker`); the
burning car's `m_BlowUpTimer` (`CAutomobile::ProcessControl`); and the game clock. The port ran under bwrap with its
own Xvfb, null audio and Vulkan on lavapipe. The PC exe was `build.py --nonmatching --fixes --link7` under wine. Each
run was about 40 s, with the frame limit set from #4933's selector. Game milliseconds per real second:

| run | fps | before: elapsed sum | before: idle ticker | before: blow-up | after: elapsed sum | after: idle ticker | after: blow-up |
| --- | --- | --- | --- | --- | --- | --- | --- |
| port, 30 | 30 | 990 | 990 | 990 (5.05 s) | 1000 | 1000 | 1000 (5.00 s) |
| port, 60 | 60 | 960 | 960 | 960 (5.21 s) | 1000 | 1000 | 1000 (5.00 s) |
| port, 140 | 140 | 980 | 980 | 980 (5.10 s) | 1000 | 1000 | 1000 (5.00 s) |
| port, 300 | 300 | 900 | 900 | 900 (5.56 s) | 1000 | 1000 | 1000 (5.00 s) |
| port, uncapped | 870 / 466 | 550 | 550 | 553 (9.0 s) | 1000 | 1000 | 1000 (5.00 s) |

The PC `--fixes` exe under wine. The idle ticker is left out: the focus helper touches the pad, so the ticker kept
restarting.

| run | fps | before: elapsed sum | before: game clock | before: blow-up | after: elapsed sum | after: game clock | after: blow-up |
| --- | --- | --- | --- | --- | --- | --- | --- |
| PC, 30 | 30 | 993 | 1003 | 1011 | 1000 | 1000 | 1015 |
| PC, 60 | 60 | 961 | 1001 | 975 | 1001 | 1001 | 1015 |
| PC, 140 | 140 | 975 | 1001 | 988 | 1001 | 1001 | 1015 |
| PC, 300 | 294 / 299 | 886 | 1001 | 898 | 1000 | 1000 | 1015 |
| PC, uncapped | 403 / 381 | 783 | 1001 | 797 | 1003 | 1003 | 1014 |

(The blow-up's real time is how long the car took to explode. The game clock was 1000 in every port run. Under wine, wine's clock and QueryPerformanceCounter differ by 0.1-0.3%, so the PC rows also give the game
clock to compare against. Under wine the blow-up reads about 1.4% high both before and after. That comes from where
its 5 s window starts and ends, and the change between before and after is the measure. Uncapped
rates are before / after and vary with the host's load.) About half the wine runs stalled at the teleport's
`LoadScene`, before and after alike. That is PC's own lost wakeup in `CdStreamSync` (docs/decompiling.md, docs/linux-port.md). Those runs were
repeated.

Gates (after #4914) on the final tree: listed in the PR.
