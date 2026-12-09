# 2026-11-19: hd67, Game/Vehicles' and Game/Task's calls without explicit default arguments (#3358)

**Done:** the 228 calls of Game/Vehicles (137) and Game/Task (91) passing a default explicitly drop it, as
`tools/check-defaults.py --check calls` (#3365) lists them: the FindPlayer helpers' `-1` and FindPlayerVehicle's
`false` (with player.h's defaults, the same hunk as #3367's), and Android's defaults: AbortLookAt's 250 (10),
CTaskComplexGoToPointAndStandStill::SetTarget's `false` and CTaskComplexWanderStandard's `true` (one each). No other
value changes.

**Kept:** the 16 `CMatrix m(pRwMatrix, false)` the lint lists to check by hand, as in #3367: Android's
`CMatrix(RwMatrix *, bool)` has no default.
