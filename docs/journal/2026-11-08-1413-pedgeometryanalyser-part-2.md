# 2026-11-08: PedGeometryAnalyser.cpp part 2

**Done:**
- Took what Almamu released on #238 after #749: the 12 drafts, `ComputePedShotSide` and the event class at 5f6190.
- Matched nine of the drafts' functions and four more: `ComputePedShotSide` (5f13f0) and `ComputeEntityHitSide(pos, normals, ds)` (5f1450), both in PedFight's range (#237, released), `ComputeEntityDirs`, `ComputeEntityBoundingBoxSegmentPlanesUncached`, `IsInAir`, `IsWanderPathClear`, `CanPedJumpObstacle(ped, entity, normal, pos)`, `LiesInsideBoundingBox`, `IsEntityBlockingTarget`, and the file's inline copies of `CVector::FromMultiply(v, f)` (5f1320) and `GetTaskSecondaryDuck` (5f1370).
- Left five drafts: `CanPedJumpObstacle(ped, entity)` (6 bytes), `GetIsLineOfSightClear(ped, ...)` (16), `ComputeClearTarget`, `ComputeEntityBoundingBoxCornersUncached` and `ComputeRouteRoundEntityBoundingBox`.
- Named 5f6190-5f6300 `CEventCreatePartnerTask` (vtable entries and sizes against Android's class, event type 70, the three callers) and renamed its labels; they stay in asm, as only PedGroup.cpp's and the gang task's code constructs one.

**Learned:** four of the drafts were one-line fixes once tried against Android's text: a constructor instead of two assignments, `MIN` with the constant first, the dot product written out (#454's family), and Android's recomputed `t`. See the symptom files of this time.

**Decided:** FAKEMATCHes #1092 (parentheses around a dot product) and #1095 (explicit copies of the line ends) opened; LiesInsideBoundingBox and IsEntityBlockingTarget go under #454, ComputeEntityDirs's GetRight under #1078.

**Next:** `ComputeRouteRoundEntityBoundingBox` hasn't been gone through (5901 bytes off). `ComputeClearTarget`'s last loop needs a form with no flag that cl doesn't rotate. The `CPointRoute` and `GetNearbyVehicles` copies at 5f1350-5f13a0 come with their drafts.
