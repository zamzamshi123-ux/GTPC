# 2026-11-30: Ped.cpp on the maths `.pch`, and every list tried on the other objects with copies out of order (#4475)

**Done:** Ped.obj's one copy out of order, CVector2D::operator+= (5de710), is in place with Ped.cpp moved from
precompiled.h to MATHS_PCH_UNITS, with no change to its text (standing approval (2): better, `.bss` the same, count
windows intact). Under the maths header the unit parses ColModel.h and Entity.h itself and Vector2D.h's copy comes
ahead of CBoundingBox::SetBoundBoxMinZ (5de730), as the original's run has it. The mfirst header gives the same
result (Ped 1 -> 0, same image bytes); the maths one is the smaller list. Measured on main 33ae8e073 (with #4567):

| | main | this |
|-|-|-|
| build | `matches` | `matches` (normal exe too) |
| copies out of order (seq2) | 77 in 20 objects | **76** in 19 (1 fixed, 0 new) |
| own functions out of place | 0 | 0 |
| LINK 7 image (`--link-only --link7`) | 5,792 bytes differ | **5,723** |
| `.bss` (bssdump) | | 0 of 473 objects differ |

**The sweep.** Each object with copies out of order, compiled alone under each list (none = precompiled.h, then
NO_PCH, EMPTY, MATHS, TLATE, PLACEABLE, SHORT, MFIRST, VTIMER, ANIM) and scored as seq2 does. Best per unit
(copies out / own out), its current list marked:

| unit | current | best | note |
|-|-|-|-|
| Ped | 1 (precompiled.h) | **0** (MATHS, MFIRST) | this PR |
| script10, script12 | 1, 1 (SHORT, before #4567) | **0** (MATHS; MFIRST) | #4567, merged |
| script | 4 (SHORT) | 4 (ANIM ties) | EnableControlsScript; nullsub_238's three |
| IplStore | 2 (PLACEABLE) | 2 (MATHS ties) | |
| Collision | 1 (MATHS) | 1 | |
| carai | 2 (TLATE) | 2 (SHORT, MFIRST, ANIM tie) | NO_PCH/EMPTY/MATHS/PLACEABLE send 6 own out |
| entryexits | 7 (precompiled.h) | 1 with 1 own out (MATHS, PLACEABLE) | an own function out: not taken |
| pathfind | 3 | 3 | |
| phones | 4 | 4 | stubs |
| pickups, script11 | 1, 1 | 1 | |
| replay | 3 (SHORT) | 3 | |
| shopping, Building, MemoryMgr, CBDN, AEDataStream | 1, 1, 3, 2, 2 | same everywhere | not precompiled-header order |
| Entity, Frontend | 1, 1 (VTIMER) | 1 | |
| streaming | 36 | 36 | stub runs |

Also tried, nothing landed:
- script.cpp's Pad.h include at each of the first 105 lines: EnableControlsScript stays out everywhere (fpa's empty
  window).
- MemoryMgr's CStack<int, 16> copies (72f5d0-72f600) with an explicit instantiation (whole class, or the three
  members) ahead of the CMemoryHeap inlines: no change. Template members come out after every inline of the unit
  whatever the instantiation's place.
