# 2026-11-30: CVehicleModelInfo::CustomCarPlatingAvailable ahead of SetCustomCarPlateDesign (#4475)

**Done:** script10.obj's CVehicleModelInfo::CustomCarPlatingAvailable copy (46a540, one of #4475's rows) is in place.
VehicleModelInfo.h defines it in the class right ahead of SetCustomCarPlateDesign instead of after
SetWheelUpgradeClass. Measured on main a488f03a8:

| | main | this |
|-|-|-|
| build | `matches` | `matches` (normal exe too) |
| copies out of order (seq2 on the LINK 7 maps) | 89 in 25 objects | **88** in 25 (1 fixed, 0 new) |
| own functions out of place | 0 | 0 |
| LINK 7 image (`--link-only --link7`) | 6,164 bytes differ | **6,146** |
| `.bss` (bssdump) | | 0 of 473 objects differ |

`count-windows.py --shifts -2:2 --check config/count-windows.csv` passes: no window narrows.

**Learned:**
- script10.cpp's run has the pair adjacent and swapped against our header: CustomCarPlatingAvailable 46a540,
  SetCustomCarPlateDesign 46a550. libGTASA's DWARF declares Set :297, GetCustomCarPlateDesign :298 and
  CustomCarPlatingAvailable :299, so the original's place isn't the DWARF's: a fitted order.
- VehicleModelInfo.h is in no precompiled header, and the move stays in the class: no symbol, and no other object's
  rows change.
- #4500 (mscr's magic numbers for the script files) is closed, so the script rows of cen11's census are no longer held.
  script11's CAnimBlendHierarchy::GetTotalTime doesn't move for any place of AnimBlendAssociation.h's include line
  (swept over the first 70 lines: 1 or 2 out everywhere).

**Decided:** fitted order, untagged, with a comment saying where the DWARF has it and which copies place it.

**Next:** script's five and script10's CQuaternion, script11's and script12's rows are in cen11's census.
