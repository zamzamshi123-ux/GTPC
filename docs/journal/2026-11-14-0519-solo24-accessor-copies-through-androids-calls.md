# 2026-11-14: solo24, accessor-shaped copies through Android's calls

Follows [solo21's list](2026-11-14-0444-solo21-getshoploaded-and-the-accessor-copies-left.md) of about 100 still-asm
copies, each filed under the file whose run it sits in. For each, the bytes gave the member (and the class by the
offset and the neighbouring copies), then Android's header gave the accessor and Android's .cpp the call our text writes
out. A diff of the calls (after `.`, `->`, `::`) in Android's .cpp against ours found most of the candidates.

**Done (3):**
- Shadows.cpp: 706c30 and 706c50 are `CColTrianglePlane::GetNormalX`/`GetNormalY` (`movsx` of the normal's x or y, times
  1/4096). Android's ColTriangle.h has both and `CastShadowEntityXYZ` calls all three where ours decompressed the
  members itself; the two accessors went into ColTriangle.h with the normal's PC body (`DecompressNormalFloat`, like
  `GetNormalZ`), and the three lines are Android's.
- VehicleModelInfo.cpp: 4c73a0 (`mov eax, [ecx+1Ch]`) is `GetClump()`, which Android's `ReduceMaterialsInVehicle`
  calls where ours cast `m_pRwObject`. Our header has a `CVehicleModelInfo::GetClump` of its own (Android has only
  `CClumpModelInfo`'s), so the copy is accepted under that name; the bytes are the same either way.

**Left, with the reason:**
- 4893b0 (script6.cpp, `[ecx+25h] = arg`) is `CCamera::SetIgnoreFadingForMusic`, which Android's
  `COMMAND_SET_MUSIC_DOES_FADE` calls. Adding it to Camera.h flips `CCam::Process_1stPerson` (517ea0, 21 bytes), which
  has no pad, wherever in the class it goes ([symptom](../symptoms/2026-11-14-0519-one-more-camera-h-declaration-flips-process-1stperson.md)).
  Backed out.
- 6f2c30 (cargen.cpp, `rot = ftol(arg * 256/2pi)`) is `CCarGenerator::SetRot` without Android's `while (Radians < 0)`
  loop. Android's `Setup` calls `SetRot(myRot * (PI / 180.0f))`; the float product of the two constants, PI/180 times
  256/(2 PI), is exactly 0.71111107 (3f360b60), the value our `Setup` writes by hand with a comment saying it's a bit
  under 256/360. So the original's `Setup` most likely called the loop-less `SetRot`. Not compiled: cargen.cpp (#62) is
  on zyqvolt's list.
- No call in Android's text, though the accessor is Android's: 61c170 `CWeaponInfo::GetAnim2FireTime` (`fld [ecx+54h]`,
  declared with no body), 61c1e0 most likely `CTaskSimpleFight::GetBaseAttackRange` (`m_aComboData[0].fGroupRange`,
  declared with no body), 492c80 `CWeaponInfo::IsThrowWeapon` (bit 8 of the flags, `WEAPONINFO_THROW`; Android's
  script9.cpp tests `m_nFlags & WEAPONINFO_THROW`), 54e8c0 `CMatrixLink::GetNext` (Android's comment: never used) and
  54e8d0 (`&m_lastLink1`, which Android's `GetNumUsed1` takes directly), 588800 `CWeaponInfo::IsWeaponAGift` (types
  10-15; Android's hud.cpp has no ammo-drawing text).
- Android's text uses the member where PC has a copy: 447010 (`&m_upgrades`, garages.cpp), 4a13a0
  (`&TheCamera.m_cameraMatrixOld`, fxEmitter.cpp).
- PC-only code, no Android name: 4073c0, 4073e0 (CReplay), 45b0d0 (replay.cpp), 5327c0/5327d0 (thunks to `nvc` and
  `sub_5d72c0`), 4d7880-4d83b0 (DirectSound hardware), 4dfb10/4dfb20 (the bank loader's constructor and destructor:
  definitions, not copies, and AEAudioHardwarePC.cpp's matched `Initialise` and `??_G` depend on how they're declared),
  osw.cpp's, 72e730/72e750 (`(HeapBlockDesc *)p - 1`, no Android accessor), 72f380, 619020 (`&ms_Slots[i]`; Android's
  `GetSlot` returns the value), 618cf0 (a second `ms_SlotSaveDate[i]` getter).
- Not identifiable from the bytes: the `mov eax, ecx`, `xor eax, eax`, `mov al, 1` and constant-returning slots, the
  float-constant getters (4b8760, 538b20, 6096f0), 55f450, 4c73b0 (`[ecx+78h] = 0`, the shape of
  `CLinkedUpgradeList()`, but the original has no initialiser for `ms_linkedUpgrades` in VehicleModelInfo.cpp's set),
  404320/410300 (256 and 255), 404a10, 411e10, 470090, 52d1b0, 53fb60, 541320, 588830, 5b2ab0 (`CColAccelItem()`, but
  PC's `startCache` has no `new CColAccelItem[]`), 6672f0, 744dc0, 706c20, 4a1390, 4e7f60/4e7f70, 4eef40 (CAESound's
  0x18 is `GetEmittedVolume`, already matched at 4d9fa0), 40ef90/411580 (collision-float (de)compression, which Android
  doesn't have).
- Skipped as held: Camera.cpp's (solo15), TaskJumpFall.cpp's 677ef0 (#261), TaskPlayer.cpp's 685720, Automobile.cpp's
  6a0590 and Vehicle.cpp's 6d0a80 (zsrv), carctrl.cpp's 421120 (#27, and its draft doesn't compile on its own).

**Next:** 4893b0 once `Process_1stPerson` has a pad or a source-level reason for its numbering; 6f2c30 by whoever holds
cargen.cpp, with `SetRot`'s loop gone and Android's `Setup` call.
