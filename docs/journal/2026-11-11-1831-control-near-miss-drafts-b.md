# 2026-11-11: Game/Control near-miss drafts (second half)

**Done:** of the 16 drafts on the list, 14 match or are dual, plus three more Locate commands with the same fix:

- Matched as written, with no source change: `FindLinksToGoWithTheseNodes` 42b470, `FindNodesThisCarIsNearestTo`
  42bd20, `GeneratePedCreationCoors_Interior` 44eca0, `CalcRoadDensity` 44efc0, `CalcDistToAnyConnectingLinks` 44f190.
  Header changes merged since the drafts were written moved them. Re-check old drafts with `try-func` before working on
  them.
- Parentheses round the orientation's whole right-hand side: `FindNodePairClosestToCoors` 44fee0, the two-node
  `FindNodeCoorsForScript` 450780 (its Width compare's `mov al` went too).
- Parentheses round vec1To2's y difference: `CharInAngledAreaCheckCommand` 487f60.
- Parentheses round the y + depth argument in both HighlightImportantArea calls: `LocateCarCommand` 487a20,
  `LocateCharCharCommand` 4870f0, and also `LocateCharCommand` 486d80, `LocateCharCarCommand` 487420 and
  `LocateCharObjectCommand` 487720 (symptom 2026-11-11-1825).
- Without Android's dead `bDoLightEffect`/`bShine` locals: `DoPickUpEffects` 455720.
- `return;` in place of the outer switch's last `break;`, plus parentheses in two DistanceSqr sums: `CGarage::Update`
  44aa50 (3536 bytes to 0; added to symptom 2026-11-11-1509).
- `TellGangMembersTo` 444530 recorded as dual after #1773.

**Left:** `CreatePickupCoorsCloseToCoors` 458a80 (41 bytes, Temp2's copy order), `CStuckCarCheck::Process` 465680
(48 bytes, the returned CVector's copy scheduled before the bSuccess read) and `CCarAI::UpdateCarAI` 41da30 (139
bytes, x-term operand pairing). Their comments list what was tried.

**Learned:** a coordinate search (per-site forms, keep the best, then the next site) found the garage's two
DistanceSqr fixes where single-site searches didn't, because the sites interact. Scripts in `build/nm/` of the
worktree (`gg2.py`, `gc.py`, `vnd.py`).
