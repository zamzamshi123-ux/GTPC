# #174: CWorld's sector searches and small helpers

Took 44 of World.cpp's 95 functions (the issue lists the rest as free), mostly the self-contained ones: `Initialise`,
`ShutDown`, `ClearForRestart`, `Add`, `Remove`, `ClearScanCodes`, the `FindObjects*` families and their sector-list
helpers, the vertical-line and line-of-sight sector helpers, the `Find*Z*` functions, `TriggerExplosion`, the player-slot
lookups and the vehicle-pool helpers. 40 match; 4 are drafts.

Placeholders named from Android, each by its callers or by what it calls: `sub_563500`, `sub_5635c0`, `sub_565000`,
`sub_5650e0`, `sub_565200`, `sub_565300` are the `*SectorList` helpers their drivers call; `sub_564c70` was already aliased
as `FindObjectsOfTypeInRange` by other files, and `sub_564ed0` calls the same helper over the LOD lists
(`FindLodOfTypeInRange`); `sub_5636A0`, `sub_564420` and `sub_567620` are the `_FillGlobeColPoints` chain (they fill
`gaTempSphereColPoints`); `sub_564970` and `sub_568ad0` the line-of-sight list and sector; `sub_563fd0` reads
`pRemoteVehicle`.

The `CameraToIgnoreThisObject` label had no class, so the name check failed for its callers: renamed to its Itanium name in
the five asm files that use it.

Learned: a `Dist2D` choice between two inlined magnitudes reorders the 3D sum (FAKEMATCH #949,
`docs/symptoms/2026-11-07-1117-2d-and-3d-magnitude-inlined-together.md`), and `ProcessVerticalLine` has a rewritten compare
(`docs/symptoms/2026-11-07-1117-nop-before-a-short-word-compare.md`). `TestCoors = CVector(x, y, z)` builds a temporary
that the original doesn't have, as known; member assignments match.

Drafts: `ProcessVerticalLineSectorList_FillGlobeColPoints` (x87 scheduling of two `fcomp`/`fnstsw`),
`FindMissionEntitiesIntersectingCubeSectorList` (the first of six tests loads the radius first),
`FindNearestObjectOfType` (a 4-byte bigger frame) and `ProcessVerticalLine` (rewritten bytes).

Next: `Process`, `ProcessLineOfSight` and `GetIsLineOfSightClear` (big walkers), `TriggerExplosionSectorList`, the
`ClearExcitingStuffFromArea`/`Clear*FromArea` set and the `CallOffChase*` pair are untouched.
