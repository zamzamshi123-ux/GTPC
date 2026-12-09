# 2026-11-30: CPedIntelligence::ClearTaskEventResponse after GetTaskSecondarySay (#4475)

**Done:** EventHandler.obj's last copy out of order, CPedIntelligence::ClearTaskEventResponse (4b8610, one of #4475's
90), is in place. PedIntelligence.h defines it in the class after GetTaskSecondarySay instead of after AddTaskDefault.
Measured on main 3287c86b5:

| | main | this |
|-|-|-|
| build | `matches` | `matches` (normal exe too) |
| copies out of order (seq2 on the LINK 7 maps) | 90 in 26 objects | **89** in 25 (1 fixed, 0 new) |
| own functions out of place | 0 | 0 |
| LINK 7 image (`--link-only --link7`) | 6,261 bytes differ | **6,164** |
| `.bss` (bssdump) | | 0 of 473 objects differ |

`count-windows.py --shifts -2:2 --check config/count-windows.csv` passes: no window narrows (Stats 55a780 is -0..+2,
one wider than the file's).

**Learned:**
- The original's EventHandler.cpp copies follow our PedIntelligence.h order everywhere but here: GetTaskSecondarySay
  4b8600, ClearTaskEventResponse 4b8610, RemoveEvent 4b8620. libGTASA's DWARF defines it at :1325, between
  AddTaskDefault and GetTaskPhysResponse, as ours did, so no unit text was going to move it (cpo9's journal).
- PedIntelligence.h isn't in any precompiled header, so a move inside the class costs no symbol: every count-fragile
  key keeps its number, and no other object's copies change (seq2 diff: one row fixed, none new).

**Decided:** the body moves to the place the original's copy run gives, untagged, with a comment saying where libGTASA
has it and which copies place it, as the header's other fitted members (IsPedStuckInAir, IncrementAngerAtPlayer) are
(original layout as evidence, 2026-11-28).

**Next:** the other 89 copies are in #4475's census (cen11).
