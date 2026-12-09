# 2026-11-09: carctrl.cpp, the x-term drafts and the anger copies (#27)

**Done:** matched `SteerAICarWithPhysicsTryingToBlockTarget` (4335e0) and `..._Stop` (428990), two of the drafts with the
swapped x term, by dropping locals Android has and the asm never stores; matched the out-of-line copies
`CMentalState::IncrementAnger` (420ff0) and `CPedIntelligence::IncrementAngerAtPlayer` (421050), defined inline in
carctrl.cpp (in PedIntelligence.h they move 4c27d4). Wrote `GenerateCarCreationCoors2` (424210) as a draft: same size as
the original, with register allocation (CurrentNode in esi instead of ebp) and one store order left.

**Learned:** the x-term swap is decided by the whole function (an unused statement anywhere flips it) and by the form of
`GetPosition()`; a survey of 529 drafts with an if/return `GetPosition()` fixed 7 and broke 6 matched functions
(docs/symptoms/2026-11-09-1505-...). Adding any member to `CCarPathLink` (pathfind.h) moves 4c27d4, so its out-of-line
`GetCoors()` is declared only under `NONMATCHING` for the draft.

**Next:** `GenerateOneRandomCar` (with 421110 and 421120, its inline copies), the `PickNextNode*` functions,
`DragCarToPoint`, `FollowPath` and `FollowPath_Racing` are still untried. For the three x-term drafts left, look for
other locals Android adds.
