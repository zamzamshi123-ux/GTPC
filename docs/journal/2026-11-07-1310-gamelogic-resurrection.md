# 2026-11-07: CGameLogic::ResetStuffUponResurrection

**Done:** `CGameLogic::ResetStuffUponResurrection` (`442980`, #41) matches. `CCamera` has `m_fCamShakeForce` (`0x12c`),
`ResetCamShakeForce` and `SetMotionBlur`. `CCarCtrl` has `CountDownToCarsAtStart` and `ClearInterestingVehicleList`,
`CPlayerInfo` has `GetPos`, and `CGameLogic` declares the resurrection functions and `UpdateSkip`.

**Learned:** PC's version clears the player's weapons at the end (`pPed->ClearWeapons()`), which Android's doesn't, and
passes the heading as `m_fCurrentHeading * RADTODEG`. Android's `* 180.0f / PI` multiplies and divides, where the
original multiplies once by the shared `_radToDeg` constant.

**Decided:** `RestorePlayerStuffDuringResurrection` and `UpdateSkip` were left. The first needs some 25 declarations
across a dozen headers, and its PC copy inlines `ClearSkip` (a fade when skipping) and `ClearEntryExitStack` and calls
`CPostEffects::ScriptResetForEffects` where Android calls `EffectsOff`. `CPed::RestartNonPartialAnims` is labelled
`CPed__RestartNonPartialAnims` and would need renaming too.

**Next:** those two and `Update`.
