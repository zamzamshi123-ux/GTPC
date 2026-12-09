# A unit's head copies of its own class's inlines give the original's member order inside the class, where libGTASA and PC can differ

Family: classes

**Symptom:** a unit's own functions are in place, but its head copies of its own class's in-class inlines aren't
(gml's copyscore, own plus copies). The class's members are in Android's order, and libGTASA's DWARF either agrees with
Android or puts one member somewhere the copies don't.

**Try:** order the in-class bodies as the unit's copies come out. The head copies of a class the unit parses itself
come out in the class's order (R1 of
[11-26-1001's holds](2026-11-26-1001-cl-13s-holds-forward-calls-hold-callers-an-implicit-member-holds-its-first-user-once-per-constructor-link-and-pass-mates-come-out-in-definition-order.md)),
so the original's copy addresses order the members. Use libGTASA's decl_lines to choose where the copies leave a
choice, and say in the comment where PC and libGTASA differ. A move inside a class changes no symbol count. il-dump
shows +1 only for the members between the old and new places, and +0 after them (gpd). Measured on four landings, with
the same bytes and link7 unchanged each time:

- **Physical.h** (mbo, #4201). Set/GetIgnoresExplosions go ahead of Set/GetNeverGoStatic: the copies are 5420b0 <
  5420c0, and libGTASA has :187-190. The three damage getters go after FlushCollisionRecords: the copies are 5420f0 <
  542100, and libGTASA has :203, then :211-213 (main's Physical.h:135-140 and :181-186). Moving FlushCollisionRecords up
  instead scored the same, but moving the getters down keeps GetMass (libGTASA's :175) ahead of them as libGTASA does.
  Physical's own plus copies went from 15 to 13.
- **PedIntelligence.h** (mbo, #4201). GetMentalState and AddTaskSecondaryDuck go ahead of FindTaskEventResponseByType.
  The copies run GetMentalState 5fecb0, AddTaskSecondaryDuck 5fecc0, FindTaskEventResponseByType 5fece0,
  FindTaskDefaultByType 5fed10. libGTASA agrees for AddTaskSecondaryDuck (:1328 < :1369), but has GetMentalState at
  :1419, after them. That is a PC/mobile difference the copy forces, and the comment says so (main's
  PedIntelligence.h:910-914). PedIntelligence's own plus copies went from 34 to 32.
- **GetPedDecisionMakerTypeInGroup** (aud86's lead, gpd, #4204). #4202 had put its body in the class after the FindTask*
  bodies, and its copy came out after 5fed10. Just ahead of GetMentalState (main's PedIntelligence.h:915), its copy is at
  the original's 5feca0, between `CDecisionMakerTypes::GetEventIndex`'s (5fec90) and GetMentalState's (5fecb0).
  libGTASA has it at :1314, ahead of the FindTask* members (:1368-1372). PedIntelligence's own plus copies went from 25
  to 24 of 291.
- **IsBopping** (ibp, #4207): a body libGTASA defines in the `.cpp` goes there, and its copy then comes out at its
  definition (63c8e0; see
  [per-key shifts](2026-11-26-1812-a-header-edit-moves-only-the-count-keys-that-see-it-so-measure-each-key-with-cwprobe-instead-of-assuming-every-reader-shifts-alike.md)).

**Copies can also show that a `.cpp` function was a header inline** (mbo's report on Pad.cpp, not landed). The
original's 53ed70-53ef60 holds nine in-class copies and our nine Pad.cpp definitions, all in libGTASA's Pad.h
declaration order (decl_lines 447, 448, then RightStickJustMoved near RightStickYJustActivated at :506, then 508, 511,
513, 514, 515, 518, 520 to 524, 537, 540, 542 and 546). An xref scan of the exe (`fm/mbo/kit/xref.py`: E8/E9 targets and absolute dwords)
finds one reference to RightStickJustMoved, GetAccelerateJustDown's tail jump at 540479, and none to the other eight.
A header inline nothing calls is emitted only if the unit uses it, and our Pad.cpp writes each of them out inside
another function: LeftShoulder2JustDown in GetLookLeft, CycleWeaponLeftJustDown and ShiftTargetLeftJustDown;
RightShoulder2JustUp in GetLookLeft; LeftShoulder2JustUp in GetLookRight; DPadUpJustUp in NextStationJustUp;
DPadDownJustUp in LastStationJustUp; SelectJustDown in CycleCameraModeUpJustDown; ButtonSquareJustDown in JumpJustDown.
LeftShoulder1Down has no clear user. So the nine were probably Pad.h inlines that those functions called and inlined.
Moving them is +18 symbols in every Pad.h reader, against ControllerConfig's -6..+6 and Stats' -4..+4 after #4202, and
pay found three more problems: the callers would have to be rewritten to call them, RightStickJustMoved's real tail
call argues against an inline, and LeftShoulder1Down in the class would lose its 53edb0 copy. They aren't tagged, so
they're a lead.

Kits: zsrv's scratch `fm/mbo/kit` (objord.py, xref.py, mv.py, trial.sh), `fm/gpd/`, `fm/aud86/t1.patch`.
