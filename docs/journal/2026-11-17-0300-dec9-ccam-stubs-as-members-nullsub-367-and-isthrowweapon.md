# 2026-11-17: CCam's stubs as members, nullsub_367 and IsThrowWeapon land together (dec9)

**Done.**
- CPed's `nullsub_367` (5e0190) is a CPed member (dec8's patch), still FAKEMATCH #2920 for its name.
- `CWeaponInfo::IsThrowWeapon` (492c80, matched in #2996 with its body in script9.cpp, FAKEMATCH #2994) is the in-class
  inline libGTASA's declaration (WeaponInfo.h:351, defined nowhere) implies, and script9.cpp's out-of-line body is
  gone: #2994 closes. On #2996's tree that's +2 more in every unit that includes WeaponInfo.h.
- Camera.cpp's sixteen stubs (50e290-50e3d0): fourteen are CCam members with their placeholder names, declared after
  `Process_DW_FishCam`; 50e3c0, the only `ret 0Ch` stub, is `CCam::ProcessBetaForCar`, the DWARF's only undefined
  three-argument CCam member; 50e330 (`ret 8`, three candidates) stays a free function. All under #2909.
- `CHeliCamSettings` and `gHCM` are where the DWARF has them (after the DW cinema cameras' globals, ahead of
  `WaveFunc`), no longer pinned ahead of every function: #2103's gHCM pin is gone.
- `PLAYERFIGHT_TREND_SMOOTHING_CONST`, `TiltTopSpeed`, `TiltSpeedStep` and `TiltOverShoot` are in Camera.cpp's top block
  at Android's place: PC's data has them, unused, between `PLAYERFIGHT_LEVEL_SMOOTHING_CONST` and `ZOOM_ONE_DISTANCE`.

**Learned** (symptom 2026-11-17-0300).
- dec8's 519810, 52f110 and 55a210 were build.py's file offsets read as addresses: the functions were 51a740, 52fe10 and
  55a780. 519810 matched at all 64 `TheCamera` buckets.
- 518500 follows `TheCamera`, which only Camera.h moves, so with a Camera.h count and a later header's count both
  changing, `TheCamera` sits at the shift less 3 and the other units' windows (ControllerConfig and Stats 61..2, PedGroup
  62..3) and 518500's can't all hold by count alone. The gHCM and Tilt moves give Camera.cpp the B and H shifts it
  needs.
- Windows on this tree (uniform `/FI` shifts, 0 the tree): Camera.cpp 48-50, 55-63, 0, 2, 3 (518500 fails at 1);
  ControllerConfig 54-63, 0-2 and others; Stats 61-63, 0-2 and others; PedGroup 62, 63, 0-3. Joint: -2, -1, 0, +2.
- Steps tried on the way: all sixteen stubs as placeholders (+66) with nullsub_367 alone matched the four units, so
  did +62 (fifteen) and +63; with IsThrowWeapon as well, +46 (the eleven at 50e290-50e330 alone, with the HELI_CAM
  constants in the top block) broke 52fe10, 55a780 and 5f8180, and +57 to +61 broke 518500 until the two Camera.cpp
  moves.

**Asked by the maintainer** (the ordering FAKEMATCHes): of those touching the four units, #2103's gHCM pin went;
its HELI_CAM_* constants in the top block put gHCM at 30, past 51a740's 7-19, so they stay. #973 swaps two
declarations (no count change), #2194 is in Pad.cpp only, and #2707's block went in #2990 (this is rebased on it). The others aren't in these units, and #2913's Pad stubs as members weren't measured.

**Next.** 50e330 and the 4-argument stubs' names are still unknown; any accept above gHCM in Camera.cpp now moves it
(window 7-19, at 16), so recheck 51a740 after one.
