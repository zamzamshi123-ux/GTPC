# 2026-11-09: Game/Buildings/Building.cpp copies other files emit (#3)

**Done:** 1 functions of #3 (Game/Buildings/Building.cpp) are inline or template copies that other compiled files already emit, and each matches its file's own copy byte for byte, so they're recorded there with no new source: `??_GCAnimatedBuilding@@UAEPAXI@Z` (537a50, from FileLoader.cpp).

**Learned:** pairing the unrecorded functions whose Android name demangles (c++filt) to the same qualified name as an unrecorded symbol a compiled file emits (llvm-undname) finds these copies.

**Left:** the rest of #3, as before.
