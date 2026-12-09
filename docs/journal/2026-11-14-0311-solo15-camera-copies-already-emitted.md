# 2026-11-14: solo15, three Camera.cpp copies Camera.obj already emitted

**Done:** accepted from Camera.cpp, with no source change (so no symbol numbers move), as #2318 did:
- 5097e0 `CCamera::GetGaitSway`
- 509820 `CPad::RightShoulder2JustDown`
- 509a00 `CTaskComplexProstituteSolicit::IsInSexCamMode`

`config/functions.csv`: the rows 509860-509a20 that were filed under Pad.cpp are Camera.cpp's (except 509840, 509940 and
509950, which other files' copies already fill), as solo8 found.

**Identified, still asm** (each needs a use Camera.obj doesn't have yet; the next PR gives the natural ones):
- 5097f0 `CCamera::GetBlurType`, 5098d0 `CWeapon::GetFirstPersonWeaponMode`, 5098f0 `CPed::GetCurrentHeading`,
  509990 `CInterestingEvents::SetActive`, 5099b0 `CRenderer::GetLodDistanceScale`,
  5099e0 `CPostEffects::SpeedFXDisableForThisFrame`, 50e400 `CSimpleTransform::GetUp`: Android's accessors, where our
  Camera.cpp writes the member out.
- 509860 `CPad::GetPedWalk`, 509870 `CPad::GetAmountWheelMoved`, 509880/509890 `CPad::DisableControlsCamera`/
  `EnableControlsCamera`: only drafts use them (CamControl, Process_M16_1stPerson), so they stay in asm.
- 5098e0 (`return m_pEntLockOnTarget != NULL` on a CPed): Android has no such accessor, so no name.
- 509a10, 509a20 (`ret`): one is likely `~CIdleCam`, which Camera.obj emits, but nothing says which, so both stay.
- 50e290-50e3d0, the sixteen empty nullsubs: as cam1 found, nothing says which empty function each is.

**Next:** the accessor uses above, which change symbol numbers.
