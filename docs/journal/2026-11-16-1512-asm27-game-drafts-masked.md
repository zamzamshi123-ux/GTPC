# 2026-11-16: asm27, the game's large drafts read with registers and slots masked

**Done.** I applied asm26's first step (#2856) to the game's large drafts: diff against the exe with every register
name as one token and every `[esp+n]` as one slot token. The script is a cl 13 version of asm26's nd.py: it compiles
through `try-func.py --draft --keep` and reads the object.

- `CCarCtrl::PickNextNodeRandomly` (42de80): 282 -> 272 masked. Two statement differences, both compare operand
  orders, and libGTASA's pathfind.h columns back them: Android's `Node1 == CurrNode` in the three loops, and
  `FromNode != / == NewNode` in loops 2 and 3 and at the turn-around, where Android's text has NewNode first. Still a
  draft. Left: loop 1's dword load of CurrNode, shared with the call's push; FoundNewLink in bp; one store schedule;
  and the long-link test's x87 order.
- `CCustomCarEnvMapPipeline::CustomPipeRenderCB` (5d9900): 53 masked, 22 with the helpers kept out of line as a probe.
  No statement differences: bSpecMap in memory and the ebx zero (w16a's requirement), plus the inlining that needs the
  helpers' own unit.
- `CVehicle::DoVehicleLights` (6e1a60): 24 masked. No statement differences, only lightFxId1's and dotProd's ranges
  (x6e's requirement).
- `CMenuManager::PrintMap` (575130): 10 masked. No statement differences, only x57's two products' operand rank.
- `CPickup::Update` (457410), taken once #2859 merged: 269 masked. No statement differences: 370 is in ebx in the
  original, and the rest is where `this` and &pObject live.
- `CTaskUtilityLineUpPedWithCar::ProcessPed` (6513a0), released by dB: 55 masked, 33 of them the EH table. No
  statement differences: the push order, the DotProduct's x87 order, and EH state 4 in ebx.
- `CPedGeometryAnalyser::ComputeEntityBoundingBoxCornersUncached` (5f1fa0) and `CPlayerPed::FindWeaponLockOnTarget`
  (60dc50), taken once #2861 merged: 34 and 32 masked. No statement differences: the MainVecPerp negation's place and
  the corners' store schedule; the zero pushes, the tag's square-sum order and the last store after the pops.

**Learned:** symptom 2026-11-16-1512. cl keeps an equality compare's operand order, and an inlined operator's
libGTASA columns say which load is `this`. So a flipped `cmp` in the masked diff is a source order that the columns
can settle.

**Skipped:**
- Live claims: 629920 (f62); 63e990 and 6d85f0 (dC); and 527fa0 (cam5).

**Next:** once those claims are released, run the masked diff on the skipped drafts. Then check every inlined
operator compare in the other drafts against libGTASA's columns.
