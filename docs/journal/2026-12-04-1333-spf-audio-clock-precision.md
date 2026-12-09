# 2026-12-04: the audio clock keeps its precision with uptime (GTA_FIXES, from SilentPatch, spF, #5007)

**Done.** SilentPatch's "dancing minigame timings have been improved, now they do not lose accuracy over time depending
on the PC's uptime" (SilentPatch for GTA SA, MIT, by Silent, used with his permission; its code note: "not typecasting
to float so we're not losing precision after X days of PC uptime; also fixed integer division by zero"), rewritten as
plain source under `GTA_FIXES` in `CAEAudioUtility::GetCurrentTimeInMilliseconds` (AEAudioUtility.cpp).

**Cause, in our source.** `GetCurrentTimeInMilliseconds` returns
`(float)Counter.QuadPart / (float)Frequency.QuadPart * 1000.0f - StartTimeInMilliseconds`: the performance counter,
which counts from boot, turned into milliseconds in floats. A float holds 24 bits, so the milliseconds since boot come
in steps of 8 ms after a day of uptime, 64 ms after a week, and so on, and the difference from the start time keeps
that coarseness. `CAEStreamingChannel::GetPlayTime` reckons the music's play time between the stream's updates from
this clock (it adds the milliseconds since the last update), which is what the dance minigame's beats are timed by
(`GetBeatInfo`). SilentPatch replaces the function (`4D9E80`, the 1.0 US exe's) with whole-number arithmetic on the
counter, and keeps its own copy of the frequency from its start, so that no division by a zero frequency happens.

**The change.** Under `#if defined(GTA_FIXES)` the milliseconds are worked out in whole numbers: the counter's whole
seconds times 1000, plus the remainder's milliseconds (so the product can't overflow), minus the start time, which
`CAEAudioUtility::StaticInitialise` takes from the same function. With a frequency of 0 (asked before
`StaticInitialise`, or the counter has none) it returns 0 rather than divide by zero. The original is in the `#else`.

**Next.** #5007's list.
