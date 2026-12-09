# 2026-11-14: solo15, seven Camera.cpp copies from Android's accessors (pads flip)

**Done:** Camera.cpp now calls the accessor where Android's source does and ours wrote the member out. Each call gives
Camera.obj the copy, which matches:
- 5097f0 `CCamera::GetBlurType` (new in Camera.h, Android's): `DrawBordersForWideScreen` and `CCamera::Process`.
- 5098d0 `CWeapon::GetFirstPersonWeaponMode` (already in Weapon.h): `CCam::GetWeaponFirstPersonOn`.
- 5098f0 `CPed::GetCurrentHeading` (already in Ped.h): `Process_FollowPed_SA`'s heading difference.
- 509990 `CInterestingEvents::SetActive` (new in PedIntelligence.h, Android's): `CIdleCam::IdleCamGeneralProcess` and
  `CIdleCam::Process`.
- 5099b0 `CRenderer::GetLodDistanceScale` (new in Renderer.h, Android's): `CCamera::Process`.
- 5099e0 `CPostEffects::SpeedFXDisableForThisFrame` (new in PostEffects.h, Android's): `CCam::Process`.
- 50e400 `CSimpleTransform::GetUp` (new in Placeable.h, Android's): `CPlaceable::GetUp` returns `m_transform.GetUp()`
  ([symptom](../symptoms/2026-11-14-0323-a-copy-just-before-an-inlines-copy-is-its-callee.md)).

None of these is a FAKEMATCH: each is Android's text. The copies were accepted against a matching build of main made
before the changes, and each compared `matches`.

**Pads:** the full build then differs from the original only in four padded functions: `ProcessArrestCamOne` (518500,
#2205, 9 bytes, from the Placeable.h change), `Process_DW_HeliChaseCam` (51a740, #2103, 4 bytes), Stats.cpp's #1259
(55a780, 3 bytes) and PedGroup.cpp's #1602 (5f8180, 9 bytes). Process_DW_CamManCam doesn't flip. The pads are left for
the maintainer.

**Left in asm:** 509860 `GetPedWalk`, 509870 `GetAmountWheelMoved` and 509880/509890 `CPad::Disable/EnableControlsCamera`
(only the CamControl and Process_M16_1stPerson drafts use them); 5098e0 (no Android name); 509a10/509a20 (`ret`, one
likely `~CIdleCam`); the sixteen nullsubs at 50e290-50e3d0.
