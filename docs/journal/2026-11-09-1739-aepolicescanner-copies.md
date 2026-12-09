# 2026-11-09: Game/Audio/AEPoliceScannerAudioEntity.cpp copies other files emit (#127)

**Done:** 1 functions of #127 (Game/Audio/AEPoliceScannerAudioEntity.cpp) are inline or template copies that other compiled files already emit, and each matches its file's own copy byte for byte, so they're recorded there with no new source: `CAEPoliceScannerAudioEntity::CAEPoliceScannerAudioEntity` (56da00, from player.cpp).

**Learned:** pairing the unrecorded functions whose Android name demangles (c++filt) to the same qualified name as an unrecorded symbol a compiled file emits (llvm-undname) finds these copies.

**Left:** the rest of #127, as before.
