# 2026-11-06: AEAudioEntity

**Done:** `CAEAudioEntity::UpdateParameters` and `CAEAudioEnvironment::GetDopplerRelativeFrequency` match, which is all of #111.

**Learned:** `sub_4d7e40` isn't `CAEAudioEntity`'s: `CAESound::GetRelativePlaybackFrequencyWithDoppler` calls it with the
arguments Android gives the Doppler function, so it went in `src/Game/Audio/AEAudioEnvironment.cpp`. The clamps have the
constant on the left, `MIN(35.0f, v)` against Android's `MIN(v, 35.0f)`, as a float comparison loads its left operand first.

**Decided:** `Get_Just_Switched_Status` stays an out-of-line call, as the original calls `dummy_50AE10` here.

**Next:** the rest of `AEAudioEnvironment.cpp` (#112).
