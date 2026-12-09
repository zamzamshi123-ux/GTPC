# 2026-11-13: carctrl.cpp's GenerateCarCreationCoors2 (ch6)

**Done** (#27): `CCarCtrl::GenerateCarCreationCoors2` (424210, 2,768 bytes) matches and is accepted (FAKEMATCH #2129).

- The draft was 1045 bytes off: CurrentNode in esi for the original's ebp, and a copy at the node walk's end. The
  allocator's log had CurrentNode preferring ebp and not getting it, NewNode being live past `CurrentNode = NewNode;`.
  With `aNodesFoundSoFar[NodesFoundSoFar++] = NewNode;` ahead of the copy the two share ebp and everything matches.
- It calls `CCarPathLink::GetCoors` out of line (420a60), so pathfind.h now declares it for the matching build too, not
  only under NONMATCHING. That's 5 more symbols ahead of everything that includes pathfind.h.

**Learned** (docs/symptoms/2026-11-13-0459-*): a copy's source used after the copy keeps the two apart; the `prefer:`
line of the allocator's log shows it.

**Decided:** the header change stays, as the function can't match without the declaration. With it `build.py` doesn't
end in `matches`: 16 bytes differ, all in three functions kept by symbol-number pins, and nothing else. They are
`CStats::ConstructStatLine` (55a570, Stats.cpp's pad, 3 bytes), `CPedGroupDefaultTaskAllocatorChat::AllocateDefaultTask`
(5f8140, PedGroup.cpp's pad, 9 bytes) and `CCam::Process_DW_HeliChaseCam` (51a740, 4 bytes: `extern gHCM`'s number goes
from 19 to 24 mod 64, and #2103's window is 0-2 and 7-19). The pads are the maintainer's, so they're left as they are.

**Next:** `GenerateOneRandomCar` (430050) uses the same `GetCoors`; its draft is untouched.
