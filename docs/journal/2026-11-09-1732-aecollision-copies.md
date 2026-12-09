# 2026-11-09: Game/Audio/AECollisionAudioEntity.cpp copies other files emit (#115)

**Done:** 2 functions of #115 (Game/Audio/AECollisionAudioEntity.cpp) are inline or template copies that other compiled files already emit, and each matches its file's own copy byte for byte, so they're recorded there with no new source: `CAEWeaponAudioEntity::CAEWeaponAudioEntity` (507560, from AEGlobalWeaponAudioEntity.cpp), `CAECollisionAudioEntity::CAECollisionAudioEntity` (507550, from AudioEngine.cpp).

**Learned:** pairing the unrecorded functions whose Android name demangles (c++filt) to the same qualified name as an unrecorded symbol a compiled file emits (llvm-undname) finds these copies.

**Left:** the rest of #115, as before.
