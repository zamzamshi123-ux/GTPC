# 2026-11-09: Game/Audio/AECutsceneTrackManager.cpp copies other files emit (#116)

**Done:** 1 functions of #116 (Game/Audio/AECutsceneTrackManager.cpp) are inline or template copies that other compiled files already emit, and each matches its file's own copy byte for byte, so they're recorded there with no new source: `CAEStreamTransformer::CAEStreamTransformer` (4dc190, from AEDataStream.cpp).

**Learned:** pairing the unrecorded functions whose Android name demangles (c++filt) to the same qualified name as an unrecorded symbol a compiled file emits (llvm-undname) finds these copies.

**Left:** the rest of #116, as before.
