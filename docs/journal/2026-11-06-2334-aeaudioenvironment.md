# 2026-11-06: AEAudioEnvironment

**Done:** `GetDistanceAttenuation`, `GetDirectionalMikeAttenuation`, `GetReverbEnvironmentAndDepth` and the `CPlaceable` overload of
`GetPositionRelativeToCamera` match.

**Learned:** this build's `GetDirectionalMikeAttenuation` has a test Android lacks, returning 0 when the cone's cosine is -1. The
path loss table is in `.data` here, so it isn't `const`. Most of what's listed in #112 after 4d8370 looks like `CAEAudioHardware`'s, going by
the offsets and callers.

**Decided:** `GetPositionRelativeToCamera(CVector *, CVector *)` is left in asm. It needs `CMatrix` with its 0x48 bytes, constructor,
destructor and `operator=`, and `CCamera`'s layout, and changing `CMatrix` touches every unit using it.

**Next:** that function, after which #557 can close.
