# The swapped x term of a squared distance follows the function's locals, not the expression

Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.

Family: order

**Symptom:** the one in [2026-11-08-1213](../decompiling.md#statement-and-expression-order-order):
`(A - p->GetPosition().x) * (A - p->GetPosition().x) + (B - ...y) * (B - ...y)` loads the x term's two `GetPosition()`
pointers the other way round (2 bytes). Rewriting the expression doesn't reach it, but things elsewhere in the function do.
In `CCarCtrl::SteerAICarWithPhysicsTryingToBlockTarget_Stop` (428990, #27) an unused `int32 zzz = 0; zzz++;` added
anywhere in the function, even after its last statement, made it match; in `SteerAICarWithPhysicsTryingToBlockTarget`
(4335e0) the same statement broke the form that matched. Changing `CPlaceable::GetPosition()` to an if/return (or to a
ternary of pointers) also flipped it in several functions at once, both ways: across the 529 drafts of the units that use
`GetPosition()`, the if/return form fixed 7 (422620, 513be0, 54ba60, 565300, 5a1980, 6123a0, 71afc0) and broke 6 matched
functions (42a630, 53f9a0, 53fa70, 707b40, 71fa40, 7295e0), so Android's ternary stays.

**Try:** drop a local that Android keeps but the asm never stores. Both carctrl functions matched that way:
`SqrDistToTarget` written straight into the `if`, and `_Stop`'s `SqrSpeedUs`/`SqrSpeedPlayer` written into their
`if`s (neither value is kept in the original). Locals that are stored, or declaration order and scope, changed nothing.
Still open: `FindPercDependingOnDistToLink` (422620), `SteerAICarTowardsPointInEscort` (4336d0) and
`GetAIHeliToAttackPlayer` (42f3c0), whose Android locals are all used.

**Update (2026-11-09):** the three left open all match now. `SteerAICarTowardsPointInEscort` (4336d0) matched by dropping
Android's unused `CarToTarget` (the `GetATanOfXY` call stays as a bare statement) and using Android's temporary
`CVector(OffsetX, OffsetY, 0.0f)` again. The other two needed exactly two more valued locals (dummy probes: +2 and +6
matched, +1/3/4/5/7 didn't), and no Android local could go. `FindPercDependingOnDistToLink` (422620) matched with `DistSqr` and
`Perc` locals, and `GetAIHeliToAttackPlayer` (42f3c0) with `DistSqr` and a `CAutoPilot &AutoPilot` reference. Both are
marked FAKEMATCH (#1328). Removing `pHeli` counts -1 and `DistSqr` +1. A fast way to find the count a function wants is to add
`int ddN = 0; ddN++;` lines one at a time with `try-func --flags /DNONMATCHING`. Each try takes about 2 s.

**More (#6, #59, #174, #245, #305):** the same count decides whether `pos.x + radius` loads the position or the radius
first (`FindMissionEntitiesIntersectingCubeSectorList` 565300, `TestSafeForRealObject` 6123a0), and the scheduling of
unrelated x87 code far from any `GetPosition()` (`CPhysical::ProcessCollisionSectorList` 54ba60: a reciprocal's copy
and two products). Five of the seven if/return drafts now match without touching `Placeable.h`:
`DeleteAllTempObjectsInArea` (5a1980, Android's `DistSqr` written into the `if`), `TestSafeForRealObject` (Android's
`nNoOfCollisions` written into the `if`), 565300 (Android's unused `CVector Diff` dropped), and 54ba60, where Android's
own static inline `CModelInfo::GetBoundingBox(index)` in place of `GetModelInfo(index)->GetBoundingBox()` at the two
bounding-box reads did it: an extra inline level counts like a local. What counts, measured on
`CGlass::FindWindowSectorList` (71afc0): locals that get a value (`int32 a = 0;`, even if never read), modulo 4 there
(3 and 7 match, 1, 2, 4, 5 and 6 don't); declared-only locals, unused `CVector`s, `sqrtf` for `CMaths::Sqrt` and static
getters for globals count for nothing. Nothing natural was found for 71afc0, which matched with three dead locals
(FAKEMATCH #1270). 54ba60 also needs its two callee drafts, `ApplyCollision(CPhysical *)` and
`ApplySoftCollision(CPhysical *)`, compiled above it (outside `NONMATCHING`): `/DNONMATCHING` hides that difference.
