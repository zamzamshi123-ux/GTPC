# An inline that calls an inline whose body comes later is compiled at the end of the unit, and no IL releases its callers

Family: order

**Symptom:** a unit's functions wait for the end pass and no amount of the unit's own IL frees them. ord5's pad of 100
to 1,500 unused inline bodies, at any include slot, leaves Camera.cpp, Events.cpp, Vehicle.cpp, World.cpp,
TaskAttack.cpp and the rest as they are. Just ahead of the held functions, the object emits copies of
`CVector::Magnitude`, `CPlaceable::SetPosition(const CVector &)`, `CTimer::GetTimeElapsedInMilliseconds` and
`CEventVehicleHitAndRun::IsCriminalEvent`. Each of them calls an inline whose body comes after its own in the unit's text.

**How it works** (ord6; scratch pairs with the build's flags, and probe functions put into the game's units):
- An inline body that calls another inline whose body cl hasn't parsed yet is compiled at the end of the unit, and every
  function that calls it waits for it. The later body can be an in-class body further down the class, or the body of a
  member that's only declared in the class and defined `inline` after it.
  `struct T { static unsigned A() { return GetStep() * 2.0f; } static float GetStep() { return s; } ... };` puts A and
  its callers after the unit's other functions.
- Nothing seen releases it. It still waits with 300 of the unit's functions ahead of the caller, with the header
  precompiled (made through `#pragma hdrstop`, as the build makes it), and when an earlier function of the unit calls
  the later inline itself.
- These are ready at once: an inline calling one whose body came before it; a call to a later member that has no body;
  an out-of-class inline after the class calling an in-class member.
- In the game, a probe `float zzP(CVector *v) { return v->Magnitude(); }` 2,800 lines into Events.cpp goes to the end
  pass. The same probe with `Magnitude2D()`, `MagnitudeSqr()` or `CMaths::Sqrt` stays in place.
- A rough census of the game's headers (scratch `fwd.py`, which misses overloads) finds 39 such calls. Besides the
  four above: CRect's, CQuaternion's, CNodeAddress's, CWeapon's, CDecisionMaker's, CAcquaintance's and
  CAnimNameDescriptor's constructors, CPool's members (a template, compiled at the end anyway) and CLinkList::Clear.
  Android's headers have all but six of them. The six are CTimer's (fixed here) and five whose comments cite libGTASA's
  DWARF: CWeapon, CAnimNameDescriptor, CPlaceable::SetOrientation (GetPosition out of the class), CAcquaintance and
  CPPTriPlantBuffer.

**Whether the original had them.** Each header change was swept over all game units, and every unit it changed was
reordered with `reorder.py`. Compared before the reorder, a change that frees waiters usually looks worse, because the
definitions were ordered for the held state.
- MagnitudeSqr's body ahead of Magnitude: after the reorder, TaskAttack.cpp has 8 out of place against 21. Vehicle.cpp has
  18 against 15, Automobile.cpp 12/9, TaskGoTo.cpp 15/8 and carctrl.cpp 14/10. So the original's Magnitude callers
  waited, as libGTASA's DWARF order for Vector.h has them.
- SetPosition(x, y, z) ahead of SetPosition(const CVector &), which is Android's order: after the reorder, 387 against 378.
  So the original's SetPosition(vec) callers waited too.
- `CTimer::GetTimeElapsedInMilliseconds` goes through `GetTimeStep()` (#3751's form), whose body came after it. The
  original has callers of it in place, held by nothing else: CIdleCam::ProcessIdleCamTicker (Camera.cpp, 12th of 221),
  CTaskSimplePlayerOnFoot::PlayerControlFighter (TaskPlayer.cpp, 6th of 22) and CTaskSimpleChoking::ProcessPed
  (TaskAttack.cpp, 64th of 200, where a probe shows GetPosition ready). With GetTimeStep moved above it in Timer.h and the
  24 units that call it reordered, the units come to 378 against 403. hud.cpp goes from 3 to 0 and TaskPlayer.cpp from 7
  to 0. hud.cpp's function-local statics move with its emission order (2026-11-20-1051), and after the reorder they're
  back in the original's order. No byte changes (ord6).

**Try:** for a held function that no pad frees, look at the copies emitted just ahead of the end pass for an inline that
calls a later one. Where our header's order or form differs from Android's or the DWARF's, test the other order. Judge
it only after reordering the units it changes, by their total and their `.bss` order.

**SetOrientation didn't wait in the original (ordy, #4106).** Of the census's six, CPlaceable::SetOrientation's
comment cited the DWARF only for GetPosition's place after the class. libGTASA's DWARF defines SetOrientation after the
class too, after GetPosition, so in the original its callers didn't wait. Defined there, 11 functions came out in
place (281 of 11810 out of place, from 292). How to read each inline's definition line from the DWARF is in
[11-24-2250 (DWARF lines)](2026-11-24-2250-libgtasas-specification-dies-give-each-header-inlines-definition-line-so-an-in-class-body-the-dwarf-has-after-the-class-shows-which-inlines-waited-in-the-original.md).

**Templates aren't an exception (ordw, #4110).** The census set CPool's members aside as compiled at the end anyway.
They wait by this rule like any other inline: with Pool.h's flag accessors moved above `New` and `Delete`, four units'
pooled `operator new` or `delete` came out in place
([2353 (templates)](2026-11-24-2353-class-template-members-wait-by-the-same-rule-so-a-pools-flag-accessors-below-new-and-delete-held-every-pooled-operator-new-and-delete.md)).
And CTimer's fix above is one place where PC's header differs from libGTASA's: libGTASA's DWARF declares
`GetTimeElapsedInMilliseconds` at Timer.h:83 and `GetTimeStep` at 90, both with in-class bodies, so by the DWARF its
callers would wait. The three callers measured in place show they didn't wait in PC's original, so #4110 left ours
(GetTimeStep first) as it is.
