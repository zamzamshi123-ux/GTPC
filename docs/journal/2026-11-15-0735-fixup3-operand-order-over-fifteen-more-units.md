# 2026-11-15: fixup3, libGTASA's operand order over fifteen more units

**Done**
- Ran `tools/line-diff-fixup.py` and helpers/fixup2's opord.py/opord2.py (copies in helpers/fixup3/, with `varl.py`, a
  line-addressed variant runner, and `showall.sh`) over every `matching` function of 40 bytes or more in Explosion,
  Fire, WeaponEffects, darkel, Building, AudioEngine, AERadioTrackManager, AEStreamingChannel, AECollisionAudioEntity,
  AEWeaponAudioEntity, AEScriptAudioEntity, AEAudioHardwarePC, AETwinLoopSoundManager, AEGlobalWeaponAudioEntity and
  AEVehicleAudioEntity (no commits in the six hours before). Each swap was checked against the columns, then by
  try-func over the whole file; the full build matches with all of them.
  - AEVehicleAudioEntity (22 functions): `20.0f * CAEAudioUtility::AudioLog10(...)` where libGTASA's `*` comes before
    the call (14 statements, and `X + 20.0f * ...` where its `+` comes first), `MIN + fRatio * RANGE` (steam, damage),
    `MIN + RANGE * fRatio` (nitro: the gap is exactly the range name's length), `AE_PLAYER_AC_GEAR_VOL_OFFSET *
    m_AudioGear`, `AE_Z_OVER_SPEED_FREQ_RANGE * (MIN(...) / ...)` as Android has it, `AE_COMBINE_LOOP_VOL + 20 * ...`
    (a 5-column gap), and the bracketed sums of the new symptom.
  - AEWeaponAudioEntity::PlayGunSounds: `*=` for the plane frequency, the near and mono volumes and the shot frequency
    with the call last. AECollisionAudioEntity: `20.0f * CMaths::Log10(...)` (three), `fImpulseMagnitude * gCollisionLookup`.
  - Fire::ProcessFire's fire level and darkel's StartFrenzy clip ammo as `MIN(...)`: every operation of the line sits at
    one column in libGTASA (Z5). WeaponEffects::Render's six triangle shrinks as `(p - centre) * 0.75f + centre`.
  - line-diff: 22 of the changed lines went from `col` (other shape) to `shift` (same shape) or Android-equal; WeaponEffects
    -6 hunks, Fire -1, darkel -1. Hunk counts that went up are `=` hunks becoming our own `shift`s, not new shapes.

**Not changed**
- `CAECollisionAudioEntity::PlayLoopingCollisionSound`'s volume sum: the original's order is 241 bytes off.
- AEVehicleAudioEntity's bicycle tyre frequency (Android's order is 202/213 bytes off), the heli frequencies
  (libGTASA's `*` 4 columns before the `+`: no spelling found), ProcessDummyRCHeli's and ProcessDummyRCPlane's
  frequency chains, GetFreqForPlayerEngineSound's wheelspin (PC multiplies where libGTASA divides), AddAudioEvent's
  volume (an add at column 28, inside the literal).
- PC-only or restructured statements (AERadioTrackManager's font scale, CWeaponEffects' PC triangle code, the
  UpdateParameters MIN/MAX-as-temps, Fire's water extinguish, Explosion's fRad split) and PlayGunSounds' rolloff
  quotients (a 26-column gap no text of ours fits).
