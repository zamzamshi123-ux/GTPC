# 2026-11-07: pathfind.cpp's searches, streaming, switches and interiors

**Done:** took 46 functions of #25 (`44e610` to `452f40`, and the three inline copies at `44e470`-`44e4c0`), on top of
#958. 28 match: `CountFloodFillGroups`, `CheckGrid`, `FindNodeClosestInRegion`, `FindNodeClosestToCoors`,
`FindNthNodeClosestToCoors`, `RecordNodesClosestToCoors`, `RecordNodesInCircle`, `FindNodeClosestToCoorsFavourDirection`,
`FindNodeOrientationForCarPlacement`, `TakeWidthIntoAccountForWandering`, `UpdateStreaming`,
`MakeRequestForNodesToBeLoaded`, `HaveRequestedNodesBeenLoaded`, `IsWaterNodeNearby`, `AddNodeToNewInterior`,
`FindNearestExteriorNodeToInteriorNode`, `AddDynamicLinkBetween2Nodes`, `ReturnInteriorNodeIndex`,
`FindParkingNodeInArea`, `TestCoorsCloseness`, `SwitchRoadsOffInAreaForOneRegion`, `SwitchRoadsOffInArea`,
`SwitchPedRoadsOffInArea`, `LoadPathFindData(Int32)`, `CompleteNewInterior`, and the copies of
`CMaths::RecipSqrt`, `CVector2D::Normalise` and `CStreaming::RemovePathRegion`. 17 are drafts. `DoPathSearch` stays in asm.

**Learned:** nine of the drafts are moved functions (a `jmp` at their start in the cracked exe), and differ only in their
forms; `FindNextNodeWandering` has one patched 5-byte compare. #958's three base/index-only drafts (`AddInteriorLink`,
`LoadSceneForPathNodes`, `UnMarkAllRoadNodesAsDontWander`) are moved functions too. PC differs from Android here and there:
`FindNodeClosestToCoors` passes `bIgnoreInteriors` down where Android passes `false`, `FindNthNodeClosestToCoors` and
`RecordNodesClosestToCoors` pass `bIgnoreBetweenLevels` on, `FavourDirection` works out the distance before the direction,
`SwitchOffNodeAndNeighbours` tests `< 3`, the ped generator picks a node with `rand() >> 6` and halves the off-screen
chance with `& 1`, and the loader reads its counts with `RwStreamRead`. `UpdateStreaming` matched with Android's nested
clearing loops, which cl turns into `rep stosd`. `CLinkAddress` has Android's constructor, as `FindLinkBetweenNodes`
returns it through a hidden pointer. Four symptoms filed.

**Decided:** `420ac0`-`420b30` are carctrl.cpp's inline copies and `452f90`-`453e30` are pedpath.cpp (`CPedPath`) and
phones.cpp's inline copies, so they're left free rather than taken. `DoPathSearch` differs from Android's from its first
block (frame and `0x3a` bytes), so it's left in asm and released. `FindNodeCoorsForScript(CNodeAddress, bool *)` is a draft
compiled outside its `#ifdef`, as the `CVector2D::Normalise` and `RecipSqrt` copies are only emitted for it.

**Next:** `DoPathSearch`; the scheduling near-misses (`CalcRoadDensity`, `CalcDistToAnyConnectingLinks`,
`FindNodePairClosestToCoors`, `SetOneAdjacentNodeForThisNode`, the two script lookups) and the register allocation of
`GeneratePedCreationCoors`.
