# 2026-11-06: CAEWeatherAudioEntity

**Done.** `StaticReset` and `Service` match (#141), with `Service`'s funclet. `AddAudioEvent` is a draft, one schedule away:
`m_pAudioEventVolumes[141]`'s temporary is stored after the `fadd` of 0.25 here and before it in the original. `UpdateParameters`
(`sub_505a00`, 0xe00 bytes) stays in asm, not attempted: Android's has the whole of it, but it needs `CCamera`'s and
`CPhysical`'s accessors, `CWorld::ProcessLineOfSight` and CVector's arithmetic declared.

**Learned.** `CAETwinLoopSoundEntity` is 0xa8 bytes here, from `m_sRainSoundL` at `b6bb18`, `m_sRainSoundR` at `b6bbc0` and
`m_bCurrentlyInUse` at +0x88. The thunder's Log10 adds a double 0.25 and gets 0.0375f from Android's `0.75f / 20.0f`.

**Next.** `UpdateParameters`. The thunder event's `(float)` on the argument came closest, so the schedule likely hangs on
what's around that double.
