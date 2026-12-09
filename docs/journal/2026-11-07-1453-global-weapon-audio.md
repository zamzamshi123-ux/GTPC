# 2026-11-07: AEGlobalWeaponAudioEntity.cpp

**Done:** four functions of `Game/Audio/AEGlobalWeaponAudioEntity.cpp` (#121) match, in a new
`src/Game/Audio/AEGlobalWeaponAudioEntity.cpp` from Android's: `UpdateParameters`, `PickAmbientGunFire`,
`ProjectileFire` and `AddAudioEvent`. The file defines Android's `gfRocketFrequencyVariations`, `pFogHorn` and
`pWaterfall` (the asm's `unk_` labels).

**Learned:** Android's source matched as it is. The sound bank, slot and sound IDs are numbers, as
`AEWeaponAudioEntity.cpp` writes them, with Android's names in a comment: banks 143 and 138, slots 5 and 19, sounds 68
and 26. The audio events come from `PC/GameAudioEvents.h`.

**Decided:** `ServiceAmbientGunFire` was left. Its dozen function-scope statics (positions, volumes, timings) each have
an initialiser and a data label to map. The constructor (`5075b0`) and destructor (`506c50`) sit far from this file's
code, probably emitted by whatever file holds the audio engine, and `sub_4dfb20`, `sub_4dfba0` and `dummy_4DFB10` weren't
identified.

**Next:** `ServiceAmbientGunFire`.
