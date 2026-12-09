# An include move that frees a waiter raises the count until the definitions are reordered

Family: tools

**Symptom:** a search over include orders or pad slots, scored by the unit's out-of-place count, finds nothing for a
unit whose held functions do wait for the IL count. TaskPlayer.cpp (7 out of place) got worse with ord5's 100-body pad
at the top, 7 to 11, so it was put among the units whose waits "aren't the IL-count kind". With the pad,
CTaskSimplePlayerOnFoot::ProcessPlayerWeapon does come out in the first pass. It had been waiting for Placeable.h's
GetPosition and GetForward, which the unit parses itself (Placeable.h isn't in the precompiled header's closure) and
which call matrix.h's precompiled accessors (ord3's rule). The count rose because the definitions had been ordered for
the held state. With the waiter freed, the old order puts it in the wrong place.

**Try:** score a candidate by what reorder.py can make of it, not by its raw count. A scratch `incpot.py` was used only
as a filter. It moves each include to the front, takes as held everything from the first function emitted after one
defined below it, and counts the order that puts the held ones last. That ignores waits on the file's own functions, so
it's a loose bound: Collision.cpp scored 1, and reorder.py's model found 7. For each filtered candidate, `reorder.py`
then compiles the orders, and `try-func.py`, the unit's `.bss` order against main's and the full build decide. (For
function-local statics, compare with the original's addresses in config/data rather than with main's order, which can be
wrong itself: [0016 (score
statics)](2026-11-25-0016-score-a-units-function-local-statics-against-config-datas-original-addresses-as-mains-own-can-be-out-of-order-and-link7s-data-bytes-in-place-can-fall-while-the-order-improves.md).)
In TaskPlayer.cpp, PedGroup.h first gives 10, and reorder.py brings it to 2. With Timer.h's GetTimeStep moved
(2026-11-24-1058-*), it comes to 0. Over the 116 units with anything out of place, single moves to the front then helped
only TaskPlayer.cpp, AEPedSpeechAudioEntity.cpp (Ped.h first, 5 to 2), World.cpp (copped.h, 8 to 6) and TaskGoTo.cpp
(Pad.h, 9 to 8). Trailer.cpp's best move changed its `.bss` order. carctrl.cpp's is the one that moves count-fragile
42f3c0 (ord5).
