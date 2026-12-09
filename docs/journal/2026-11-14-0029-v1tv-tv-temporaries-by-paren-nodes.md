# 2026-11-14: tv temporaries moved by paren nodes (v1tv)

**Done.** Four drafts from the FIFTH PASS V1 list, worked with the commute log (`logging-cl.py ... /d2Fg<log>`, a variant
runner that prints a function's commute lines and try-func's verdict per variant: `build/v1tv/lv.py` in the worktree,
copied to helpers/v1tv/).

| Function | Result |
|---|---|
| `CAESoundManager::Service` (4f0000) | MATCH. Brackets round the paused loop's two frequency products: +2 on every tv (FAKEMATCH #2340). |
| `CBike::ProcessControl` (6b9250) | MATCH. A bracket in the static-frames test splits m_fBarSteerAngle's tv from m_fTurnMass's (tie, so source order), plus 8 unused `int32` locals for fDotProd's x term and the length (FAKEMATCH #2345). Only 8 locals work. |
| `CMenuManager::PrintMap` (575130) | Unchanged, 8 masked instructions. The CRect's last two products need 12 fewer C2 temporaries ahead of the loop (tv1550 -> 1538) or 24 more front-end symbols. One added bracket takes the tvs over a pool boundary (+33). |
| `CCustomRoadsignMgr::CreateRoadsignAtomicA` (6feda0) | Unchanged, 16 bytes. 39-46 `float fDummy = 0.0f; fDummy++;` locals match (one more tv pool); 0-48 unused ints do nothing. |

**Learned.** docs/symptoms/2026-11-14-0029-*: a float paren node made anywhere ahead of C2's numbering moves the tvs by
one. Whether one tv or both move depends on where the bracket is: for loop strength reduction (Service) it's after the
whole function, and for address temporaries it's roughly source order (ProcessControl). A rank tie keeps the source order.
Removing a redundant float bracket (`(MAP_OFFSET_X - 140.0f) - ScreenPos.x`) moves them by -1 with identical code, so
counts can go down too. Float `++` dummies add whole tv pools, where int dummies don't.

**Next.** For 6feda0 and PrintMap, look for statements that make many C2 temporaries (a pool of 32) ahead of the loop,
or remove that many. A natural source for #2340's two paren nodes and #2345's eight symbols is still unknown.
