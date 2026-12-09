# Read every DWARF declaration of a class, not just its entry, as 179 member lines sit outside it

Family: tools

**Symptom:** a header sorted into libGTASA's DWARF order (to give LINK 7 the original's copy order) has members whose
place the sort didn't decide, or decided against libGTASA. #4234 (cpo) sorted 13 classes by the decl_lines of their
first full class entry in libGTASA's DWARF (`DW_TAG_class_type` with its children, read by cpo's dwclass.py). Every
pair it flipped agreed with that entry, on armv7 and arm64 alike (the decl_lines are the same for all 13 classes). But
CPad::IsDisabled was placed by hand as having "no DWARF line", and script10.cpp's SetCanBeDamaged/GetVehicleTowedByThisOne
copy pair came out reversed.

**Try:** collect every `DW_TAG_subprogram` whose linkage name has the class's prefix, wherever it is, and take its
decl_line (aud102, #4240; zsrv's scratch `fm/aud102/kit/alldecl.py DUMP OUT.json`, matching `_ZN[K]<len><class>`).
A member declared in another CU's copy of the class, or only as an out-of-class declaration, carries its line there
and not in the first entry. For the 13 classes that's **179 declarations** the first entry doesn't have:

| class | outside the entry | e.g. |
|-|-|-|
| CVehicle | 109 | GetVehicleTowedByThisOne (libGTASA's Vehicle.h:727), GetVehicleUpgradeArray :706, GetIsLawEnforcer :768, SetMatrixForOrientation :786 |
| CPad | 32 | the whole Disable/EnableControls block, libGTASA's Pad.h:805-823, IsDisabled at :805 |
| CPed | 8 | GiveObjectToPedToHold, StopPlayingHandSignal, ... |
| CVehicleModelInfo | 2 | |
| the rest | constructors and destructors | |

Against the full set, #4234's sort had four kinds of moved pair against libGTASA: CPad's 805-823 block ahead of
ButtonCircleJustDown (:546) and the DPad/Button bodies; IsDisabled after :806-811; CVehicle's :706, :768 and :786 ahead
of GetVehicleType/GetBaseVehicleType (:612/:613); and GetVehicleTowedByThisOne (:727) ahead of SetCanBeDamaged (:651).
No object of the original keeps both copies of any of these pairs except the last, so the others are copy-neutral.
#4240 put the last back after SetCanBeDamaged (main's Vehicle.h:608-610) and IsDisabled first in its block, which is
both libGTASA's line and the copies' order (entryexits.cpp's 43e140 ahead of DisableControlsPedCode 43e150; main's
Pad.h:370-372).

**The five reversed pairs, and the gate.** Run `pairreg.py` (the same kit) over main's and the change's LINK 7 maps: it
lists the adjacent pairs of the original's copies that the change put into or out of order. #4234 fixed 56 and
reversed 5, though seq3's total fell 1,097 → 1,050 and per object 18 got better and none worse. The five were
Physical.cpp's GetDamageImpulseMagnitude 542100 / FlushDamagedPieceRecord 542110, carctrl.cpp's IncrementAngerAtPlayer
421050 / GetTaskActive 4210c0, Events.cpp's IsPedStuckInAir 4abef0 / GetTaskSecondaryPartialAnim 4abf00,
EventHandler.cpp's StopTimers 4b8590 / GetTaskPhysResponse 4b85a0 (with GetNextEventResponseSequence 4b8580 first),
and script10's pair. In the first four PC's copies go against libGTASA's lines, the same reasoning that kept
GetMentalState in place
([11-27-0958](2026-11-27-0958-cl-13-writes-an-inlines-copy-where-its-body-is-parsed-so-definition-order-decides-and-every-called-inline-gets-one.md)).
#4240 fixed all five with no regression (pairreg 5 fixed, 0 regressed; seq3 1,045 → 1,044 on cd72e873c).

What aud102 also checked, as a recipe for auditing a header sort: only member-function declarations moved (`items.py`
splits each class into comment-plus-declaration items with their access and `#if` context), every line is the same
multiset with whitespace stripped, and access specifiers, `#if` blocks, data members and the virtuals' order (the
vtable) are unchanged. One comment was split by the sort (GetMaxNumVehiclesInRange's), which #4240 put back. reord2.py
treats a declaration that returns `class X *` or `class X **` as a barrier, so CPedIntelligence's GetNearbyPeds and
GetNearbyVehicles weren't sorted: check that before reusing it. Android's headers follow libGTASA's lines in every
same-run pair where they differ from PC's fixed headers, except CAnimBlendAssociation, where libGTASA sides with PC
in 72 pairs.
