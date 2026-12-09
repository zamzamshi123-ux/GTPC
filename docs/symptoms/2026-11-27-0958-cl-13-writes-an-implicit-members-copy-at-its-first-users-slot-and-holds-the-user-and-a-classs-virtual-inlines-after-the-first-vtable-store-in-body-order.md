# cl 13 writes an implicit member's copy at its first user's slot and holds the user, and a class's virtual inlines after the first vtable store in body order

Family: calls

**Symptom:** copies of compiler-generated constructors and destructors, or of a class's virtual inlines and its
`??_G`, sit in another place than the original's, though every plain inline is in order. cpo's rules for these two
kinds (implicit members "right after their first user", virtual inlines "in vtable-slot order"; t15 and t16 in
[11-27-0958](2026-11-27-0958-cl-13-writes-an-inlines-copy-where-its-body-is-parsed-so-definition-order-decides-and-every-called-inline-gets-one.md))
were read off tests where the alternatives gave the same order.

**Try:** cp4's corrected rules (2026-11-27, #4244, open; black-box units on the real cl 13, `/O2 /Gy /GX /MT /J`, no
`.pch`, zsrv's scratch `fm/cp4/t/i1-i4` and `v1-v14`, index in `fm/cp4/tests.txt`):

- **An implicit member is written at its first user's slot, and the user waits.** So the copy comes *ahead* of the
  user, where the user's definition is, and the user comes out with the held functions. i1: `u0, A1(), ~A1()` (at
  u2's slot), `u5, A2(), ~A2()` (at u3's slot), `u6`, then u2 and u3, held. cpo's t15 had every implicit member ahead
  of u2, which "after the user" misread.
  - **Any compiled body is a user**, an inline only ever inlined included (i2: `g()` inlined into u2 puts A1's
    implicit members at g's slot, ahead of u0, and g and u2 wait; i3 the same for an in-class member).
  - **It nests**: an implicit member that needs another waits too (v9: `new W` needs `W()`, which needs `V()`; `V()` is
    written at u2's slot, and `W()` and u2 come after u5).
  - The user's own forward-call hold doesn't move the slot (i4). So in the original an implicit copy's place names the
    gap between pass-1 functions where its first user is *defined*.
- **Virtual inlines come right after the anchor, in body definition order, then `??_G`.** The anchor is the first
  function in emission order that stores the vtable: an out-of-line constructor (t16), an out-of-line destructor
  defined ahead of it (v2), an inline constructor's copy at its header slot (v1, v6), an in-class destructor's copy
  that something calls directly (v8), or an implicit constructor at its first user's slot (v3). A held anchor takes
  its virtuals with it (v7). The order is the bodies' definition order, not the vtable's: defined C, A, Bf gives C,
  A, Bf (v10), and Bf, C, A gives that (v11).
  - **A virtual whose body is parsed after the anchor is written at its own body's place.** With inline-constructor
    anchors, out-of-class bodies at the header's end come after every class's group (v12); with out-of-line
    constructors in the .cpp every body is parsed already, so the out-of-class ones come last in their class's group
    (v13).
  - `??_G` with an out-of-line destructor defined after the anchor is a forward call, so it's held (Events.obj's
    `??_E`s all come at the end). A derived class with an implicit virtual destructor has `??_G` and `??1` at the end
    of pass 1, ahead of the held functions (v4, v8).

**What it showed in the original, and #4244.** In Events.obj every class's GetEventPriority comes after its other
in-class virtual copies (CEventGunShot: GetEventType, GetLifeTime, GetSourceEntity, GetLocalSoundLevel,
CanBeInterruptedBySameEvent from 4ac6b0, then GetEventPriority at 4ac710), which is v13's out-of-class body. In
PedIntelligence.obj (inline-constructor anchors) the GetEventPriority copies come after all the classes' groups, at
5ff870-5ff910, in the order Escalator, SeenCop, OnFire, HateBadlyLit, Respect, Like, Dislike, HealthReallyLow,
HighAnger, HealthLow, LowAnger: libGTASA's decl_lines exactly (libGTASA's Events.h:3533, 3535, 3565, 3573, 3575-3577,
3582-3585), which is v12. libGTASA defines all 70 of PC's in-class GetEventPriority bodies after the classes, at
libGTASA's Events.h:3532-3612, and Android's Events.h has the same block.

