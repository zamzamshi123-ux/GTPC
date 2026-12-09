# 2026-11-08: Camera.cpp, CCam part 2

**Done:** #26, stacked on #1126 (CCam part 1, landed while this was in progress). Matched: `CCam::GetVectorsReadyForRW`
(509ce0), `MakeAngleLessThan180` (509be0), `CCam::CacheLastSettingsDWCineyCam` (50d7a0), `CCam::Finalise_DW_CineyCams`
(50dd70), `CPlaceable::GetUp`'s out-of-line copy (50e420), `CCam::GetCoreDataForDWCineyCamMode` (517130),
`CCam::IsTimeToExitThisDWCineyCamMode` (517400), `CCamera::ConeCastCollisionResolve` (51a5d0) and part 1's draft
`CCam::Process_DW_PlaneCam3` (51d100). New drafts: `WellBufferMe` (509ae0, 15 bytes), `Process_DW_PlaneSpotterCam`
(51c250, one setl), `Process_DW_PlaneCam1` (51c760) and `Process_DW_PlaneCam2` (51cc30), both push scheduling.

**Learned:** PlaneCam3 only needed Android's `d *= 0.5f; fwd1 = d.y * 2.0f`, as cl folds a chain of constant factors in one
expression (`*constant-multiplies-in-one-expression-fold-into-one*`); the frame was already right. The DW helpers'
order in the file made no difference to it. `IsTimeToExitThisDWCineyCamMode` keeps Android's unsigned `camId -= 20u` but
switches on `camId + MOVIECAM20`. Camera.cpp emits CPlaceable::GetUp's copy (50e420) once GetUp is a file-local inline,
as #1078 did for GetRight. The non-matching build names guard words differently from the matching one
(`*a-drafts-static-locals-have-other-names-in-the-nonmatching-build*`).

**Decided:** `ConeCastCollisionResolve` and `AvoidTheGeometry` are CCamera's in Android; the first came along as it was
in the claim. `CCollision::CameraConeCastVsWorldCollision` went into Collision.h with #1019's line. A PC-only 30.0f
tweak in PlaneCam1 and two 100.0f ones in PlaneSpotterCam keep their labels as names (`unk_8ccdb8`, `unk_8ccd8c`,
`unk_8ccd90`), as Android has literals there.

**Next:** `AvoidTheGeometry` (514030, 2 KB) wasn't started: it needs about ten CCamera members and five tweak globals.
TopDown and AttachedCam still differ in which operand of a vector sum's x is loaded first, PlaneCam1/2 in where the
second line-of-sight test's pushes go, and WellBufferMe in how the angle wrap loads DeltaChange.
