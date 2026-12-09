# 2026-11-09: Game/Audio/AEScriptAudioEntity.cpp copies other files emit (#129)

**Done:** 1 functions of #129 (Game/Audio/AEScriptAudioEntity.cpp) are inline or template copies that other compiled files already emit, and each matches its file's own copy byte for byte, so they're recorded there with no new source: `CAEScriptAudioEntity::~CAEScriptAudioEntity` (506ba0, from AudioEngine.cpp).

**Learned:** pairing the unrecorded functions whose Android name demangles (c++filt) to the same qualified name as an unrecorded symbol a compiled file emits (llvm-undname) finds these copies.

**Left:** the rest of #129, as before.
