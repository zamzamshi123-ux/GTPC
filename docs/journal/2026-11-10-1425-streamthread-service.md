# CAEStreamThread::Service matches

The last named function of AEStreamThread.cpp (#133), from Android's `Service` with PC's changes, which the asm shows:
the mutex is only taken once there's something to service, each decoder is either the user track player's
(`userTracksStuff`'s 4f35f0, a placeholder) or a `new CAEVorbisDecoder(stream, false)` where Android has `CAEMP3Decoder`,
the user track can be null so `Initialise` is tested behind a null check, and there's no `IsSmallStream` stop.

Two things moved it: the original zeroes ebp before the first call, so `nextTrack` is initialised where it's declared
rather than in the `NextTrackID != -1` branch, and the decoder's `new` is 0x28 bytes. `CAEVorbisDecoder` is declared in
AEStreamThread.cpp, as nothing else compiled uses it yet, and `CAETrackLoader` gained `GetDataStream`.
