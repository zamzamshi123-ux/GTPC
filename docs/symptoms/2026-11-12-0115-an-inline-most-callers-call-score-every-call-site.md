# An inline that most callers call and a few take: score every call site before writing it out

Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-15.

Family: calls

**Symptom:** a header function's body is written out by hand at several call sites (as two calls of a helper, a
local, an `||`), because the original inlines it there while other files call its out-of-line copy, and an inline
definition seemed to inline everywhere. `CCamera::IsSphereVisible(const CVector &, float)` (420d40) was written out in
eight places (#745, #909), and `CPopulation::AddDeadPedInFrontOfCar` (612cd0) was a draft for it.

**Seen:** the copy at 420d40, like the three-argument form's at 420c40, sits in carctrl.cpp's run of inline copies
(after carai.cpp's, before carctrl.cpp's own code), so it's a header inline whose first emitter is carctrl.cpp. With
it inline in Camera.h, the logging compiler scores every site (`early` 63 to 69 by the arguments, `inlT` 74):

| Sites | weighted |
|---|---|
| the sites the original inlines (pickups, entryexits, script, Ropes, Entity, specialfx, WaterLevel) | 58 to 69 |
| the matched sites it calls, but one | 78 (`PlaceFormationGroup`) to 1458 (`CBulletInfo::Update`) |
| `CSkidmarks::RegisterOne` | 47 |

So a single site was the reason for all eight workarounds. Its two search loops ahead of the call as `while`s
([2026-11-11-2038](2026-11-11-2038-whiles-ahead-of-a-call-compound-its-inline-weight.md)) take it to 116 (62 and 66
for either alone), and the call stays out of line with its bytes unchanged. The written-out sites then match as
Android writes them, and so does the draft, but `CStuckCarCheck::AttemptToWarpVehicle` (463a60), whose inlined `return false` gets its own
copy unless the last test is turned round (`if (NumberOfEnts == 0) { ...; return true; } return false;`). The
body's form (if/return, `||`, a bool local, `else if`, a ternary) was tried as well: Android's if/return is the one
that keeps the copy and every caller.

**Try:** when a FAKEMATCH writes out an inline, make it the inline, log the weight at every call site of it (not
only the tagged ones), and look for the few that land on the wrong side of `inlT`: the fix belongs at those. The
copy's matched row goes to its first emitter's file (2026-11-11-2121).
