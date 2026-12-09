# Function-local statics follow emission order, so moving a static-free callee later can move its caller's statics

Family: data

**Symptom:** a definition order for a unit has fewer functions out of place, and none of the functions it moves has a
static. But the unit's function-local statics come out in another order than main's.
Camera.cpp (ordf, #4108, #3750): reorder.py's model search found an order with 25 out of place against main's 29, and
Android's order gives 24. Both change the order of Camera.cpp's function-local statics (and both fail count-fragile
functions in try-func: 518500 for the first, 51a740 and 51b850 for the second).

**Why:** cl 13 writes each function's statics into the object as it emits the function, so LINK 7's layout has them in
emission order. And a function that calls one of the file's functions defined below it waits for the end of the unit
([11-21-2244](2026-11-21-2244-cl-13-emits-a-function-after-the-files-others-when-it-waits-for-a-callee-or-an-inline.md)).
So moving a callee down can hold its caller, and the caller's statics then come out later, though neither function's
text changed. In Camera.cpp, moving the static-free `CCam::GetCoreDataForDWCineyCamMode` (Camera.cpp:5457) below
`CCam::Process_DW_PlaneSpotterCam` (6774, which calls it at 6786) holds Process_DW_PlaneSpotterCam and moves its 13
statics. Where the addresses go within one function is a separate rule
([11-20-1051](2026-11-20-1051-function-local-statics-addresses-run-in-reverse-order-of-their-first-reference-in-pcs-code.md)).

**Try:** check a reorder's statics against the original's addresses in config/data, not against main's order
([0016 (score statics)](2026-11-25-0016-score-a-units-function-local-statics-against-config-datas-original-addresses-as-mains-own-can-be-out-of-order-and-link7s-data-bytes-in-place-can-fall-while-the-order-improves.md)).
ordf held the predicted emission order of every function with statics fixed, to keep main's order
(`~/.cache/gtasa-pc/fm/ordf/kit/ordf.py`), and with that found nothing better than 29 in Camera.cpp. That constraint was
the wrong one: main's own Camera statics were 69 out of the original's address order. ordc (#4112) scored candidates
against config/data's addresses instead and landed 20 out of place, with 53 statics out of order. specialfx.cpp and
hud.cpp
([11-24-1400](2026-11-24-1400-the-original-defined-its-files-in-androids-order-and-its-held-functions-come-out-in-passes-over-that-order.md),
[11-24-1058](2026-11-24-1058-an-inline-that-calls-an-inline-whose-body-comes-later-is-compiled-at-the-end-of-the-unit-and-no-il-releases-its-callers.md))
show the same: there a reorder brought the statics into the original's order.

It works one way only. Moving a held function's own definition doesn't move its statics: a held function comes out in
its pass wherever it's defined. ordc moved `CCam::Process_FollowCar_SA` five places later and it emitted the same.
To move a held function's statics, change what it waits for.
