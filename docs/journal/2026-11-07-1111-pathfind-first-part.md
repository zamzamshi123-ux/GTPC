# 2026-11-07: pathfind.cpp's helpers from 44d080 to 44e4f0

**Done:** took the 50 functions of #25 from `44d080` to `44e4f0`. 36 match: `CPathFind::Init`, `PreparePathData`,
`UnLoadPathFindData`, the hash list's `RemoveNodeFromList`/`AddNodeToList`, the empty loader and marker stubs, the region
helpers (`FindRegionForCoors` and the four around it, `FindStartPointOfRegion`), `SetLinksBridgeLights`,
`TakeWidthIntoAccountForCoors`, `CCarPathLink::OneWayLaneOffset`, the streaming requests (`MarkRegionsForCoors`,
`SetPathsNeededAtPosition`, `AreNodesLoadedForArea`, `ReleaseRequestedNodes`, `ReInit`), the interior builder's
`StartNewInterior`, `AddInteriorLinkToExternalNode` and `MakeSureLinkExists`, and `RemoveBadStartNode`. 11 are drafts,
and the three header inlines in the range stay in asm.

**Learned:** PC's `CPathFind` is Android's but for `pAdjacentLinks` and `pTNodes`, which have 64 entries (at `0xda4` and
`0xea4`; `Init` still clears 72 of each). All 11 drafts differ only in the forms of the moved functions
(docs/decompiling.md): swapped base and index, short loop padding, `66 83` compares and junk after a `ret`; the bodies are
Android's. `MarkRegionsForCoors` clamps the inlined region index again with the macros, and the region functions subtract
-3000 (two symptoms filed).

**Decided:** drafts for the moved functions rather than bending the source. `CMaths::RecipSqrt` (`44e470`),
`CVector2D::Normalise` (`44e480`) and `CStreaming::RemovePathRegion` (`44e4c0`) are header inlines this file emits for
functions not written yet (`UpdateStreaming`, the script lookups), so they wait for those.

**Next:** the rest of #25 is free: `DoPathSearch`, the node searches (`FindNodeClosestToCoors` and its family),
`UpdateStreaming`, the loaders, the switches and the interior completion.
