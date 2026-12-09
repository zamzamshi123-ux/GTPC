# 2026-11-14: solo84, the rest of solo82's line-diff hunks

**Done**
- Re-ran `tools/line-diff-fixup.py` on main over the 105 functions solo82's scan left with hunks of ours alone (#2507), and
  read the 75 it hadn't, against Android's text, the original's rows (`tools/lines.py --cols`) and its locals.
- Switched to the original's form (each matches alone, and the full build does):
  - `CHeli::ProcessControl` (6c7050): the three `a = b = GetTimeInMilliseconds()` as two lines, the 41-character member
    first (Heli.cpp:321:47, 322:24; one inlined call).
  - `CPlane::BlowUpCar` (6cccf0): `m_fxActive = false` right after `bEngineOn` (the rows' columns, all depth 1 plus 4,
    read 2421 bEngineOn, 2422 m_fxActive, 2423 OverrideLights, 2425 bSirenOrAlarm, 2426 bTaxiLight).
  - `CPlane::DoPlaneGenerationAndRemoval` (6cd2f0): Android's two stores for the chained one (2210:33, 2211:48).
  - `CBoat::Render` (6f0210): the indices before the RGBA calls (583-588 then 591-594), Android's order.
  - `CBoat::IsVertexAffectedByWake` (6f0f50) and `CBoat::PreRender` (6f1180): `MIN(1.0f, ...)` for `CMaths::Min(1.0f, ...)`:
    the original's rows are at the macro's column (1683:18) and the DWARF has no inlined Min. Android's `MIN(x, 1.0f)` is
    18 and 82 bytes off; the macro hides the order, so ours stays (1.0f, x).
  - `CWeapon::FindNearestTargetEntityWithScreenCoors` (73e240): `(ScreenX + 1.0f) * 0.5f * RsGlobal.screenWidth`, Android's
    (4166: `*` at 29 and 36, the load at 38).
  - `CRadar::GetNewUniqueBlipIndex` (582820): the DWARF's `UniqueId` (Android's text). `SetEntityBlip` (5839a0):
    `fBlipMarkerScale` and `PoolIndex` after the flags (2193, 2194, then 2195-2201 in our order). `SetupRadarRect` (584a80):
    `(tx - 1) * 500` (the `*` at 3119:28). `DrawRadarMask` (585700): `j * HALFPI / 6.0f` (the `/` at 3860:39).
    `SetMapCentreToPlayerCoords` (585b20): `DisplayingMap = false` after the two offsets (1573, 1574, 1576). `DrawMap`
    (586b00): `(speed - 0.3f) * 10.0f / (0.9f - 0.3f) + 340.0f` (four operations at 397, where ours folded two).
  - `CEntity::ModifyMatrixForBannerInWind` (535040): the pause test as an `if` round the body, as solo82 found for the two
    before it (the DWARF's block round TempRight and TempUp; `!` at 1954:6). `GetDistanceFromCentreOfMassToBaseOfModel`
    (536be0): the DWARF's `LowestZ` and `ColMod` (Android's).
  - `CWorld::TriggerExplosionSectorList` (567750): the third clamp as `CMaths::Min((fEffectRadius - fDistance) * 2.0f /
    fEffectRadius, 1.0f)` (1671: subtraction 52, doubling 65, division 72, 13 and 7 apart), the first two Android's
    `MIN(2.0f * (...) / fEffectRadius, 1.0f)`: their rows are at one column (macros), and ARM subtracts, doubles and then
    divides, where ours divided first. cl moves the doubling past the division either way (it's exact), so PC's bytes don't
    tell.
  - `CPed::SetPedPositionInCar` (5df910): the two `Matrix2.Translate(...)` the DWARF inlines (8609, 8627).
  - `CDecision::Add` (600600): `= pBools[j]` (no `!=` column). `CPedIntelligence::SetTaskDuckSecondary` (601230): the inlined
    `AddTaskSecondaryDuck`. `ProcessAfterPreRender` (6019b0): the inlined `GetWeaponType()`.
  - `CPickups::DoCollectableEffects` (455e20) and `DoMineEffects` (4560e0): `Brightness = 0.5f + 0.5f * CMaths::Sin(...)`
    on one line (2430 and 2507: the addition at 21, the multiply at 28), for `(Sin(...) + 1.0f) * 0.5f`.
  - `CHud::DrawFadeState` (58d580): two `if`s for the clamp (2596 and 2597 each have the operand at 6 and the compare at 12;
    an `else if` would put them at 11). Android's MAX/MIN is 4 bytes off.
- Tagged, as the original's form doesn't match:
  - #2371: `CPlane::PreRender`'s three angles, which the original sets in `fAngle` on lines of their own (1071-2285 bytes).
  - #2504: `GetTextureCorners` (584d90) and `SetupRadarRect`: `ty = 11 - y` and the 3000 taken off at each corner, as the
    original (3294's rsb) and Android have it, are 107 and 86 bytes off, so the 3000 stays folded into `tx` and `ty`.
  - #1766: `CEntity::LivesInThisNonOverlapSector` (533050), the bracket round each midpoint (57 bytes without). The
    original's rows there are all at column 19, so it called a macro that brackets its argument; its name isn't known.
  - #2514 (new, a local the DWARF has that ours leaves out): `CPed::ProcessEntityCollision`'s `fOldZ` (3814), 4 bytes.
  - #2515 (new, conditions and returns joined otherwise than the original's rows): `IsScanPermitted` (603a30), 159 bytes.

**Learned**
- A clamp's two `if`s and an `if`/`else if` give cl the same bytes, and so do `x / r * 2` and `2 * x / r`: the rows'
  columns decide where the bytes can't (an `else if`'s operand is 5 columns further right).
- A line whose every row is at one column, where its right-hand side starts, is a macro round the whole expression (here
  LivesInThisNonOverlapSector's midpoints and PreRenderAfterTest's minigun angle, `RADTODEG(...)` by Android's PedIK.cpp,
  where ours has Maths.h's object-like RADTODEG; left, as both match and the header's macro can't take an argument).

**Left**
- `CHeli::PreRender`'s rotor if/else: the original's line 903 has the `==` at column 22, `\tif (GetModelIndex() == 417)`,
  so it was an if/else written on one line, not Android's ternary (25 bytes off).
- `CHeli::SearchLightCone`'s clamp: the `vmax` is at 1319:7, the operand of `\t\tif (dotBrightness`, so ours (an `if`) is the
  original's, where Android has `MAX` (2 bytes off). `CRadar::GetRadarTraceColour`: one row per case at the `if`, so ours.
- `CRadar::AddBlipToLegendList`'s ternary: the switch became a table, its lines have no rows.
- `CTrain::ProcessControl` (6f86a0): its `WheelHeight` lines aren't the original's (1285-1286 add the limit on WheelHeight's
  line; every two-line form is 2136-2140 bytes off), but zsrv's #2513 holds the function, so it isn't tagged here.
- The rest are mobile changes (HUD_X, GetDriverViewMult, ReduceVehicleDamage, the GetCarGunFired arguments), PC-only code
  (CReplay, nvc, the pad help messages) or pairs line-diff mismatched.

**For Android issues** (the maintainer's)
- `CHeli::SearchLightCone`: `if (dotBrightness < 0.0f) dotBrightness = 0.0f;`, not MAX (1319:7).
- `CHeli::PreRender`: an if/else on one line (903:22), not a ternary.
- `CHud::DrawFadeState`: two `if`s, not MAX/MIN (2596, 2597).
- `CPickups::DoCollectableEffects`/`DoMineEffects`: `0.5f + 0.5f * CMaths::Sin(...)` on one line.
- `CWorld::TriggerExplosionSectorList`: the third clamp is `CMaths::Min((fEffectRadius - fDistance) * 2.0f / fEffectRadius,
  1.0f)` (1671).
- `CRadar::SetEntityBlip`: `nColour` is an if/else (2181:35 is the second `BlpType`), not a ternary.
- `CGarage::Update`: the rotary door's test starts with `(GetState() == GSTATE_OPENING && ...)` (867:8), then `|| State ==
  GSTATE_OPEN`.
