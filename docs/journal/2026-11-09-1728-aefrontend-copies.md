# 2026-11-09: Game/Audio/AEFrontendAudioEntity.cpp copies other files emit (#120)

**Done:** 2 functions of #120 (Game/Audio/AEFrontendAudioEntity.cpp) are inline or template copies that other compiled files already emit, and each matches its file's own copy byte for byte, so they're recorded there with no new source: `CAEFrontendAudioEntity::CAEFrontendAudioEntity` (507450, from AudioEngine.cpp), `CAEFrontendAudioEntity::~CAEFrontendAudioEntity` (506b20, from AudioEngine.cpp).

**Learned:** pairing the unrecorded functions whose Android name demangles (c++filt) to the same qualified name as an unrecorded symbol a compiled file emits (llvm-undname) finds these copies.

**Left:** the rest of #120, as before.
