# 2026-11-07: CAEAudioChannel

**Done.** All 17 functions match (#110). Android's is written for OpenAL, so all of it comes from the asm, with Android's for
the shape: this one is DirectSound.

**Learned.** The members are Android's, in order, with `m_pDirectSound`, the two buffers and 0x14 bytes not worked out yet ahead
of them, and a `WAVEFORMATEX` at 0x47, which is packed so that it isn't aligned, and `m_dwBufferStatus` at 0x5c. The table of
virtuals is Android's too. `<prerelease/dsound.h>` in the Platform SDK of `deps/vc7` has what's needed, and needs `<mmsystem.h>`
before it. `b60660` is 0xda8 into `AEAudioHardware`, so `sub_4D7880`, left in #109 for having no class, is `CAEAudioHardware`'s.

**Decided.** `Lost` for Android's `RestoreBuffer`, as a label with that name is there and the tool checks names against labels.
