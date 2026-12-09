# The original defined its files in Android's order, and its held functions come out in passes over that order

Family: order

**Symptom:** a unit's functions that call nothing that waits come out in place in ours, where the original has them
among the functions held to the end of the unit. Events.cpp (ord6, #3750): CEventDamage::ProcessDamage (4b3a20) sits
between AffectsPedGroup and ComputeDeathAnim, both held, and ComputeResponseTaskType, ComputeResponseTaskOfType and
the functions after them sit among the held `Clone`s. No pad, include order or header order frees them, and reorder.py
found nothing better than 15 out of place.

**Why:** the original's file is Android's text in Android's order. A function is held when it calls a function of the
file defined below it (docs/symptoms/2026-11-21-2244-*), and Android's Events.cpp defines ProcessDamage (its line
1499) just above the ComputeBodyPartToRemove it calls (1507), and CInformFriendsEvent's destructor (88) above the Flush
it calls (93). Listing Android's definitions with each one's PC address (ord7's scratch `andord.py`), the original's
277 functions are:

- the first pass, r0 to r230, in Android's order;
- the first pass of the held ones, in Android's order: GetSoundLevel (Android's line 54), the CInformFriendsEvent and
  CInformGroupEvent functions that call Flush (88-297), InformRespectedFriends (415), ..., ProcessDamage (1499),
  ComputeDeathAnim (1634), ..., CEventDanger's AffectsPedGroup (4114);
