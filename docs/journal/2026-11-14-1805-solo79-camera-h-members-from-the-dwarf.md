# 2026-11-14: Camera.h's members as the original's DWARF declares them; Camera.cpp's last pad goes (solo79)

For #2103 (Camera.cpp's 30 `CameraPadN` ahead of `gHCM`, for `CCam::Process_DW_HeliChaseCam`, 51a740) after solo78
measured our Camera.h ~134 member symbols short of the original's (#2497).

**Read:** the Camera.cpp compile unit of libGTASA.so (`llvm-dwarfdump --debug-info=0x009154f2`): Camera.h declares,
in this order, anonymous enums (48-66), `CarZoomLevel` (61), `CCamPathSplines` (69), `CCam` (96, its modes enum at 101
and `PED_MAX_ZOOM_IN`/`OUT` at 170/171), `CQueuedMode` (430), `CCamera` (448-1077), the collision-settings enum (1146),
`SCamColVars` (1181) and `CHandShaker` (1217). Against ours: CCamera's 20 missing data members are exactly the
`_padNN` arrays PC still had (each fits its gap; the FOV lock-on block fills `_padd58`, 0x1e of its 0x20 bytes), plus
seven pads that were only alignment; 27 CCam and 27 CCamera methods were missing (none of them is a named PC function,
so they're declarations only); the enum was split between Camera.h and Camera.cpp, and `SCamColVars` and `CHandShaker`
were in Camera.cpp. Mobile only: `SetToSphereMap` and `m_sphereMapRadius` (PC's `m_bResetOldMatrix` at 0x971 is followed
by `m_cameraMatrix` at 0x974), and `ResetKeyboardStatics` (PC's Init sets Rotating at 0xb).

**Done, measured one step at a time** (full build, and `tools/il-dump.py` for gHCM):
- A, CCamera's pads as the DWARF's fields, the alignment pads dropped: gHCM +1; only PedGroup's pad (#1602) flips.
- B, the method declarations: +133. EventHandler's 4c27d4 and ControllerConfig's `GetControllerSettingTextKeyBoard`
  (52fe10) flip.
- C, the whole enum, `SCamColVars` and `CHandShaker` in Camera.h after CCamera: +31; 4c27d4 and 52fe10 match again,
  Stats' `ConstructStatLine` (55a780) flips. The pad's window was 44-46 and 51-63, with gHCM one past its window at none.
- E, CCam's `_pad0e` dropped (the DWARF has nothing between Mode and m_uiFinishTime; 0x0e is alignment): -1. All three
  Camera functions match with no pad (window 0, 45-47, 52-63), ConstructStatLine matches, and only PedGroup's pad flips
  (9 bytes at 5f8467). The pad is gone.
- D, not kept: lifting CCam's three bump statics out of `#ifdef NONMATCHING` and adding `PED_MAX_ZOOM_IN`/`OUT` (+9)
  takes `gHandShaker` to 8 mod 64, where `Process_DW_CamManCam` (51b120) is off by 109 bytes at every pad count (it
  needs 21-63), and ProcessArrestCamOne by 5 at most.

**Learned:** gHCM now sits at 19, the top of the 7-19 it needs, and gHandShaker at 62 of 21-63: Camera.cpp has no
room for one more symbol ahead of gHCM, and D's nine DWARF-shown symbols can only come in with gHandShaker's `extern`
moved too. The /DNONMATCHING result (all three match with no pad) still says the drafts' bodies are the rest.

**On top of #2498** (asmonly's inline-copy accessors, open at the time; merged locally and not pushed): its inline
`GetOldMatrix` replaces this change's declaration of it, and the pad's window becomes 34-39 (with none, HeliChaseCam is
off by 4 bytes and ProcessArrestCamOne by 5). With 36 the whole build matches, PedGroup's pad included at #2498's count.
So the pad comes back once #2498 is in: the header symbols it adds are more than this change's last one of room.

**Next:** PedGroup's pad needs 26 (one fewer) on this tree. D waits for a reason to place gHandShaker elsewhere.
