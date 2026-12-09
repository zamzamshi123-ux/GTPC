# 2026-11-16: the held DWARF declarations and two destructor stubs land, balanced (asm16)

**Done.** From 347f0d4f8:
- 4abc90 is `~CPedDamageResponse() {}` (libGTASA's user destructor at Events.h:619) and 6d0a00 `~CAutoPilot() {}`
  (Android's autopilot.h:235, DWARF AutoPilot.h:243), both accepted. 6d0a00 isn't CVehicleAnimGroupData's or
  CVehicleAnimGroup's destructor: both are user-declared in Vehicle.cpp's CU too, but Vehicle.cpp has no object of
  either (only static calls), while CVehicle's AutoPilot member is destroyed just before its audio entity, whose
  destructor copy follows at 6d0a10.
- AnimBlendAssociation.h: the 13 DWARF declarations still missing (static association's ClearFlag, GetFlags, SetFlags,
  GetSequence, GetNumNodes; association's CheckValidity, GetFlags, GetNumNodes, SetAnimId, SetAnimGrp,
  GetCallbackFunction, HasNoFinishCallback, GetCallBackDataPtr), body-less as the DWARF has them.
- hud.h's `sFilename` (DWARF hud.h:10), used by Init_overlay.cpp's WeaponFilenames (Android's form) and Radar.cpp, whose
  own copy goes.
- Placeable.h: the DWARF's GetReverseHeading (CSimpleTransform and CPlaceable), CPlaceable::SetPitch and CMatrixLinkList's
  GetFirstInList1/GetFirstInList2/GetLastInList2, body-less: +7 in every fragile unit, which takes Camera.cpp's TheText
  into the range where ProcessArrestCamOne has room.
- conversations.h's P2PSTATE_* and onsctime.h's COUNTER_DISPLAY_* (Android's, hdrcombo's spare ones): +9 for
  LoadHandlingData only.
- Camera.cpp: #2103's top-of-file block and the ZOOM_*/Zm* arrays go ahead of gHCM in Android's order, as the original has
  them; that block's FAKEMATCH comment goes, and the HELI_CAM_* constants, still by Process_DW_HeliChaseCam, carry the
  #2103 tag instead.
- PedGroup.cpp's tagged pad (#2719) goes from 52 to 15 declarations: the headers now bring 49 more symbols ahead of
  CTaskComplexSequence's constructor.

Solo86's other held item, CCam's bump statics, and ControllerConfig's win.h had already landed.

**Windows** (`/FI` sweep, shifts 0-63, mod 64; main is 347f0d4f8):

| function | main | after |
|---|---|---|
| Camera 518500 | -32..-10, -8, 0..+3, +6..+31 | -2..+14, +16, +23 |
| Camera 51a740 | -16..-14, -9..+3, +6..+13 | -32..-27, -13..-11, -6..+6, +30..+31 |
| Camera 51b120 | -32..+5, +27..+31 | -13..+29 |
| Stats 55a780 | ..., -6, 0..+1, +8..+11, ... | ..., -7..-5, -2..+3, +5..+6, ... |
| Init_overlay 5bd830 | -32, -16..+30 | -32..-23, -21, -7..+31 |
| ControllerConfig 52fe10 | -16..+2, odd +5..+17, +19..+31 | -6..+6, +11..+12, ... |
| PedGroup 5f8180 | 0 only | 0 only |
| shopping 49b6a0 | -32..-10, -7..+31 | -32..+23, +26..+31 |
| EventHandler 4c2610 | -30..+24 | -32..-13, -3..+31 |
| train 6f8170 | -32..-30, -28..+31 | -32..-3, -1..+31 |
| carctrl 430050 | -32..+9, +12..+26, +28..+31 | -32..-14, -10..+4, +9..+31 |
| carctrl 4341c0, 435830 | all | all |

**Learned** (symptom 2026-11-16-0347): ProcessArrestCamOne's "BUSTED" window is narrow (59-62, 0) with TheText at 41
and wide with TheText at 45-62, so a uniform header shift paid for the Camera side, and the original's top-of-file
order set gHCM.

**Next.** EventHandler (-3) and train (-1) have the least room below, carctrl 430050 the least above (+4). The
HELI_CAM_* constants could go to the top too if 14 symbols ahead of gHCM can be paid for elsewhere (gHCM 27 needs it
at 7-19). Helpers: scratchpad/asm16/sweep.py (uniform `/FI` map), possweep.py (pads at a line), keys.py (il-dump of
every fragile function and the per-symbol deltas between two trees).
