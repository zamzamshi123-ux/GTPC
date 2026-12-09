# 2026-11-06: AEAudioUtility

**Done:** ten of `CAEAudioUtility`'s functions match, 4d9c10 to 4d9f40.

**Learned:** the random numbers scale by this build's `RAND_MAX`, so `CGeneral`'s inlines divide by 32767 and 32768 here, where
Android has 2147483648 and 65536. `GetCurrentTimeInMilliseconds` reads `QueryPerformanceCounter` and takes off a start time,
where Android asks its OS layer. `cl` moves the constant in `a * 0.002f * b` so that it's last, and the original has it before
`b`, so the source has `b * (a * 0.002f)`.

**Decided:** `sub_4D9FA0` to `sub_4DA020` are unreferenced functions reading `CAESound`'s offsets, so they're left.
`sub_4da030` to `sub_4da2c0` weren't looked at.

**Next:** `CAEAudioUtility::StaticInitialise` at 5b97f0 (#214), which has the log table and sets `Frequency`.
