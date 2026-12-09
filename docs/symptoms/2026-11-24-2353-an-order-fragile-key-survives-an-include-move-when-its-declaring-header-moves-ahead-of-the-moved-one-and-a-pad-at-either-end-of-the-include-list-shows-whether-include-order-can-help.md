# An order-fragile key survives an include move when its declaring header moves ahead of the moved one, and a pad at either end of the include list shows whether include order can help

Family: tools

**Symptom:** moving one include to the top of a count-fragile unit frees some of its held functions, but a fragile
function that keeps at every count shift now differs. carctrl.cpp (ordf, #4108, #3750): TaskGoTo.h first gave 8 out
of place against 10 (FindPathDirection and FindGhostRoadHeight in place), but `CCarCtrl::GetAIHeliToAttackPlayer`
(42f3c0) then differed. 42f3c0 is order-fragile, not count-fragile: it needs FindPlayerCoors's symbol numbered ahead
of the rest, which is why player.h sat right after carctrl.h
([11-21-0831](2026-11-21-0831-pedintelligence-h-and-player-h-in-the-precompiled-header-place-pedintelligence-bss-and-the-build-still-matches-protchecks-constants-follow-no-header-list.md)
has the same key in the precompiled header).

**Try:** move the header that declares the key ahead of the moved one too. carctrl.cpp now starts with player.h, then
TaskGoTo.h, then Pools.h (carctrl.cpp:1-8). That gives 8 with 0 failed and the same `.data` and `.bss` order,
42f3c0 keeps at every shift, and 430050's room widened from -2..+0 to -16..+27. ord4's order with PedIntelligence.h
first also gave 8, but broke 430050 at shift 0. In AEPedSpeechAudioEntity.cpp, PedGroup.h ahead of Ped.h
(AEPedSpeechAudioEntity.cpp:1-3) put `CAEPedlessSpeechAudioEntity`'s constructor in place (2 to 1), and the room went
from -20..+32 to -8..+32. #4110 then reordered carctrl.cpp's definitions, which doesn't touch the include list.

**First ask whether include order can help at all.** ordf put a pad of 100 or 400 unused inline bodies at the top
and at the end of each fragile unit's include list (`~/.cache/gtasa-pc/fm/ordf/kit/padsearch.py`). Only a unit whose
count changes with the pad has waits of the IL-count kind
([11-23-0530](2026-11-23-0530-androids-includes-dont-bring-held-back-functions-forward-what-comes-ahead-of-the-units-own-headers-does.md)).
In AEPedSpeechAudioEntity.cpp the 400-body pad at the top freed one function, and moving each include to the top
and to the end found the one that does it. In gangwars, StencilShadows, Init_overlay, EventHandler, TaskPolice and
TaskAttack neither pad changed anything, so no include order helps them.

**The count windows weren't what held the fragile units.** ordf ran reorder.py's candidates (the model search,
address order and Android's order) in Camera, TaskAttack, carctrl, TaskPolice, EventHandler, Init_overlay,
StencilShadows, AEPedSpeech and gangwars, keeping candidates whose only try-func failures were fragile functions. With
main's `.data` and `.bss` order kept, none was better than main's, before or after #4106. So a payment that widens a
fragile window won't free their held functions by itself. But keeping main's data order isn't the rule to search by:
in Camera.cpp main's statics weren't in the original's order, and ordc (#4112) took it from 29 to 20 by scoring them
against config/data's addresses instead ([0016 (score
statics)](2026-11-25-0016-score-a-units-function-local-statics-against-config-datas-original-addresses-as-mains-own-can-be-out-of-order-and-link7s-data-bytes-in-place-can-fall-while-the-order-improves.md)).

**Kit trap:** ordf's `kit/evalc.py SOURCE CAND...` scores candidate texts by writing each over SOURCE and restoring it
afterwards. Pass it copies of the candidates, never the on-disk source path as a candidate: it then scores the
previous candidate's text.
