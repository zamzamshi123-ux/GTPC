# 2026-11-07: CAEStaticChannel

**Done.** 10 of the 13 match (#132), `SetAudioData` (`sub_4f0c40`) among them. `Play` is a draft. `dummy_4F11D0` and `dummy_4F11E0` stay
in asm, as they come right before `CAEStreamThread` and show nothing of this class.

**Learned.** The members are Android's, from 0x60, with `m_bHardwareMixing` from an extra argument of the constructor. Android's
OpenAL calls become DirectSound's: the buffer's filled through `Lock` and `Unlock`, and `Service` fills the pre-loop slots once
`m_dwPreLoopTime` has gone by, which Android has none of. `CAEAudioChannel::IsBufferPlaying` is out of line at `4d7990`
and inlined in its own file, but it can't be inlined here, so this file reads `m_dwBufferStatus` itself: an inline in the
header would leave `4d7990` without a copy to match.

**Next.** `Play`: the original holds a 1 in `bl` for three byte stores, and nothing tried here gets that.
