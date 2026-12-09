# 2026-11-07: CAEStreamThread

**Done:** 13 of the 14 functions of `Game/Audio/AEStreamThread.cpp` (#133), and its constructor and destructor
(`dummy_4F11D0` and `dummy_4F11E0`), which #132 had under `AEStaticChannel_PC.cpp`, and which its claim leaves out. No
FAKEMATCHes.

**Learned:**

- PC's stream thread is Android's class on Win32: `CreateThread` (suspended), `SuspendThread` and `ResumeThread` for
  `Pause` and `Resume`, and one critical section at `0x38` for the stream mutex, with a thread ID at `0x4`. The rest of
  the members are Android's, in its order. It uses a `CAETrackLoader` and `CAEVorbisDecoder` where Android has MP3 ones.
- `MainLoop` uses the foreground flags Android's declares and doesn't use: in the background it pauses a playing stream
  (`sub_4f2170`, `CAEStreamingChannel::Pause`, which sets status -7), and in the foreground again it plays it.
- `Stop` matched once `delete` did its own null test (in `symptoms/`).
- `sub_4e0940`, called before `operator delete` on the track loader, is `CAETrackLoader`'s destructor.

**Decided:** `Service` (`4f1290`) is left in asm. It plays user tracks through `userTracksStuff` (`sub_4f35f0`), a
PC-only object whose class has no name in Android's build, so it can't be declared without inventing one. The rest of it
follows Android's `Service`, with `CAEVorbisDecoder`, no small-stream test and the critical section.

**Next:** `Service` once the user tracks' class is named.
