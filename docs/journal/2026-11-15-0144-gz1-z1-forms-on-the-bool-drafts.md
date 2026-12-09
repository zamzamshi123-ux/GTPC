# 2026-11-15: gz1, the ninth pass's Z1 forms on the bool drafts, Z5 sites, Z6 retries

**Done**
- `COccluder::ProcessOneOccluder` (71e5d0, #308) matches: the twelve face tests as an if nested in an if
  (`(a ^ b) && ProcessLineSegment(...)` kept a byte in `al` across tests, 13 masked), then without the bracket round
  `GetRotX()`'s lone call (the EH state store's place). A ternary works too; libGTASA can't tell them apart.
- `CGameLogic::Update` (442ad0) and `ResetStuffUponResurrection`: Android's function-like `RADTODEG(x)` (defined in its
  gamelogic.cpp, as FileLoader.cpp does) for `* RADTODEG`; solo84's line-diff reading. Still match.
- `CGangWars::Update`: Android's `bIsPlayerOnAMission = CTheScripts::IsPlayerOnAMission();` for the if/else; the bool8
  to bool conversion gives the setne. Still matches.
- `CPedAcquaintanceScanner::AddAcquaintanceEvent` (606ba0) 42 -> 39 masked with `default: bAdded = false; break;`.

**Learned**
- Z1a doesn't carry over to 606ba0: `__forceinline` on BadlyLit's constructor also expands it in `CloneEditable`
  (5ff2e0), which the original calls out of line; placement of the definition doesn't matter. With the keyword as an
  experiment, the default arm's store takes 606ba0 to 0, so the only gap there is the inline verdict.
- Symptoms 2026-11-15-0141, -0142, -0143.

**Not moved**
- 5f5a30 (16, term order; its blocks are the DWARF's), 710d50 (12, scheduling; PC-only), 4165b0 (30; Z1's return forms
  are all worse): notes in their comments.
- Z6: the three carctrl count tags (#2518 SteerAIHeliTowardsTargetCoors, #1328 GetAIHeliToAttackPlayer, #2104
  PickNextNodeToFollowPath) are still needed after the GetPosition switch (each breaks its function without them).
