# 2026-11-08: DoPathSearch and pedpath.cpp's CPedPath

**Done:** a third part of #25, on top of #958 and #1013. `CPathFind::DoPathSearch` (`4515d0`) matches. `452fa0`-`453690`
are Android's `pedpath.cpp` (`CPedPath`): the bodies fit `RemoveNodeFromList`, `AddNodeToList`, `PossiblyAddThisNode`,
`AddBlockade`, `AddBlockadeSectorList`, `AddBuildingBlockade`, `AddBuildingBlockadeSectorList` and `CalcPedRoute` one for
one, and the callers agree (`CalcPedRoute` calls `PossiblyAddThisNode` and `AddBlockadeSectorList`, which calls
`AddBlockade`; `AddBuildingBlockadeSectorList` calls `AddBuildingBlockade`). They're in a new `src/Game/Control/pedpath.cpp`,
with Android's `pedpath.h`. Seven match, `CalcPedRoute` is a draft. #958's eleven drafts all have a `jmp` at their start in
the cracked exe, which their comments now say.

**Learned:** `DoPathSearch` is Android's apart from three things: the hash table cleared with a loop (Android's `memset`
kept the first `AddNodeToList` from being inlined), the neighbour's arrays indexed in place instead of through Android's
`iRegionIndex`/`pNodeAddress`/`iNeighbourIndex` (which swapped two registers), and the link read once into Android's unused
`CandidateLink`. Two symptoms filed. PC has out-of-line copies of all three of `CPedPath`'s list helpers, which Android has
as inlines, and calls `PossiblyAddThisNode` from `CalcPedRoute`. cl inlines it (`weighted` 55 against 74, whatever the
search loop's shape), and `#pragma auto_inline(off)` around it fixes that but nothing else, so it isn't used.
`CalcPedRoute`'s rest is a return layout: the original sends the StartX/TargetX test to one `return false` at the end,
cl puts it after the test. The blockade functions set `BlockedState` with an `or` of the byte they tested, which only
`|= true` gives (FAKEMATCH #1051).

**Decided:** the eight go in their own file, as Android has them, and the row moves are proposed in the PR rather than
made, as `config/functions.csv` isn't ours to change. `sub_452f90` (a bare `ret` with no callers) and `453dd0`-`453e30`
(inline copies in front of phones.cpp) stay free, as do `420ac0`-`420b30`. The near-miss drafts of #1013 were tried again;
`FindNodeCoorsForScript`'s two and `CalcDistToAnyConnectingLinks` got more variants in their comments, and none matched.

**Next:** `CalcPedRoute`'s return layout and call; the near-misses of #1013 (scheduling in `CalcRoadDensity`,
`CalcDistToAnyConnectingLinks`, `FindNodePairClosestToCoors`, `SetOneAdjacentNodeForThisNode` and
`GeneratePedCreationCoors_Interior`, the merged return blocks of both `FindNodeCoorsForScript`s, and the registers of
`GeneratePedCreationCoors`). Looking for other decompiler temporaries in them, as `DoPathSearch` had, is the first thing
to try.
