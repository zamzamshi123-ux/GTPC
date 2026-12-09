# The rest of AEStreamingChannel.cpp (#134)

**Done:** the chunk's other 15 functions, reversed from this binary with Android's names where it has them (Android's
channel is OpenAL's, PC's DirectSound's). 14 match: `UpdatePlayTime` (4f18a0), `InitialiseEQ` (4f1ae0), `RemoveEQ`
(4f1c20), `InitialiseSilence` (4f1c70), `Play` (4f1d40), `SetNextStream` (4f1de0), `FillBuffer` (4f1e20), `SetBassEQ`
(4f1f30), `SetReady` (4f1ff0), `SetFrequencyScalingFactor` (4f2060), `Pause` (4f2170), the destructor (4f2200),
`Initialise` (4f22f0) and `PrepareStream` (4f23d0). `Service` (4f2550) is a draft.

The asm labelled 4f1ae0 and 4f1c20 `CAEStreamingChannel__AddFX` and `__RemoveFX`, which failed the name check against
Android's `InitialiseEQ` and `RemoveEQ`: they're renamed across asm/ to Android's mangled names, as docs/decompiling.md
says for a label that isn't Android's.

**Learned:** PC's channel keeps a second DirectSound buffer at 0x60090, a 0x8000-byte looping silent one that
`InitialiseSilence` makes and the destructor releases, where AEStreamingChannel.h had Android's `m_isSmallStream`; it's
`unk_60090` now. The streaming buffer is two 0x60000-byte slots (0xc0000 bytes, 48 kHz 16-bit stereo), refilled one slot
at a time, and every sample written is OR'd with 0x10001. The EQ is DirectSound's parametric EQ, two bands from a
3 x 2 table at 8cba70 (`unk_8cba70`, Android has nothing like it). `SetReady` tests the status twice rather than falling
through a switch as Android's does. Struct fields filled one by one (`DSBUFFERDESC`, `DSEFFECTDESC`, `WAVEFORMATEX`) match
only in one store order each, which the source now has. A divisor kept in a local made cl multiply by its reciprocal
(docs/symptoms/2026-11-10-0052-a-divisor-named-once-becomes-a-reciprocal.md).

**Left:** `Service`'s layout. The original puts the starved arm before the slot's refill and the other arms after the
function's epilogue, each jumping back; five ways of writing it (in the draft's comment) all kept the arms in order.
