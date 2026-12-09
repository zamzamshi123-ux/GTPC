# 2026-11-09: Game/ModelInfo/ClumpModelInfo.cpp copies other files emit (#91)

**Done:** 2 functions of #91 (Game/ModelInfo/ClumpModelInfo.cpp) are inline or template copies that other compiled files already emit, and each matches its file's own copy byte for byte, so they're recorded there with no new source: `??_GCClumpModelInfo@@UAEPAXI@Z` (4c62b0, from ModelInfo.cpp), `??_GCWeaponModelInfo@@UAEPAXI@Z` (4c62d0, from ModelInfo.cpp).

**Learned:** pairing the unrecorded functions whose Android name demangles (c++filt) to the same qualified name as an unrecorded symbol a compiled file emits (llvm-undname) finds these copies.

**Left:** the rest of #91, as before.
