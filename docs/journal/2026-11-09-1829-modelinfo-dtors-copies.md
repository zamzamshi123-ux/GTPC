# 2026-11-09: Game/ModelInfo/AtomicModelInfo.cpp copies other files emit (#89)

**Done:** 3 functions of #89 (Game/ModelInfo/AtomicModelInfo.cpp) are inline or template copies that other compiled files already emit, and each matches its file's own copy byte for byte, so they're recorded there with no new source: `??_GCAtomicModelInfo@@UAEPAXI@Z` (4c6210, from ModelInfo.cpp), `??_GCDamageAtomicModelInfo@@UAEPAXI@Z` (4c6230, from ModelInfo.cpp), `??_GCLodAtomicModelInfo@@UAEPAXI@Z` (4c6250, from ModelInfo.cpp).

**Learned:** pairing the unrecorded functions whose Android name demangles (c++filt) to the same qualified name as an unrecorded symbol a compiled file emits (llvm-undname) finds these copies.

**Left:** the rest of #89, as before.
