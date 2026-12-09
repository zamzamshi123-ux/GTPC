# 2026-11-07: CAEPedWeaponAudioEntity

**Done:** 4 of the 9 functions of `Game/Audio/AEPedWeaponAudioEntity.cpp` (#126): `AddAudioEvent`, `Initialise`, `Terminate`
and `sub_4e6ae0`, which is `Service`. Android's source was used, with `PC/GameAudioEvents.h`, a partial `AEWeaponAudioEntity.h`
and `CPedIntelligence::GetTaskSwim`. No FAKEMATCHes.

**Learned:**

- The PC code tests `GetWeapon()`'s pointer for null in `AddAudioEvent` and `Service`, which Android's doesn't (in `symptoms/`).
- The placeholders it calls are `CAEWeaponAudioEntity`'s: `sub_503b20` is `ReportStealthKill` (it tests for the knife,
  weapon type 4), `sub_503910` is `ReportChainsawEvent` (the chainsaw's bank), `sub_503870` is `PlayFlameThrowerIdleGasLoop`
  (event `0x9e`, `AUDIO_EVENT_FLAMETHROWER_IDLE`, while `m_pFlameThrowerIdleGasLoopSound` is null) and `sub_5034e0` is
  `StopFlameThrowerIdleGasLoop`. Their labels were left alone, as they're `AEWeaponAudioEntity.cpp`'s.

**Decided:** five functions were left in asm. `sub_4E6B40` and `sub_4E6B50` (`mov ax, [ecx]` and `mov ax, [ecx + 70h]`) have no
references and nothing to name them by. The constructor at `5de990`, `sub_5de9e0` (a `CAEAudioEntity` destructor body) and
`sub_5DE9F0` (a ped state test against 50) are inline copies that sit with `CAEPedAudioEntity`'s destructor at `5de920`, far
from this file, so they come out of whichever file uses them, likely `Ped.cpp`'s constructor.

**Next:** those three with the file that uses them.
