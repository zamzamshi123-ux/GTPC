# 2026-11-14: solo82, untagged workarounds in matched code, found with line-diff

**Done**
- Ran `tools/line-diff-fixup.py` over every `matching` game function of 40 bytes or more in carai, Ped, PedIntelligence,
  Physical, Entity, World, Weapon, Heli, Planes, boat, train, pickups, garages, Radar and hud: 725 functions, 667
  compiled, 36 skipped as mobile rewrites (similarity under 0.85 on either text). 187 had hunks of ours alone (not `=`,
  not layout); 105 once same-count `col` hunks (spacing), merges on folded lines and sites already tagged were dropped.
  Read about 30 of those against Android's text and the DWARF.
- Switched to the original's form (each matches, and the build does):
  - `CRadar::LimitRadarPoint` (5832f0): `radarPt /= dist;`, the DWARF's inlined `CVector2D::operator/=`, for the
    written-out reciprocal.
  - `CBoat::IsSectorAffectedByWake` (6f0e80): `< fRadius + SemiSize` at each test, Android's, for `fRadius += SemiSize;`.
  - `CBoat::ProcessControl` (6f1770): the scorched buoyancy test and drain as Android has them,
    `m_fMass * 0.008f * 100.0f / 125.0f` and `+= m_fMass * -0.001f * 0.008f`, for bracketed constants (cl folds the
    chain, [11-14-1921](../symptoms/2026-11-14-1921-cl-folds-a-float-constant-chain-only-with-the-variable-first.md)).
  - `CWeapon::Fire` (742300): the first-person heading `* 180.0f / PI`, Android's, for `* RADTODEG`; line-diff's split
    hunk there goes away.
  - `CPedIntelligence::FlushImmediately` (601640): `GetTaskSecondaryFacialComplex()`, `AddTaskSecondaryPartialAnim` and
    `AddTaskSecondaryFacialComplex`, the inlines its DWARF lists, for `m_taskManager` calls written out.
  - `CEntity::ModifyMatrixForCrane` (533170) and `ModifyMatrixForTreeInWind` (534e90): the body inside
    `if (!CTimer::m_UserPause && !CTimer::m_CodePause)`, as the DWARF's block round `pRwMatrix` says, for an early
    return.
- Tagged, as the original's form doesn't match:
  - #2503 (locals and stores the DWARF doesn't have): carai's `GetCarToGoToCoorsStraightLine`, `Accurate` and `Racing`
    (`fDistance`), `LineRadarBoxCollision` (`y, x` for the whole function, member stores), `CRadar::ClipRadarPoly`
    (`x, y` and `clip`) and `CRadar::TransformRealWorldToTexCoordSpace` (two `/= 500.0f` where the DWARF has
    `operator/=`: that form matches 583600 but not its copy inlined in `DrawRadarSection`).
  - #2504 (products grouped otherwise than the original's): `CPed::SpecialEntityCalcCollisionSteps` (constants
    folded by hand where the original has `(1.5f * fStepDist) / 0.3f`), `CPhysical::ApplySpringCollision` and
    `ApplySpringCollisionAlt` (the impulse products). Alt's `(1.0f - fCompressionRatio)` takes #1766.
  - #2505: `CWeapon::Fire`'s grenade force clamp, an if/else-if where the original has `MAX` then an `if` (2 bytes off).

**Learned**
- line-diff's "a getter the DWARF doesn't inline" can be wrong the other way: `SortAndStaggerAllPedsEventScannerTimers`
  with Android's `&...m_timer` matches by itself, but then PedIntelligence.obj no longer emits the out-of-line
  `GetTimer` copies the binary has (5fea30 and on), so the build stops. The original called them.
- A function that matches alone can still break the build through its inlined copies: try-func on 583600 matched with
  `texCoord /= 500.0f`, and only the full build showed `DrawRadarSection` (586110) 16 bytes off. Once, run with
  GTASA_OBJ_CACHE set, try-func also reported 586110 matching with that change, and a later run 16 bytes off: the build is
  the gate.
- The DWARF puts `ApplySpringCollision`'s `timeStep` at function level and the `if` at depth 1, so the early returns are
  the original's and Android's `if (fCompression > 0.0f) { ... }` block isn't.

**Left**
- `CTrain::IsNextStationAllowed` and `SkipToNextAllowedStation`: the DWARF's `Level` is an `eLevelName`, ours a float.
  The enum is 36 bytes off, and the asm converts the level and stores it before the stat call, which is what a float local
  gives, so this one isn't called a workaround.
- `CHeli::UpdateHelis`: Android's `bCreateNewsHeli ? HasModelLoaded(488) : HasModelLoaded(497)` is 75 bytes off; the
  `&&`/`||` form may well be the original's, as clang makes the same code of both.
- The rest of the 105 are mobile changes (HUD_X, GetDriverViewMult, gMobileMenu), PC-only code (CReplay, the pad mode
  help messages), or pairs line-diff mismatched. The scan's results are in solo82's scratch folder.

**For Android issues** (the maintainer's)
- `CPhysical::ApplySpringCollision`/`Alt`: early returns, not an if block (the DWARF's `timeStep` has no block).
- `CPedIntelligence::SortAndStaggerAllPedsEventScannerTimers`: the scanners' `GetTimer()`, which PC's PedIntelligence.obj
  emits out of line, where Android reads `&...m_timer`.
