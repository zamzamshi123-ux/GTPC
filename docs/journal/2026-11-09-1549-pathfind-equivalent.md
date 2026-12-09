# 2026-11-09: Seventeen CPathFind drafts as equivalent (#25)

**Done:** recorded with `--equivalent`: `These2NodesAreAdjacent` (44d230), `ThisNodeWillLeadIntoADeadEnd` (44d310),
`UnMarkAllRoadNodesAsDontWander` (44d400), `CAutomobile::HasCarStoppedBecauseOfLight` (44d520), `LoadSceneForPathNodes`
(44de00), `AddInteriorLink` (44ded0), `RemoveInteriorLinks` (44df60), `AddDynamicLinkBetween2Nodes_For1Node` (44e000),
`RemoveInterior` (44e1a0), `CountNeighboursToBeSwitchedOff` (4504f0), `MarkRoadNodeAsDontWander` (450560), `Shutdown`
(450950), `FindLinkBetweenNodes` (451350), `FindNextNodeWandering` (451b70, the one patched compare), `Find2NodesForCarCreation`
(452090), `SwitchOffNodeAndNeighbours` (452160) and `LoadPathFindData(RwStream *, int)` (4529f0). Their comments already
said only the crack's forms differed; the compare agrees. Source unchanged but for leaving `NONMATCHING`.

**Left:** the near-miss drafts (`GeneratePedCreationCoors` and the rest #1013 and #1056 list), as before.
