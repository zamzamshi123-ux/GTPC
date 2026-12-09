# 2026-11-30: CWorld's scan-code and LOD-list accessors and CEntity::GetLod at the places streaming's copies give (#4475)

**Done:** three of streaming.obj's copies out of order are in place, by moves inside their classes:
- World.h: GetCurrentScanCode ahead of GetSector, and GetLodPtrList right after GetRepeatSector, where libGTASA's
  DWARF declares it (:56). streaming.cpp's run is GetCurrentScanCode 407250, GetSector 407260, GetRepeatSector 4072a0,
  GetLodPtrList 4072c0, AdvanceCurrentScanCode 4072e0. The DWARF declares GetCurrentScanCode after
  AdvanceCurrentScanCode (:60), so that one is fitted.
- Entity.h: GetLod ahead of IsInCurrentArea (the run is GetRwObject 406fe0, GetLod 406ff0, IsInCurrentArea 407000).
  The DWARF declares it after SetLod (:197): fitted.

Measured on main a488f03a8:

| | main | World.h only | this (World.h and Entity.h) |
|-|-|-|-|
| build | `matches` | `matches` | `matches` (normal exe too) |
| copies out of order (seq2 on the LINK 7 maps) | 89 in 25 objects | 87 | **86** in 25 (3 fixed, 0 new) |
| own functions out of place | 0 | 0 | 0 |
| LINK 7 image (`--link-only --link7`) | 6,164 bytes differ | 6,164 | 6,171 |
| `.bss` (bssdump) | | | 0 of 473 objects differ |

`count-windows.py --shifts -2:2 --check config/count-windows.csv` passes: no window narrows.

**Learned:**
- World.h is in no precompiled header and Entity.h's move stays inside the class, so neither costs a symbol.
- The image doesn't follow the copies here: streaming.obj's run is still shifted by its stub runs (nullsub_212,
  EmptyStreamingFunction1-3), so a copy put in its slot inside the run saves no byte, and GetLod's move costs 7 bytes
  elsewhere in the run. #4308's flip counts copies, so both moves are kept.

**Decided:** both moves are fitted orders, untagged, each with a comment saying where the DWARF has it and which
copies place it (original layout as evidence, 2026-11-28).

**Next:** streaming's other rows are its stub runs (names ruling), the CStreamingInfo/CRenderer runs after
EmptyStreamingFunction1 and 3, and population.h's GetPedGroupPed/GetNumPedsInGroup (#4553's journal).
