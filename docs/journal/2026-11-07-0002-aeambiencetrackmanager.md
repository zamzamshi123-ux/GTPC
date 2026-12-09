# 2026-11-07: CAEAmbienceTrackManager

**Done.** All of the class matches (#109). `sub_4D7880` stays in asm: it reads a byte at +0xda8, which is outside this class, and
nothing says which class it belongs to.

**Learned.** The audio zone case numbers, `AudioTracks` and the radio stations are the same as Android's. PC's differences:
`m_nHardwareClientHandle` is 16 bits, there's no `IsPostLoading` or `CLoadingScreen::IsActive`, the radio comes back if
`m_bLastAmbienceOverrodeRadio` is set, and the cases are in another order, which came from the order of their blocks.
`Min` and `Max` are macros here ([symptom](../decompiling.md#calls-and-inlining-calls)).
`m_MainMenu` is at 0xe9 of `CMenuManager`, from `unk_ba6831`, and `DistanceToWater` at 0xe4 of `CCamera`.
