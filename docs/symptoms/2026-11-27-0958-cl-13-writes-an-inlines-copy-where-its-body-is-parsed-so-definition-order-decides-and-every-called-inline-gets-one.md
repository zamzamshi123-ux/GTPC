# cl 13 writes an inline's copy where its body is parsed, so definition order decides and every called inline gets one

Family: calls

**Symptom:** an object's inline copies (its `.text` COMDATs) come out in another order than the original's, and the
function and its users are right. LINK 7 keeps cl's order, so each such copy counts in seq3's copy order
([11-27-0958](2026-11-27-0958-inline-copies-are-link-7s-hidden-order-21-own-functions-against-about-1076-copies-and-copy-order-changes-no-bytes-so-only-seq3-sees-it.md)),
and it isn't clear whether the first use, the names, the declaration order or the header's text decides it.

**Try:** order the bodies. cpo (2026-11-27, #4234) compiled 16 test units on the real cl 13 (`/O2 /Gy /GX /MT /J`, no
`.pch` unless noted; zsrv's scratch `fm/cpo/t/t1..t16`, `kit/cc.sh`), and aud102 (#4240) re-derived it with three units
of its own (m1-m3, `fm/aud102/kit/cc13.sh`) and recompiled t2, t4, t8 and t12 with the same results. Each inline body
is a record at the place its **body** is parsed, and its copy comes out at that record:

| test | source | section order |
|-|-|-|
| t1 | in-class A, B, C; the .cpp uses C, B, A | A, B, C |
| t2 | declared A, B, C; bodies after the class in the order C, B, A | C, B, A (body order, not declaration order) |
| m2 | declared A, B, C, D; bodies after the class D, B, A, C | D, B, A, C |
| m1 | P::A, P::B, Q::A, Q::B in-class, first used Q::B, P::B, Q::A, P::A | P::A, P::B, Q::A, Q::B |
| t7 | A, B in-class, C declared between them with its body after the class | A, B, C |
| t3 | free inlines f1, f2, f3 used in reverse | f1, f2, f3 |
| t10 | t1 with the names Zeta, Mid, Alpha | Zeta, Mid, Alpha (no name or hash order) |
| t8 | f1 used only by a function that's held | f1 at its slot, ahead of the plain users |
| t9, m3 | an inline reached only through another inline's inlined body | written out, at its slot |
| t12, m3 | a one-line inline inlined at every call (`mov eax, [4]; ret` in the caller) | still written out, at its slot |
| m3 | an inline nothing calls | no copy |
| t4 | in-class A calls C, defined below it | B, C, the own functions, then A and its user (held) |
| t13 | `/Yc` header P (A and C used), own header O | O's copies, the own functions that don't wait, then P::A, P::C in `.pch` order, then their users |

So:

- **Definition order decides**, through the include order and each header's text. First use, declaration order and
  names don't, for a plain inline.
- **Every called inline gets a copy**, held, inlined everywhere or reached only through another inline alike. An
  uncalled one gets none
  ([11-23-0537](2026-11-23-0537-cl-writes-out-every-inline-a-unit-calls-so-one-the-original-has-no-copy-of-was-never-called.md)
  saw the same from the original's side).
- **Precompiled inlines** come in `.pch` order, merged in at the unit's IL offsets
  ([11-25-1428](2026-11-25-1428-a-precompiled-inline-holds-its-caller-when-its-offset-in-the-creators-il-is-past-the-callers-offset-in-the-units.md)).
- **A hold moves a copy to a later pass** (t4): an inline that calls an inline defined below it waits, like an own
  function. So sorting a header can make or remove a hold when one of its inlines calls a later one of the same header,
  and only a LINK 7 measure shows it.
- **Three kinds depend on the .cpp's use order**: class-template members, at the unit's end, grouped by class
  ([11-27-0958](2026-11-27-0958-cl-13-writes-class-template-copies-at-the-units-end-classes-in-the-order-their-complete-type-is-first-needed-members-in-declaration-order.md));
  implicit members (constructor, destructor, copy constructor), at their first user's slot, ahead of the user, which
  waits; and virtual inlines, right after the first function that stores the vtable, in body definition order, then
  `??_G` (the vtable itself:
  [11-26-1438](2026-11-26-1438-cl-13-writes-a-vtable-next-to-the-first-function-that-stores-it-so-an-in-class-constructor-can-misplace-a-whole-rdata-run.md)).
  cpo read t15 as "right after the first user" and t16 as "vtable-slot order"; cp4's tests corrected both (#4244,
  [11-27-0958](2026-11-27-0958-cl-13-writes-an-implicit-members-copy-at-its-first-users-slot-and-holds-the-user-and-a-classs-virtual-inlines-after-the-first-vtable-store-in-body-order.md)).

**The census and the first batch.** cpo's census (`fm/cpo/kit/cen.py`, own-anchored, causes by partner kind, so
heuristic) put 1,430 copies and 23 own functions out of order on e7ada0d62: 73 inside one header, 268 between own
headers (include order), 6 precompiled.h order, 270 template first-use order, 312 implicit members and vtable
virtuals, 257 holds of own-header copies, 71 + 119 precompiled holds and merge offsets, 54 unknown. #4234 put 13
classes' member functions in libGTASA's DWARF decl_line order (for CEntity, libGTASA's order agrees with the
original's copies in 46 of 48 adjacent pairs, main's header did in 31), and seq3 went 1,097 → 1,050, objects at the original's address 716 → 718.
Where the original's copies disagree with libGTASA's line, the copies win: CPedIntelligence::GetMentalState stayed
where PedIntelligence.cpp's copies put it (5fecb0 ahead of AddTaskSecondaryDuck 5fecc0), though libGTASA declares it
at libGTASA's PedIntelligence.h:1419.

aud102 then found five adjacent pairs that main had in the original's order and #4234 reversed. In four, PC's copies
go against libGTASA's lines; in the fifth (script10's SetCanBeDamaged 46a310, GetVehicleTowedByThisOne 46a330)
libGTASA agrees with the copies, but its line for the getter (libGTASA's Vehicle.h:727) is outside the class entry the
sort read. #4240 put all five back with the copies' addresses in a comment at each (main's Physical.h:143-146,
PedIntelligence.h:846-850, 875-878 and 881-884, Vehicle.h:608-610): seq3 1,050 → 1,049 on its base, no symbol
changed. Before taking any class's DWARF order, check each moved pair against
the original's copies in every object that has both (`pairreg.py` over the two LINK maps); and read all the class's
declarations, not just its entry
([11-27-0958](2026-11-27-0958-read-every-dwarf-declaration-of-a-class-not-just-its-entry-as-179-member-lines-sit-outside-it.md)).
