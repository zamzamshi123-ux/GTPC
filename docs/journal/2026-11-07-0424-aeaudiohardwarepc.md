# 2026-11-07: AEAudioHardwarePC

**Done:** #113, from Android's `Code/Audio/AEAudioHardwarePC.cpp`, in `src/Game/Audio/AEAudioHardwarePC.cpp`, with
`AEAudioHardware.h` laid out as this build has it. 47 of the chunk's 49 functions match; `Initialise` and `sub_4d9640`
are left in asm.

**Learned:**

- The class is Android's with 64 channels where Android has 30 (the sound flags at 6, the allocation list at 0x90, the
  three float lists at 0x110, 0x210 and 0x310), DirectSound's device at 0xda0 and 3D listener at 0xe0c, a DSCAPS at
  0xdac (`dwSize` 0x60), the streaming channel at 0xe10, the stream thread at 0xe14, the channels at 0xe64, the beat info
  at 0xf64 and the track flags at 0x1010.
- Android's function order holds, which names the placeholders: `sub_4d88d0` is `GetSoundBankLoadingStatus`,
  `sub_4d88e0` `StopSound`, `sub_4d8920` `SetChannelPosition`, `sub_4d8da0` `UpdateReverbEnvironment` (PC's has a body:
  it gets the reverb from `CAEAudioEnvironment` and sets it on the first channel that takes it), the `dummy_`s from
  `4d8e40` to `4d95d0` are Android's one-liners in order, `sub_4d95e0` is `CheckDVD` and `sub_4d95f0` `PauseAllSounds`.
- PC differs from Android in a few places:
  - `RescaleChannelVolumes` tests `GetPlayTime() != -1` where Android calls `IsSoundPlaying()`, and `GetPlayTime() >= 0`.
  - Its compressed scaling factor is `6.4f - x * 0.8f`, where Android has 3.0f; it needs parentheses around the product
    (symptom file of the same time).
  - `GetBeatInfo` asks the track loader for the header (`CAETrackLoader::sub_4e0a70`) and deletes it at the end. It
    doesn't copy the beat info out when no track is active, clamps the rewind with integers, and tests the 1000-beat
    limit for each beat ahead instead of stopping the loop. `BeatIndex` is 0 from its declaration.
  - `IsStreamingFromDVD`, `GetDVDDriveLetter` and `CheckDVD` read the track loader's DVD fields.
  - `Service` calls `IsForeground`, commits the listener's deferred settings and updates the reverb when `m_nDA8` is set.
  - `Terminate` releases the listener and the device.
- `CAEBankLoader` has a destructor here (`sub_4dfb20`, Android's: it frees the slot and lookup data when initialised).
- `_readAudioStreams` was renamed `_ZN13CAEBankLoader16readAudioStreamsEv` so that `Service`'s call agrees with
  `CAEBankLoader::readAudioStreams`.

**Decided:** `Initialise` (EAX's DirectSound creation, the caps, the user track thread and several unnamed globals) and
`sub_4d9640` (the primary buffer's format and the 3D listener, called from `Initialise` with 2 channels, 48000 Hz and 16
bits) have no Android counterpart and are left for now, with their asm.

**Next:** those two, which need names for `unk_c17054`, `unk_ba680d`, `unk_b6b988`, `unk_b610e8` and `userTracksStuff`.
