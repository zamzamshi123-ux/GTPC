# 2026-11-14: solo11, game drafts against the original's DWARF and line table (part 2)

**Done.** Carried on from part 1 (2026-11-14-0233) and wrote two scratch scripts to scan every game draft with a
libGTASA.so symbol: one compares each DWARF local's block depth with the draft's brace depth at its declaration, the
other compares the function's first-level inlined calls with the draft's calls. A local in a block the draft doesn't
have found 62e540 in part 1. Most other hits are for-loop scopes, switch cases or mobile-only code.

| Function | What the debug info showed | Result |
|---|---|---|
| `CTaskComplexAvoidOtherPedWhileWandering::ComputeAvoidSphere` (672080) | `pPed` loaded from the slot at 3773:24, and the found arm loads the slot again at 3776:28 (the reload after AreInSameGroup) | Matches with the load first, an if/else and the arm reading the slot again |
| `CGroupEventHandler::ComputeResponseLeaderEnteredCar` (5f8900) | No GetLeader inlined at pLastFollower (1790) | `pLastFollower = pLeader` is worse (237 against 221): the PC reads it again. No change |
| `CPlayerPed::FindWeaponLockOnTarget` (60dc50) | Android's is the mobile rewrite; block-level fWeaponRange locals in the object and vehicle loops | No change (126 bytes) |
| `CTaskComplexFollowPedFootsteps::ControlSubTask` (695090) | `i` is the loop's own (1183), as Android's | Already tried there (it loses the ebx 1); no change |
| `CRadar::DrawBlips`, `CHud::DrawRadar`, `CPedAttractorManager::RestoreStuffFromMem` | Mobile code (widgets, SArray) | Not comparable |

Checked with r15c clang: a for-scoped counter gets a lexical block of its own even when it's `= const 0` (unrolled),
and a function-level one doesn't, so Trailer's single function-level `int16 i` (part 1) holds.

**Learned.** docs/symptoms/2026-11-14-0248-*: a reload row after a call means the arm reads the slot again.

**Next.** The rest of the drafts with the line table, statement by statement, where the scripts find nothing.
