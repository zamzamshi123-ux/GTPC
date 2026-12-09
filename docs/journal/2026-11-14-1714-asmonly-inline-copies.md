# 2026-11-14: the still-asm game copies, one pass (asmonly)

**Done:** went through the 177 game functions with no matched row (`nearmiss/asm-only-game.txt`), minus the static
initialisers and eh handlers, with five helpers by address range. 42 were accepted at first, 29 after the merge below
(28 matching, 492cb0 dual): Android's
body-less accessors given bodies and used where Android's text uses them, empty constructors and destructors Android
defines at the top of a file, implicit constructors that come out once a file defines its arrays as Android does, the
stores' `GetSize` statics from the DWARF, and two copies objects already emitted (`std::_Destroy<const CTask *>`,
`CAnimBlendClumpData::GetList`).

**Learned:** the header symbols these accessors add flip the count-fragile functions: Camera.cpp's three (one pad
since #2492, now 7), PedGroup.cpp's AllocateDefaultTasks (pad 3, the only count that works), and two that main had just
freed of pads, EventHandler.cpp's 4c2610 (pad 29 of 2-56) and Init_overlay.cpp's LoadHandlingData (pad 26 of 4-49).
Six more copies were identified but left out because they flip functions without a pad (ControllerConfig.cpp's
52fe10) or too many at once: 61c170 `CWeaponInfo::GetAnim2FireTime`, 61c1e0 `CTaskSimpleFight` base attack range,
6672f0 `CVector2D::operator=(const CVector &)`, 685720 `CWeaponInfo::GetStealthAnimGroup`, 6d0a80
`CVehicle::GetBodyDirtLevelUInt8` and 6d56a0 `CVehicle::DoReverseLightEffect`.

**Decided:** a copy is placed only when something says which function it is: an Android name with that body, an
object that already emits it, or the order of Android's text. Bare `ret`/`mov eax, ecx` stubs with no such evidence
stay in asm (Camera.cpp's sixteen `ret N` nullsubs, 509a10/509a20, and about forty others), as do bodies with no
Android name (5098e0, 4d7880, the PC-only Pad.cpp, osw.cpp and MemoryMgr.cpp ones).

**Next:** 5eccb0 is two functions PedAttractor.obj already emits (`vector<CPedAttractor *>::_Xlen`, 123 bytes, and
`vector<CPed *>::_Buy` at 5ecd30): its functions.csv row needs splitting. 6e52d0 (`CRenPar::InterpolateAll`, emitted by
WaterLevel.obj) is 11 bytes off, one `movsx` scheduled differently. The six flip-only copies above can come in with a
ControllerConfig.cpp pad if the maintainer wants them.

## Update: merged with main (b57f109a7, then bb0cf1269), no pads (2026-11-14)

The maintainer asked for no pad the tree doesn't need. Merged main (#2500, #2502, #2508, #2512) instead of rebasing,
took main's Camera.cpp and ControllerConfig.cpp, and removed every pad this branch had (Camera, PedGroup, Stats,
ControllerConfig, Init_overlay). Five functions failed then: 518500 and 51a740 (Camera), 52fe10 (ControllerConfig),
55a780 (Stats), 5f8180 (PedGroup).

`il-dump.py` per header (main's copy swapped in, one at a time) gave each header change's symbols ahead of the pinned
symbols: CompressedFloat.h +6, Placeable.h +6, VisibilityPlugins.h +4, mblur.h +4 (Camera.cpp only), Camera.h's
GetOldMatrix body +2, World.h +2, Vehicle.h's GetVehicleUpgradeArray body +2, VehicleModelInfo.h +2 (Camera.cpp
only); AnimBlendAssociation.h (ClearCallback for the friend) and TaskBasic.h (after the pinned constructor) 0. For
Init_overlay.cpp's "DATA": PC_GrassRenderer.h +4, door.h +3, RealTimeShadow.h +2, zones.h +1. A new in-class getter
costs 3 (2 if static), a body given to a declared one 2.

PedGroup.cpp's `CTaskComplexSequence` constructor matches at one count only (7 mod 64), and every one of the first
six adds ahead of it (+22 together; the pad sweep matches at +42 only). Nothing natural found gives -22 or +42, so the
copies that need them are left out: 40ef90, 411580 (CompressedFloat.h), 4a13a0 `CCamera::GetOldMatrix` and 4a1390
`CMatrix::GetTranslate` (fxEmitter.cpp emits it only through GetOldMatrix), 54e8c0 `CMatrixLink::GetNext`, 54e8d0
`CMatrixLinkList::GetLastInList1`, 59f040 `CWorld::GetObjectsWithControlCodePtrList`, 5531a0/5531b0
`CVisibilityPlugins::GetAlphaList`/`GetAlphaUnderwaterList`, 447010 `CVehicle::GetVehicleUpgradeArray`. With them out,
Init_overlay.cpp's LoadHandlingData was +10 (window -42..+4): 5dab80/5dab90 `CGrassRenderer`'s constructor and
destructor and 6a0590 `CDoor::RetAxes` are out too (+3 left). Camera.cpp (+6, with ~CMBlur and GetLinkedUpgradeList),
Stats.cpp (+2) and ControllerConfig.cpp (0) match with no pad.

**Next:** the 13 left-out copies come back with real DWARF members that put PedGroup's constructor back on 7 (+42
ahead of TaskBasic.h's constructor, or -22) and keep LoadHandlingData's window; measure with `il-dump.py` per header.
