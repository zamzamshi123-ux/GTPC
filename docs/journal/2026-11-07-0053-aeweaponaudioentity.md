# 2026-11-07: AEWeaponAudioEntity.cpp

**Done:** 18 of the 19 functions of #140. The constructor at 0x507560 stays in asm, as nothing calls it and an inline is only
emitted in a file that uses it.

**Learned:** this build differs from Android's source in small ways: `ReportChainsawEvent` has no `GetHoldingTask` test,
`PlayMiniGunFireSounds` has an `if` chain where a `switch` makes a jump table, the two distances in `PlayGunSounds` share a
`1.0f / fRolloffFactor`, and the tail's two sounds each clamp the volume. The rolloff factor of the plane's minigun stop sound is
`1.8f * 0.66f`, where Android has 1.188f as one constant.

**Decided:** `CVehicle` now runs to its real 0x5A0 bytes, for `m_vehicleType` at 0x594, so `CAutomobile` lost the padding it had
for the rest of it. `--all` passed with the old padding left in, and only the build saw `CAutomobile`'s members move.

**Next:** the constructor, when something inline needs it.
