# 2026-11-14: solo88, line-diff over the other Peds, Vehicles, Control and Core files

**Done**
- Ran `tools/line-diff-fixup.py` over every `matching` function of 40 bytes or more in the Peds, Vehicles, Control and Core
  files solo82 and solo84 hadn't scanned (Camera.cpp and Placeable.cpp left out): 1,973 functions, 1,419 compiled, about 100
  with hunks of ours alone once mobile rewrites, spacing, folded lines, tagged sites and lines Android's own text gets
  wrong are dropped. Read all but those in held chunks: carctrl (#27), gangwars (#42), Automobile (#273), Trailer (#281)
  and cargen (#62, taken by mistake and released untouched, its finding left on the issue), and the pad files Stats.cpp,
  PedGroup.cpp and Init_overlay.cpp.
- Switched to the original's form (each matches alone, and the full build does):
  - `CCopPed::ClearCriminalsToKill` (5de070): the inlined `CTimer::GetTimeInMilliseconds()` the DWARF lists (657).
  - `CPlayerPed::UpdateCameraWeaponModes` (609830) and `GetWeaponRadiusOnScreen` (609cd0): `GetWeapon()->GetWeaponType()`,
    the inline at 2018/2020 and 2350, for `m_eWeaponType`.
  - `CVehicle::GetPlaneGunsRateOfFire` (6d40e0): `iMillisecs = (int32)(iMillisecs / fMultiplier); return iMillisecs;`
    (9302, 9303), Android's.
  - `CBike::DamageKnockOffRider` (6b5a10): `fImpulse * 800.0f / pVehicle->m_fMass` (690: `*` at 32, `/` at 41).
  - `CBike::PreRender` (6bd090) and `CBmx::PreRender` (6c0810): the wheel ratio's if/else, Android's (no Min inlined, the
    test on a line of its own), for `MIN(...)` in the expression; in Bmx also `matrix *= tempMat` (the inlined
    `CMatrix::operator*=` at 1098) and `tempMat.m_pRwMat` (1094's row at column 24, the member).
  - `CMonsterTruck::CMonsterTruck` (6c8d60): `m_vehicleType` before `bIsMonsterTruck`, Android's order (57).
  - `CCurves::CalcCurvePoint` (43c900): `Time = MAX(Time, 0.0f); Time = MIN(Time, 1.0f);` (331 and 332, one row each at
    the macro's column), for ternaries.
  - `FindSplinePathPositionVector` (5b2090): `bool UseConstantVelocity = VP2.x == VPrev.x && ...;` (197, Android's), for
    the flag set false and then true in an `if`.
  - `SurfaceInfos_c::GetAdhesiveLimit` (55eb50): `groupTypeA` before `groupTypeB` (979).
- Tagged:
  - #2515: `FindPlayerVehicle` (56e0d0). The rows (1516, 1518) are Android's nested `if (pPed) { if (!bInVehicle) return
    NULL; ...}`, which matches 56e0d0 itself, but the copies inlined later in player.cpp grow and the link fails.
  - #2514: `CRope::UpdateWeightInRope` (5561b0), the DWARF's three `DistBetweenLinks` (329, 347, 361); its note already
    said Android's form was off, without a tag.
  - #2524 (new, a CVector operator the DWARF inlines written out member by member): `CVehicle::DoSunGlare` (6dd6f0),
    `CenterCoors + Length * ToSunVector` (5696) is 1736 bytes off.

**Learned**
- A function can match alone in a form that breaks its inlined copies in the same file: the full build's link is the
  test, as solo82 found for Radar.cpp.
- The scan's `.tmp` folders hold about 4 MB per function; 3,000 of them filled the 32 GB /tmp on the way, so the scan
  now deletes them after each file.

**Left**
- `CGangWars::Update`'s `bIsPlayerOnAMission` if/else (#42 is zsrv's); the rows (281) are Android's assignment.
- `CCarGenerator::CheckIfWithinRangeOfAnyPlayers` (#62): the rows (705, 706) are Android's two early returns, off here.
- The rest are mobile changes (LOD and two-argument SetTexDictionary, bLoadingScene, the record and handling code), PC-only
  code (CReplay, printf, the PC pad), row scheduling on identical text, or `m_pMat` reads (Placeable.h is off limits).
