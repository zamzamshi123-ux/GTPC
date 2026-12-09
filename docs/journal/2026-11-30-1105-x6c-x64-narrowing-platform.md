# 2026-11-30: x64 class C, the platform layer's 64-bit values (#4471)

**Done:** the 64-to-32 bit narrowings of `modern.py --x64` in osw.cpp, the audio streams, the timer, the network
socket and the post effects' random seeds (27 places -> 0):

- **osw.cpp:** `SendMessageA`'s `LRESULT` (combo box indices and item data the game put there), `WPARAM` (a virtual
  key, WinMain's exit code), `strlen` of the registry value and command line: explicit casts. The four
  `GlobalMemoryStatus` globals are `SIZE_T` under `GTA_PORT`, as MEMORYSTATUS has them: a 64-bit machine's memory
  doesn't fit a DWORD.
- **Audio:** `GetCurrentTimeInMilliseconds`'s `uint64` kept in the threads' `UInt32` times (they only take
  differences, which wrap as before), the WMA duration, the data stream's `size_t` reads: explicit casts.
- **CTimer::GetCurrentTimeInCycles** and the grain effect's `srand(time(NULL) + ...)`: explicit casts (the PC exe's
  `time_t` is 32 bits too).
- **CNetworkPC::Connect** returns its `SOCKET` as the interface's `unsigned int`: an explicit cast with a comment
  (Windows' handles use only the low 32 bits).

**Learned:** none of the casts changes cl 13's output; both exes are byte-identical.
