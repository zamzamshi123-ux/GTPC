# 2026-11-15: macro, one-column right-hand sides as Android's macros

**Done**
- Ran `tools/line-diff-fixup.py` over every `matching` function of 40 bytes or more in every game unit, and over the 73
  game drafts outside Camera.cpp and Stats.cpp, and compared columns (`helpers/fixup2/opord.py`'s `onecol`, plus a
  wider check that also counts integer and single-operation lines, `helpers/macro/onecol2.py`; `rowcols.py`/`at.sh` print one line's libGTASA columns, `apply.py` rewrites sector lines).
- Applied the macro wherever libGTASA has a statement's whole right-hand side (or a whole argument) at one column and
  Android has a name, all still matching, every file and the full build:
  - `SECTOR_FROM_COORD` (Android's, its Entity.cpp; now in World.h, with the parameter renamed to `x`, see the
    symptom): Entity (LivesInThisNonOverlapSector, Add, Remove), Physical (RemoveAndAdd, Add, CheckCollision,
    ProcessShift), World (15 functions), streaming, CTaskSimpleClimb::ScanToGrab, CWaterLevel::
    IsLocationOutOfWorldBounds_WS and CPlayerInfo::Process. LivesInThisNonOverlapSector's FAKEMATCH (#1766) bracket
    round each midpoint is the macro's own bracket round its argument, so its tag is gone.
  - `WORLD_TO_LOD_SECTOR` (#2596's, no Android name; moved from Renderer.cpp to World.h with WORLD_TO_SECTOR): the big
    building rects in CEntity::Add and Remove, and CWorld::FindLodOfTypeInRange.
  - `RADTODEG(x) ((x) * 180.0f / PI)`: DoBulletImpact's two fAngleOfIncidence lines (their FAKEMATCH (#1766) brackets
    are the macro's outer brackets, so those tags are gone), FireOneInstantHitRound, CWeapon::Fire, CBulletInfo::Update,
    three CPathFind functions, CRenderer::RequestObjectsInDirection, CEntity::CreateEffects and BreakObject_c::Update.
    Maths.h's object-like RADTODEG constant is still what FireAreaEffect and other units use, so each file that needs
    the function-like one `#undef`s it first.
  - `DEGTORAD`: CAutomobile::ProcessControlInputs and ProcessControl (the steering lock), CBmx::PreRender,
    CTaskSimpleSwim::ProcessSwimAnims and CEntryExitManager::AddOne (which had PI's digits written out).
  - `SCREEN_SCALE_X` (Android's name, PostEffects.cpp's PC operand order): CMenuManager::DrawWindowedText's six margins.

**Looked at, not changed**
- 714650 `CClouds::RenderSkyPolys`: no clouds.cpp line has a one-column right-hand side. Its arithmetic is all in
  Vector.h's operators (inlines), and each SetUpOneSkyPoly call has all its own rows (the colour loads, the stores of the
  arguments) at the call's column, so the rows give no macro, and so no natural source for the 6 #615 nodes.
- Collision.cpp's BuildCacheOfCameraCollision and pedpath.cpp: every row of each clamped sector line is at one column,
  but a `MAX(...)`/`MIN(...)` (pedpath already has them) puts the whole line at its own column, so a sector macro
  inside it can't be read. Collision's columns (35, 34, 35, 35) aren't where Android's text starts its right-hand sides,
  so its line text is unknown; left as is.
- Rows that look like macros but have no Android name, so nothing applied: the drafts' `Red1 * GetSpriteBrightness()`
  lines (CAutomobile::PreRender 7521-7526), TaskCarUtils' blend ratio (2486), fx's `(rand() % 10000) * 0.0001f`
  random terms and fxInterp's lerps, BreakObject's lit colours (876-886), GetIsLineOfSightClear's
  `(StartTileX + 1 - 60) * 50.0f` (a sector-to-world conversion, one column).
- Places where PC's code is not Android's macro: script10's `GetCarPitch() * RADTODEG` and `* (PI / 180.0f)` (one
  fmul with the folded constant on PC, the macro's fmul and fdiv in libGTASA), CPed's gun spin, Camera.cpp (not
  touched), CBike::ProcessControl (#2592: DEGTORAD's bracket breaks it).
- CPhysical::ApplySpringCollisionAlt's FAKEMATCH (#1766) `(1.0f - fCompressionRatio)`: libGTASA's `-` is at column 29,
  which is where it falls with the bracket and Android's indentation and names (28 without), so the rows support the
  bracket. Not changed (the tag is the maintainer's call).
- CLoadingScreen::GetClockTime's `(RsTimer() / 1000.0f)`: the call is at column 16 and the divide at 25, which fits
  neither form exactly; inconclusive.

**Next**
- A sector-to-world macro (`(n - 60) * 50.0f`) would explain GetIsLineOfSightClear's YWithThisX rows, but Android has
  no name for it.
