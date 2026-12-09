# 2026-12-04: CdStreamSync and the stream thread under one lock, so a finished read can't be missed (GTA_FIXES, from SilentPatch, sp1, #5007)

**Done.** SilentPatch's "fixed a streaming-related deadlock, which could occasionally result in the game being stuck on
a black screen when entering or exiting interiors (this is the issue people used to fix by setting CPU affinity to one
core)" (SilentPatch for GTA SA, MIT, by Silent, used with his permission), rewritten as plain source under `GTA_FIXES`
in eecdstream_osw.cpp. The Windows builds only: the Linux and macOS ports have their own cdstream
(port/linux/platform/cdstream_linux.cpp), which waits on a condition under a mutex for this same reason.

**Cause, in our source.** `CdStreamSync(cid)`, with the stream thread running: `if (size) { sync = true;
WaitForSingleObject(semaphore); }`. The thread, after a read: `size = 0; if (sync) ReleaseSemaphore(semaphore);`. If
the thread clears the size and tests `sync` after `CdStreamSync`'s test but before its set, nothing posts the
semaphore, and the main thread waits for good. The project's notes on the wine playtests already had it as the
loading-screen stall that any build, the original included, hits at random (main thread in `CdStreamSync`, return
406494, the thread in its own semaphore wait).

**The change.** Under `#if defined(GTA_FIXES)`: a `CRITICAL_SECTION`, made in `CdStreamInitThread` and deleted in
`CdStreamShutdown`. `CdStreamSync` holds it for the size's test and the set, and drops it only for the wait; the thread
holds it for the size's clear, the test and the post, and `loading`'s clear. So the test-and-set and the clear-and-test
can't interleave. This is SilentPatch's semaphore variant, without its other choice (condition variables on Vista and
later).

**Checked** under wine with `tools/playtest.py` (the new-game script, about 3 minutes each, three runs at a time): the
original exe stalled on the loading screen in one run of six (orig3: main thread at 406494 in `CdStreamSync`, the
stream thread waiting at 40657e); `build.py --nonmatching --fixes`'s exe with the fix reached play in nine runs of nine,
with no thread in `CdStreamSync` at the end. The race is rare, so this is weak evidence that it's gone: the change is
mostly checked by reading.

**Next.** #5007's list.
