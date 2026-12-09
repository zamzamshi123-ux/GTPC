# 2026-11-11: near-miss drafts in Game/Control (part a)

## Done

- Matched: SetOneAdjacentNodeForThisNode (450fb0), CreateDefendingGroup (4453d0) and GenerateOneEmergencyServicesCar
  (42b7d0) as written (42b7d0 needs the GenerateCarCreationCoors2 draft compiled, so that draft now sits outside
  NONMATCHING); ObjectInAngledAreaCheckCommand (4883f0, brackets round two CVector2D arguments); CSetPiece::Update
  (499a80) and ModifySpeed (41b980) and SteerAICarWithPhysicsFollowPath_Racing (435830) with brackets in header getters;
  DealWithBend_Racing (428040); DoneSettingUpConversation (43adb0); ProcessCommands1400To1499 (48eaa0);
  SteerAICarBlockingPlayerForwardAndBack (422b20, FAKEMATCH #1782).
- Closer: DragCarToPoint (42ec90, 137 to 30 bytes), ControlSubTask (46f800, 208 to 202).

## Learned

- Brackets inside a shared header getter's return can fix several functions at once and remove a local FAKEMATCH
  (symptom file of the same time).
- Several "near-miss" drafts already matched on main: try each with `--flags /DNONMATCHING` before anything else.

## Next

- JoinCarWithRoadSystem (42f5a0, 1 byte: a dead store's stack slot), sub_45d060 (5 bytes, one load order),
  GenerateCarCreationCoors2 (424210, register allocation), DragCarToPoint and ControlSubTask: see their comments.
