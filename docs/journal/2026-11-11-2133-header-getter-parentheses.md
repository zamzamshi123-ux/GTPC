# Header getter parentheses sweep

A scripted sweep of the inline getters and helpers in `src/Game/**/*.h` (#1706, #1783, #1813 found brackets in
`setpieces.h`, `pathfind.h`, `train.h` and `cargen.h` getters that fixed several functions at once). For each of ~100
variants (round 1: every single-expression return; round 2: sub-term brackets in Vector.h/Vector2D.h and combinations;
round 3: the encoders) the loop scored all 810 drafts with report.py's fuzzy measure, fingerprinted every matched
function's compiled bytes and relocations, and ran the full build whenever a draft rose
(`/home/owner/.cache/gtasa-pc/helpers/nhdr/hloop.py`, `mfp.py`, variant lists `v1.py`-`v4.py`, results `r1/`-`r4/`).

Five header changes help some drafts and move no matched function (six drafts closer in all; re-measured after merging main, where a sixth, `GetLengthFromStart`, stopped helping once #1813's train.h brackets were in). None of them alone
matches a draft. The big movers, `DotProduct` and `MagnitudeSqr`, break matched functions: their brackets act like wrapping
every call site, and the matched code wants them at only some sites (docs/symptoms/2026-11-11-2133-*). The one
match they showed, `CGlass::BreakGlassPhysically`, is taken with two call-site wraps instead (FAKEMATCH #1829).

Leads (drafts that rose most under the rejected `DotProduct`/`MagnitudeSqr` brackets, so worth trying call-site wraps):
`GetNearestDistanceOfPedSphereToCameraNearClip` (50d590, 0.93 -> 0.99), `CCamera::Find3rdPersonCamTargetVector` (514970),
`CCam::Process_Cam_TwoPlayer_Separate_Cars` (513510), `CRope::UpdateWeightInRope` (5561b0), `CCollision::ProcessSphereTriangle`
(416ba0), `CTaskComplexWalkRoundBuildingAttempt::ComputeRoute` (657ba0, with bracketed `operator-` components),
and in Control (left to the Control sweep) `CPickups::CreatePickupCoorsCloseToCoors` (458a80, 0.990 -> 0.998).
