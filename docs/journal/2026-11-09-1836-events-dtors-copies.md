# 2026-11-09: Game/Event/Events.cpp copies other files emit (#36)

**Done:** 2 functions of #36 (Game/Event/Events.cpp) are inline or template copies that other compiled files already emit, and each matches its file's own copy byte for byte, so they're recorded there with no new source: `??_GCEventSoundQuiet@@UAEPAXI@Z` (5deab0, from Ped.cpp), `??_GCEventEscalator@@UAEPAXI@Z` (602be0, from PedIntelligence.cpp).

**Learned:** pairing the unrecorded functions whose Android name demangles (c++filt) to the same qualified name as an unrecorded symbol a compiled file emits (llvm-undname) finds these copies.

**Left:** the rest of #36, as before.