- a second: `CEvent::operator new` and `delete` (38, 44: CPool's New and Delete are templates, compiled at the end),
  both ComputeResponseTaskType and ComputeResponseTaskOfType (315-349), ComputeDamageResponse (991),
  CEventDamage::CloneEditable (1268), CEventScriptCommand::Clone (3262), CEventPotentialWalkIntoFire::AffectsPed (3820);
- a third: CInformGroupEventQueue::Add (250, which calls ComputeResponseTaskType) and InformGroup (400, which calls Add).

Moving ProcessDamage alone above ComputeBodyPartToRemove in ours holds it, and it comes out first of the held ones,
which are in definition order.

**Measured** (ord7, #3750, on 34980f7a1): Events.cpp's definitions in Android's order give 8 of 277 out of place
against 15, and the same bytes and `.bss`. Android's order compiled as it is (scratch `andsort.py`) does better than
ours for 33 units, so `reorder.py` now has it as a candidate (with and without its declarations rule), and with
`--rounds 2` over every unit with anything out of place it gives 295 of 11810 out of place in 98 objects (`link7.py
--compare`), against 387 in 114: Ped.cpp 18 to 3, PedIntelligence.cpp 15 to 7, Vehicle.cpp 14 to 6, specialfx.cpp 8 to
0, garages.cpp 5 to 1, Renderer.cpp 4 to 0 and 19 more. specialfx.cpp's function-local statics change order with its
emission (2026-11-20-1051) and come out in the original's (MatLTM at c803e8 ahead of DirectL and AmbientL). Camera.cpp's
candidates fail try-func.

**What held ComputeResponseTaskType there:** `CDecisionMakerTypes::GetDecisionMakerTypes`, which our PedIntelligence.h
declares and script.cpp defines, where Android has it in the class (PedIntelligence.h:554). cl 13 doesn't inline it
(the `new` has an unwind funclet), so in a header it's a COMDAT, and LINK keeps the first object's: script.obj is the
first of its callers in link order (117th; Events.obj is 149th), and the original's copy, 4684f0, is in script.cpp's
run. Its `new` calls the constructor, whose body comes later in the class, so it's compiled at the end of the unit
(docs/symptoms/2026-11-24-1058-*) and its callers wait. In the class: the sweep of every game unit gives 365 against 374
before any reorder, Events.cpp in Android's order 3 out of place, the bytes the same, and PedIntelligence.cpp's `.bss`
the original's with zero initialisers on ms_fThresholdDotProduct and m_sDeadPedWalkingTimer (the body touches
m_pPedDecisionTypes first, 2026-11-24-0731-*). But under the link it flips count-fragile 51a740 (Camera.cpp) and
5f8180 (PedGroup.cpp): their windows (`count-windows.py` against main's build) need 6 to 12 and 3 to 8 fewer symbols.
Not landed: a payment of that size isn't there to make with backed declarations.

**Left in Events.cpp** (with GetDecisionMakerTypes in the class): CEventBuildingCollision::CanTreatBuildingAsObject and
CEventPotentialWalkIntoObject::AffectsPed, held in the original's first held pass and in place in ours, are the file's
only two callers of `CModelInfo::GetColModel(int)`. Something on that path (ModelInfo.h's GetColModel, BaseModelInfo.h's,
ColModel.h's GetBoundBoxMin) waited in the original's unit, though our headers have Android's order there.
CEventPotentialWalkIntoFire::AffectsPed, in the original's second, comes out in our first.

**Found since:** the wait was ModelInfo.h's (ordw, #4110). libGTASA's DWARF has `CModelInfo::GetColModel(int)` in
the class (ModelInfo.h:82) and the `GetModelInfo(int)` it calls after the class (110), so GetColModel(int) and every
caller waited in the original. Ours had it the other way round. With libGTASA's layout, Events.cpp went from 8 to 6
out of place before any reorder, and the same move put callers in place in about a dozen more units
([2353 (DWARF table)](2026-11-24-2353-libgtasas-dwarf-definition-lines-for-every-header-inline-find-the-headers-where-a-caller-waits-in-one-build-and-not-the-other.md)).

**Since:** ordz (#4101) took `link7.py --compare` from 294 to 292 with two of Android's includes, and ordy (#4106)
to 281 of 11810 in 93 objects by defining CPlaceable::SetOrientation where libGTASA's DWARF has it
([11-24-2250 (DWARF lines)](2026-11-24-2250-libgtasas-specification-dies-give-each-header-inlines-definition-line-so-an-in-class-body-the-dwarf-has-after-the-class-shows-which-inlines-waited-in-the-original.md)).
ordf's include orders in carctrl.cpp and AEPedSpeechAudioEntity.cpp (#4108) took it to 278. ordw's five header moves
toward libGTASA's DWARF definition lines, with reorder.py on the units they change (#4110), took it to 215 of 11810 in
83 objects, and ordc's Camera.cpp order (#4112, 29 to 20) to 206. ordr's fresh reorder.py search (#4113: TaskGangs.cpp
3 to 1, batextur.c 3 to 2, and TaskPolice.cpp 3 to 2 by writing an inline out at its call,
[11-25-0139 (written out)](2026-11-25-0139-a-caller-held-by-a-waiting-in-class-inline-comes-out-in-place-when-the-inlines-body-is-written-out-at-the-call.md))
took it to 202, and aud57's Camera.cpp fix (#4115, 20 to 16) to 198 of 11810. So #3750's count has gone 278, 215,
206, 202, 198 over #4108 to #4115.

**The definition-order search is used up after #4110** (ordr): two full passes of reorder.py over the 82 units with
anything out of place, with and without ordf's statics constraint, two rounds each and Android's order as a candidate,
gained 3 functions (TaskGangs.cpp's and batextur.c's). What's left waits on inlines, mostly precompiled ones. pchm found
17 units whose waits go with `/Yu` of an empty precompiled header, 206 to 168 if build.py had a per-unit setting
([11-25-0139 (empty header)](2026-11-25-0139-seventeen-units-come-out-in-the-originals-order-only-with-yu-of-an-empty-precompiled-header-so-they-look-built-outside-the-games-header.md)).

**Not every function is in Android's order** (aud57, #4115): Android's Camera.cpp defines `CIdleCam::Process` above
the `CIdleCam::Run` it calls, and the original has it far below, so Android's order made it and its caller
Process_FollowPed_SA wait a pass
([11-25-0139 (callee below)](2026-11-25-0139-androids-order-can-define-a-function-above-a-same-file-callee-the-original-had-it-below-so-check-each-android-order-move-for-that-before-blaming-a-header-inline.md)).

**Try:** for a held function that calls nothing that waits, list Android's definitions with each one's PC address. If
the original's order is Android's in passes, define the file in Android's order (reorder.py tries it) and look for
what each pass's functions wait for there.