#4244 (cp4, open) moves 64 of them out of their classes to after the classes, in libGTASA's order, same bytes. Each
moved body is +1 symbol number for everything after the block (il-dump of PedGroup.cpp: -2 at the class, +3 at the
definition). All 70 give +6 mod 64 and break PedGroup's 5f7800 by 9 bytes (two loads swapped; room -3..+2); 64 give
0, so six stay in class, said in the header's comment: CEventSoundLoud and CEventPotentialWalkIntoBuilding (no copy in
the original, so free) and CEventSexyVehicle, CEventPedToChase, CEventPedToFlee and CEventCarUpsideDown (one
Events.obj copy each stays out of place).

| on main f273a7c9a | main | #4244 |
|-|-|-|
| copy order (seq3) | 986 | 923 |
| own functions out of place | 18 | 18 |
| `.text` in place | 0x3c4413 (90.37%) | 0x3c45f6 (90.38%) |
| `.rdata` in place | 0x40ba8 (89.97%) | the same |
| objects at the original's address | 721 | 722 |
| pairreg | | 54 fixed, 0 regressed |

Per object Events 70 → 32, PedIntelligence 27 → 16, PlayerPed 7 → 4, PedGroup 6 → 4, TaskGangs 8 → 6, none worse.
EventHandler's LeaderExitedCarAsDriver constructor copy didn't move, only its GetEventPriority, so rdl's `.rdata`
warning holds
([11-27-0958](2026-11-27-0958-cl-13-writes-a-units-file-scope-data-in-reverse-definition-order-and-a-functions-literals-with-the-function-so-rdata-order-is-evidence-for-emission-order.md)).

Most of what's left in cpo's c-imp class (304 → 251) isn't first-user or anchor order: PedIntelligence's 60 are its
Events.h block on the wrong side of other headers' copies (include order), and in TaskFlee, TaskAttack, TaskPolice and
TaskCar the Clone and `??_G` copies are held copies interleaved with held own functions in pass 2 (TaskFlee's original:
seven Clones, two `??_E`, then FleePoint's CreateFirstSubTask 65d100 and CreateNextSubTask 65d150, then five more
`??_E`; ours has the two own functions ahead of the Clones). That needs a model of the pass-2 queue order, not yet
made. Kit: zsrv's scratch `fm/cp4/kit/` (cc13.sh, prio.py, prioplace.py).

**Update (2026-11-27, lp1, aud108, aud105):** the pass-2 queue model is made: each later pass walks the held items in
definition order, a held Clone at its body's place and a `??_G`/`??_E` at its anchor's place, and #4252 used it on
seven Task units
([11-27-1301](2026-11-27-1301-cl-13s-later-passes-walk-held-items-in-definition-order-so-a-later-passs-clone-run-gives-the-headers-class-order-and-a-held-g-gives-its-constructors-place.md)).
aud105's audit of #4244 (#3750 7216609346) refines v13: when the class's virtual destructor is in the class, the
out-of-class virtual comes after `??_G` and `??1`, not ahead of `??_G` (test a4; carctrl.obj's original has
CEventAcquaintancePedHate's GetEventPriority right after its `??_G`). #4251 then moved the six bodies #4244 kept in
class, paid by pay4
([11-27-1301](2026-11-27-1301-pay-a-count-window-by-giving-back-an-earlier-prs-payment-declarations-first-price-with-il-dump-and-measure-the-room-the-trade-spends.md)).
