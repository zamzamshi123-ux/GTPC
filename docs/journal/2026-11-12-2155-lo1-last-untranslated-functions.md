# 2026-11-12: lo1, the last untranslated functions (first pass)

**Done:** listed the `functions.csv` rows outside `Libraries/` that no `config/matched` file has, that aren't in
`config/rewritten.csv` and aren't `eh_*` or `nullsub_*`: 338 (16.6 KB). Skipped Camera.cpp, the d3d9 driver, the static
initialisers (#2072 rekeys them), SalihOPP's eight carai.cpp functions, the audio units and everything zsrv's asm0-asm2
agents claimed while this ran. Took the 403de0-424200 copies and a set of real functions. Matched 25:

- Collision.cpp's run (411580-411e10) and its own code: `CMatrix::GetUp() const` (411a70, between `CMatrix()` and
  `operator*=`, as in the object), the two `GetHeadPtr`s and `CRepeatSector::GetOverlapVehiclePtrList` (411da0-411dc0,
  ahead of `GetOverlapPedPtrList`), `CColPoint::GetPosition` (411b70, among the `CColPoint` setters), `CColSphere()`
  (417f10, just before its user `SphereCastVsSphere`) and `CColBox()` (4119c0, the one name left). `CSphere()` and
  `CBox()` are ColModel.cpp's first. `CCollisionData::GetNoOfSpheres` (411af0) once it returns `int32` as Android's does:
  ours returned `int16`, which gave `mov ax`.
- ColStore.cpp's `CBaseModelInfo::DoesItOwnTheColModel` (410320), with `? true : false` (symptom 2026-11-12-0907).
- carctrl.cpp's run before Camera.cpp's 420c40: `asinf`, `atanf`, `atan2f` (4207a0-4207c0), `CMaths::ATan`, `ATan2`
  and `Max` (4207e0-420800; alias rows already sent `Max` to 420800), both `SetEmpty`/`IsEmpty` pairs (CNodeAddress's
  ahead of its operators, CLinkAddress's ahead of its), `GetBoundBoxMin` (420890, before `GetBoundBoxMax`), `CMatrix::GetUp`
  (420880: carai.cpp's run has no free slot with its bytes, so carai's copy wasn't the kept one) and
  `CModelInfo::GetColModel(int)` (424200).
- `CCarAI::MellowOutChaseSpeedBoat` (41cb70, Android's, already declared and aliased).
- PostEffects.cpp: `CPostEffects::SpeedFXManualSpeedForThisFrame` (700be0), out of line on PC and clamping to [0, 1],
  and `cbrSetDayNightBalanceParam` (700c80): with Android's `cbrGet`/`cbrSetDayNightBalanceParam` in the two FilterFX
  day/night functions, PostEffects.cpp emits the copy, and they still match.

**Learned:** 49caaf (stuntjump.cpp) is the CStuntJump pool's deleting destructor one byte late: the slot starts with the
moved `Init`'s junk byte (symptom 2026-11-12-2155). 407050 is `CFileMgr::GetDVDLayer1Start()`, inline, read by
`GetCdImageOffset` (it follows `IsDVDDualLayer`'s copy at 407040, and would explain how streaming.cpp reads the private
`ms_layerStart`), but declaring it flips Stats.cpp's pad (`FindCriminalRatingString`, 3 bytes), so it goes in a pull
request of its own.

**Left, with why:**

- 403de0 (reads a C runtime datum after `bad_alloc`'s RTTI name), 404320 (`return 0x100`), 410300 (`return 0xFF`),
  4102f0/410330 (getters ColStore.cpp doesn't use in Android's form), 411e10 (a constructor zeroing +328h), 4082f0 (no
  file in streaming.cpp's run emits `GetColModel`/`GetBoundingBox`): no name.
- 404a10: `CRect()`'s bytes in IplStore.cpp's run. ColAccel.cpp has `CRect()`, `IplDef()` and `CColDefAccelItem()` with
  those bytes for two slots, so one of the three is earlier, but nothing in IplStore.cpp's compiled code emits `CRect()`.
- 40ef90 and 411580: `short * (1/128)` and `float * 128` helpers for PC's compressed collision vectors; Android has no
  such inlines, so no name.
- 420be0-420c30: Camera.cpp's copies (after its `CDraw` ones), Camera.cpp is held.
- 70f890: `CVector::FromCross`, already known to move PlayLoadedDialogue's registers when declared (StencilShadows.cpp's
  comment); 70f990: no name.
- 6e52d0: WaterLevel.cpp's `CRenPar::InterpolateAll` (#287's).
- 7467d0/746800 (osw.cpp): SecuROM's marker code, inline asm storing code labels and calling `GetCurrentThread` with
  magic values in eax/ecx, not C. 747130-747170: unreferenced helpers with no name.
- 807c10/807c2b (babinfrm.cpp): the linker's delay-load thunk and import thunk for `Direct3DCreate9`.
- 4cd820: d3d9texdic.c's `_rwD3D9NativeTextureRead`, not WeaponModelInfo.cpp's, 1472 bytes with no source to start from.

**Next:** `functions.csv` units: 4119c0-411e10 and 417f10 are Collision.cpp's, 410320 ColStore.cpp's, 4207a0-420910,
4209b0/4209c0, 420880/420890 and 424200 carctrl.cpp's, 700be0/700c80 PostEffects.cpp's, 407050 streaming.cpp's, 4cd820
d3d9texdic.c's, 6e52d0 WaterLevel.cpp's, 807c10/807c2b the linker's, and 49caaf should be 49cab0 (96 bytes).
