# 2026-11-12: tinyV, CVehicle::DoSunGlare landed

**Done:** `CVehicle::DoSunGlare` (6dd6f0), whose draft from #2084 already matched, is accepted. Its declaration in
Vehicle.h and TimeCycle.h's include in Vehicle.cpp are out of `#ifdef NONMATCHING`. The coordinator's commit moves Camera.cpp's
CHandShaker block ahead of `CEntity::GetBoundRadius`, which leaves one symbol fewer ahead of `gHandShaker`, so
Process_DW_CamManCam (51b120) keeps matching with the new declaration.

**Pads re-tuned (`nsweep.py --others`):**
- PedGroup.cpp 5f8180: matches in one bucket only, N = 63 (one fewer), so the pad goes from 35 to 34.
- Init_overlay.cpp 5bd830 (LoadHandlingData): with the new declaration it matched at N = 1 and 8-63 but not at 0. The
  pad goes from 33 to 5 declarations (N = 36), the middle of the 8-63 window: 27 more or 28 fewer symbols still match.
- 51b120, 518500 (Camera.cpp), 55a780 (Stats) and 49b6a0 (shopping) match unchanged at N = 0.

**Checks:** full `build.py` ends in `matches`, `try-func --all` 0 failed, `build.py --nonmatching` links, and
`check-relocation.py` reports only the known 9 CRadar bytes (585fac, 587fd9, 587ffa).
