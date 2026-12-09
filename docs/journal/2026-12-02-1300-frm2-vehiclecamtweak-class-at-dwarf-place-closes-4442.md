# 2026-12-02: ~CVehicleCamTweak back in its class, with the class where libGTASA's DWARF declares it (closes #4442)

**Done:** FAKEMATCH #4442 goes. `CCamera::CVehicleCamTweak::~CVehicleCamTweak() {}` is back in the nested class, and
the nested class, with CCamera's vehicle-tweak data, is declared where libGTASA's DWARF has it: after CCamera's
in-class GetGaitSway and GetBlurType, right ahead of InitCameraVehicleTweaks. Camera.obj's copy of the destructor
still comes after theirs (509800), as in the original's run, with the same bytes everywhere.

**Evidence (libGTASA's armv7 DWARF, CCamera in Camera.cpp's unit):**
- The nested class is at camera.h:1034 (its ctor :1041, dtor :1042, Reset :1043, Set :1044), and m_VehicleTweaks is
  at :1047, with m_bInitedVehicleCamTweaks..m_VehicleTweakLastModelId at :1048-1052. InitCameraVehicleTweaks and
  ApplyVehicleCameraTweaks follow at :1053-1054.
- CCamera's in-class GetGaitSway is at :758 and GetBlurType at :764, so both come before the nested class. libGTASA's
  CCamera mixes its data members in among its functions; ours declared every data member first, which put the nested
  class (it has to precede m_VehicleTweaks) ahead of all CCamera's functions.
- The FOV lock-on data (m_TimeStartFOVLO..m_bInitLockOnCam) are at :1061-1067, after ImproveNearClip :1057 and ahead of
  CameraRunFOVLockOnLerp :1069. They move with the tweak data, so the member order (and CCamera's layout) is unchanged.
- ~CVehicleCamTweak :1042 is user-declared (no DW_AT_artificial). It has no code anywhere in libGTASA (no D1/D2 DIE on
  armv7 or arm64), so the DWARF says nothing about where its body is; the class's place is what decides the copy.
- The constructor's abstract instance (in class: no decl_line of its own) inlines Reset (call_line 1041), so the ctor
  still waits a pass as before.

**Why it places it:** cl 13 writes in-class bodies in their class's text order. With the nested class after GetGaitSway
and GetBlurType, the destructor's copy follows theirs, as the original's 5097e0, 5097f0, 509800 run has it.

**Count:** the out-of-class definition was one symbol more than the in-class body (#4566). That symbol was paid by
taking out CCam::PrintMode's declaration (the DWARF's, Camera.h:297-306). With the body back in the class, the
declaration comes back too, so every count window stays main's. Without it, Camera.obj's Process_DW_HeliChaseCam
differs (a scratch compile).

**Measured** (main 86f655aaa, both runs in `.wt/frm2`):
- build.py `matches` 23343eaae1b8ec10 twice, and the normal exe matches.
- LINK 7: copies out of order 7 in 3 objects = main's; own 0; objects at the original's address 880/883 = main's; pairreg
  fixed 0, regressed 0; newsyms 12,875 non-.text symbols, none new, lost or moved.
- The `--link-only --link7` image: 206 bytes differ, the same as main's. Strict: 20,215 exact, 0 SUSPECT.
- try-func --all: 0 failed. `--nonmatching` builds. check-relocation and data-coverage (0x0 of 0xc3) as main's.
- objcmp: 270 readers of Camera.h differ only in debug/symbol-table bytes; 18 differ in the order of copies LINK
  throws away (CVector's, CMaths', and Reset/Set two places later in script13.obj, still at 479cd0/479cf0). Camera.obj:
  420 of 420 functions keep their bytes and relocations.
- `.bss`: 0 of 1,036 objects differ. cwprobe --full: joint rooms as main's. `count-windows --check` passes;
  config/count-windows.csv is unchanged.
