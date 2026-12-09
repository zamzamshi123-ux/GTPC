# 2026-11-15: the five blocked header-inline copies, paid for with DWARF-backed room (hdrcopy)

**Done:** worklist-10 item 3. All five copies that #2556 (solo95) left in asm match, and every count-fragile function
(518500, 51a740, 51b120, 55a780, 5bd830, 52fe10, 5f8180, 49b6a0, 4c2610, 6f8170) still does, with no pad:

| copy | form | header cost | paid for with |
|---|---|---|---|
| 685720 `CWeaponInfo::GetStealthAnimGroup` | Android's in-class body (WeaponInfo.h); TaskPlayer.cpp's stealth path calls it as Android's does | +3, all eight units | `CAnimBlendAssociation::IsMovement` (ours, no callers, not in the DWARF): -3 |
| 61c170 `CWeaponInfo::GetAnim2FireTime` | DWARF declaration, inline body in TaskAttack.cpp (FAKEMATCH #2103); CTaskSimpleThrowProjectile::ProcessPed reads the second set's time through it | +1, all eight | `IsFacial` (ours) dropped, BlendAnimation tests `IsFlagSet(ABA_FLAG_FACIAL)` as Android: -3 in all eight; CMessages's DWARF enum `MAX_NUM_BRIEF_MESSAGES = 8`: +2 in Camera, Init_overlay and ControllerConfig only |
| 61c1e0 `CTaskSimpleFight::GetBaseAttackRange` | DWARF declaration, inline body in TaskAttack.cpp (FAKEMATCH #2103); CalculateSearchPositionAndRanges's unarmed range | +1 in Camera, Init_overlay, EventHandler, PedGroup | (same set) |
| 5329f0 `CWorld::GetMovingEntityPtrList` | DWARF declaration, inline body in Entity.cpp (FAKEMATCH #2103); Entity.cpp's four moving-list uses | +1 in all but ControllerConfig | (same set) |
| 6672f0 `CVector2D::operator=(const CVector &)` | Android's in-class body (Vector2D.h); CTaskSimpleGoToPoint::ProcessPed's `vDir = vDiff` | +4, all eight | `IsPartial` (ours) dropped, its 15 callers on `IsFlagSet(ABA_FLAG_ISPARTIAL)` as Android (no code change): -3; copped.h's alignment-only `_pad79e`: -1 in Camera, PedGroup, train |

**Learned:**
- The reserve getters (#2109, r1157) are now all spent in CAnimBlendAssociation. Each was -3 in every count-fragile unit
  and needed no code change: Android's `IsFlagSet(...)` compiles the same as the bit-field getter in every caller.
- What decided each set was PedGroup.cpp: everything ahead of TaskBasic.h:691 has to cancel exactly, and the only negative
  room it sees is the reserve getters and copped.h's pads. ControllerConfig.cpp reads none of World.h, TaskAttack.h or
  copped.h, so the 61c170 set left it 2 short (-3 + 1): CMessages's enum is the DWARF-backed +2 that reaches only
  Camera, Init_overlay and ControllerConfig (messages.h's unit set).
- The first try (the four declarations with IsMovement and copped.h's `_pad7c1`) failed Camera.cpp's 518500, though
  its count after TaskAttack.h was main's: the symbols between copped.h and TaskAttack.h were one low there.
- 6672f0 had no evidence of a use: the only inlined `operator=(const CVector &)` in libGTASA is in Pad.cpp. Written as
  one assignment in TaskGoTo.cpp, ProcessPed still matches and TaskGoTo.obj is the only object that emits it.

**Windows** (N forward declarations after WeaponInfo.h:254, every fragile unit, serial; N = 44-63 read as N - 64):

| unit (functions) | before (main 8f0eafa3d) | after |
|---|---|---|
| Camera.cpp (518500, 51a740, 51b120) | 0..+9, +11 | -1..+8 |
| Stats.cpp (55a780) | -19, -16..-15, -13..-11, -8..-3, -1..0, +2, +4..+5, +8..+10, +12, +18..+19 | same |
| Init_overlay.cpp (5bd830) | -20..+5, +7 | -20..+2, +4, +20 |
| ControllerConfig.cpp (52fe10) | -20..-17, -12..-11, -6..-4, 0..+18 | -20..-18, -13..-12, -7..-5, -1..+17, +20 |
| PedGroup.cpp (5f8180) | 0 only | 0 only |
| shopping.cpp (49b6a0) | -20..0, +3..+20 | same |
| EventHandler.cpp (4c2610) | -11..+20 | -12..+20 |
| train.cpp (6f8170) | -20..-14, -12..+20 | same |

The sweep covers -20..+20. Camera.cpp now has 1 symbol of room down and 8 up, where main had 0 down and 9 up.
Init_overlay.cpp has 2 up (main had 5), and ControllerConfig.cpp has 1 down (main had none near 0).

**Room left:** copped.h's `_pad7c1` (Camera, PedGroup, train, -1), CMessages's `MAX_NUM_BIG_MESSAGES = 4` (+2 in Camera,
Init_overlay, ControllerConfig), WeaponInfo.h's ours-only `GetCanAim`, `GetAimWithArm`, `GetHeavy` (callers in Camera,
TaskPlayer, PlayerPed, TaskJumpFall; untested). Helpers in `~/.cache/gtasa-pc/helpers/hdrcopy/`: `sweephdr.py` (pads at
a header line, every fragile unit, serial), `ild.sh`/`delta.py` (il-dump shift histograms per unit), `dwnames.py`
(DWARF names declared per header), `dwmissing.py`, `oursonly.py`.
