# 2026-11-09: five of the if/return GetPosition() drafts, without the header

**Done:** matched `CPhysical::ProcessCollisionSectorList` (54ba60, #6), `CWorld::FindMissionEntitiesIntersectingCubeSectorList`
(565300, #174), `CObject::DeleteAllTempObjectsInArea` (5a1980, #59), `CPopulation::TestSafeForRealObject` (6123a0, #245)
and `CGlass::FindWindowSectorList` (71afc0, #305). All five matched with an if/return `CPlaceable::GetPosition()`, which
breaks 42a630, 53f9a0, 53fa70, 707b40, 71fa40 and 7295e0 (and, with only the non-const overload changed, 4335e0 and
454340 too), so `Placeable.h` keeps Android's ternary. Per function instead: Android locals the asm never stores were
dropped (5a1980, 6123a0, 565300), 54ba60 reads its two bounding boxes through Android's `CModelInfo::GetBoundingBox(index)`
and keeps `ApplyCollision(CPhysical *)`/`ApplySoftCollision(CPhysical *)` compiled above it, and 71afc0 has three dead
locals (FAKEMATCH #1270).

**Learned:** see docs/symptoms/2026-11-09-1505-the-x-term-swap-follows-the-functions-locals.md: the count is modular, only
locals that are assigned count, and an extra inline level counts too. 707b40 (`StoreShadowForPedObject`) has the same
expression shape as 5a1980 and goes the other way, so no header form alone can be right for both.

**Next:** 422620 (carctrl) and 513be0 (Camera) were the other two if/return drafts; the same per-function search applies.
