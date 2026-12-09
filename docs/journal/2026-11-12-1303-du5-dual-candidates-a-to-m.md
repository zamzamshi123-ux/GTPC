# du5: rewritten drafts in Game/A* to Game/M* against Steam

**Done:**

- `46f800`, script10.cpp's copy of `CTaskComplexSeekEntity<CEntitySeekPosCalculatorStandard>::ControlSubTask`: du4's
  in-water change (`if (bIsInWater) pBoatStandingOn = NULL; else { search }`) and creating TASK_FINISHED's subtask in
  the tired branch's else, as TaskGoTo.cpp's copy does, give the compact exe's bytes outright with cl 13 and Steam's
  474f90 (certain) with VC10. The fifth inlined CreateSubTask is what gave the go-to-point task EH state 0x2a. Accepted
  as matching, as cl 13 matches byte for byte.
- `4619c0 CreateRoadBlockBetween2Points`: both frames are right once the barriers' matrix is written member by member
  (symptom 1301). VC10 is 48 bytes off Steam, all fadd operand orders; cl 13 is about 90 instructions off. Also the
  AutoPilot lanes stored OldLane first and bNeverUseSmallerRemovalRange set after the AutoPilot fields, which cl 13's
  store order gives and VC10 doesn't mind. The cars' z adjustment can't satisfy both compilers (symptom 1302).
- `4629e0 GenerateRoadBlocks`: both originals test GetRoadBlockNodeInfo with `test al, al` and compare
  `ListNode != ListNode2` that way round; cl 13 went from 427 instructions off to 176. The layout (the function's tail
  placed after the pNode->Width branch) is the same in Steam, so it's the source's, but inverting the branch made it
  worse.
- `4c0bd0 CEventHandler::ComputeVehiclePotentialCollisionResponse`: setting the min-avoid branch's chances in the order
  both originals store them takes VC10 from 1360 bytes off Steam's 4ca0b0 (certain) to 4, in one dot product's operand
  order. cl 13 still lays the min-avoid branch out in line.

**Learned:** VC10 and cl 13 agreeing on a frame is a strong lead even when the instructions around it are far off
(4619c0). They can also disagree on a float expression's order (symptom 1302), so the agreement rule only goes one way.

**Decided:** left, with reasons:

- `587000 CRadar::DrawEntityBlip`: VC10 matches; cl 13's 15 bytes are the scheduling of two pushes around `fcos`, which
  du3 and nr2 tried many forms on. Not changed.
- `496760`, script9.cpp's copy of ControlSubTask: not in config/rewritten.csv, so not dual work, and #70 is zyqvolt's.
- `5b6170 LoadCdDirectory`: zsrv's (gp3b) claim. The rest of the area is claimed (carai, carctrl, Collision, Camera,
  script handlers, script11, Events.cpp) or off by hundreds of bytes on VC10's side (`457410`, `4c4570`, `52fe10`,
  `557530`, `56f8d0`); du1 and du3 left `45c4b0`, `486720`, `492cb0`, `4cad90`, `51cc30` and `566140` with reasons.

**Next:** 4c0bd0's dot product and min-avoid layout; 4619c0's fadd orders; 4629e0's layout. `545980 ApplyFriction`
(75 instructions on VC10, but only `likely`), `583b40 DisplayThisBlip` and `588880 CHud::ReInitialise` (likely, about
100) are the nearest unworked ones.
