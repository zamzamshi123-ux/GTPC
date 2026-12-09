# 2026-11-09: Game/SaveLoad/savegame_overlay.cpp copies other files emit (#219)

**Done:** 1 functions of #219 (Game/SaveLoad/savegame_overlay.cpp) are inline or template copies that other compiled files already emit, and each matches its file's own copy byte for byte, so they're recorded there with no new source: `??_GCTaskSimpleChat@@UAEPAXI@Z` (5f7fb0, from TaskPartner.cpp).

**Learned:** pairing the unrecorded functions whose Android name demangles (c++filt) to the same qualified name as an unrecorded symbol a compiled file emits (llvm-undname) finds these copies.

**Left:** the rest of #219, as before.
