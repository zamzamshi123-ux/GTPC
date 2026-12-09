# 2026-11-09: Game/Audio/AEExplosionAudioEntity.cpp copies other files emit (#119)

**Done:** 2 functions of #119 (Game/Audio/AEExplosionAudioEntity.cpp) are inline or template copies that other compiled files already emit, and each matches its file's own copy byte for byte, so they're recorded there with no new source: `CAEExplosionAudioEntity::CAEExplosionAudioEntity` (5074b0, from AudioEngine.cpp), `CAEExplosionAudioEntity::~CAEExplosionAudioEntity` (506b90, from AudioEngine.cpp).

**Learned:** pairing the unrecorded functions whose Android name demangles (c++filt) to the same qualified name as an unrecorded symbol a compiled file emits (llvm-undname) finds these copies.

**Left:** the rest of #119, as before.
