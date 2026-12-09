# Near-miss vehicle drafts, second pass

Game/Vehicles drafts scoring 0.70-0.95 (after #1785). Five now match:

- `CTrain::FindCoorsFromPositionOnTrack` (6f59e0): parentheses round train.h's `CTrainNode::GetCoorsX/Y/Z` returns, then
  Android's text.
- `CHeli::TestSniperCollision` (6c6890): Android's distance test, and GetRandomTrueFalse's result in a bool local
  (FAKEMATCH #1793; the if/return form of the getter in General.h also matches it but breaks 355 bytes elsewhere).
- `CCarGenerator::Setup` (6f2e50): `bWaitUntilFarFromPlayer = false` after NextGen's timer read keeps its own byte store;
  a one-move-at-a-time statement-order search did the rest.
- `CCarGenerator::CheckForBlockage` (6f32e0): parentheses round cargen.h's GetX/Y/Z returns and Android's
  `CModelInfo::GetColModel(CarModel)`; `CheckIfWithinRangeOfAnyPlayers` no longer needs its written-out coordinates.
- `CVehicle::FireHeatSeakingMissile` (6e05c0): Android's text as it is.

Closer: CBike::ProcessControl 46 to 40 instructions, RenderWakeSegment 81 to 79, RenderHighDetailWaterRectangle_OneLayer
61 to 58. Unmoved: FindExactWord (2 bytes, a register), AddWaterLevelTriangle, RenderBoatWakes, CHeli::ProcessControl,
DoHeadLightBeam, DoVehicleLights, MakeTyresMuddySectorList, SplitWaterTriangleAlongYLine; DEGTORAD in CBike's and
CPlane's angle sites changed nothing (they were already bracketed). The far ones (CAutomobile::PreRender, FlyingControl)
weren't tried.

The ND=1 mode added to the parentheses search scores by normalised instructions first; a compile error must score high
(an early version kept a broken comma expression). Helpers: `/home/owner/.cache/gtasa-pc/helpers/nvh2/` (pg.py with ND,
order.py statement-order climb, hv.py header variants, probe2.py).
