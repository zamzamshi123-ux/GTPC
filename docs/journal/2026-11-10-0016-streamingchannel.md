# AEStreamingChannel.cpp's first ten (#134)

**Done:** a new src/Game/Audio/AEStreamingChannel.cpp, reversed from this binary with Android's names (Android's is
OpenAL, PC's DirectSound): the constructor (4f1800), `SynchPlayback` (4f1870), `GetLength` (4f1880), `GetPlayTime`
(4f19e0), `GetActiveTrackID` (4f1a40, patched by the crack but cl's bytes), `GetPlayingTrackID` (4f1a60), `Stop(bool)`
(4f1a90), `IsSoundPlaying` (4f2040), `Stop()` (4f21c0) and the deleting destructor (4f27f0). AEStreamingChannel.h gains
PC's layout: Android's eight flags at 0x60, the read buffer pointer at 0x68, a 0x60000-byte buffer (Android's is
0x24000), no `numBuffered`, the streams at 0x6006c, the status at 0x60074 and the EQ scale at 0x60094, and the class's
nine virtuals in the vtable's order.

**Learned:** PC's `GetPlayTime` doesn't call `UpdatePlayTime` within a second of the last update: it returns
`m_lPlayTime` plus the milliseconds since. `IsSoundPlaying` has no `STREAM_STATUS_PAUSED` test, and its tests (and
`GetPlayingTrackID`'s) are in the order the asm compares them. `GetLength` returns -1 in line where `GetActiveTrackID`
jumps to it, so the two are written the other way round from each other.

**Left:** the destructor, `UpdatePlayTime`, `Play`, `FillBuffer`, `InitialiseSilence`, `SetBassEQ`,
`SetFrequencyScalingFactor`, `Initialise`, `PrepareStream` and `Service`.
