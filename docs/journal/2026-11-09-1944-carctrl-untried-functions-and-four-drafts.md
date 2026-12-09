# carctrl.cpp: the untried functions and four old drafts (#27)

**Done.** Every function of the chunk that hadn't been tried is now written, and four old drafts match:

- **Match:** `FindPercDependingOnDistToLink` (422620), `GetAIHeliToAttackPlayer` (42f3c0), `SteerAICarTowardsPointInEscort` (4336d0), `SteerAICarWithPhysics_OnlyMission` (436a90), and `sub_421110`, which is `CVehicleModelInfo::GetVehicleClass`'s out-of-line copy.
- **New drafts:** `GenerateOneRandomCar` (430050), the three `PickNextNode*` (426ef0, 427740, 42de80), `DealWithBend_Racing` (428040, 7 bytes off), `DragCarToPoint` (42ec90, scheduling only), `SteerAICarWithPhysicsFollowPath` (434900, x87 scheduling only) and `SteerAICarWithPhysicsFollowPath_Racing` (435830).
- **Left in asm:** `dummy_421120`, which is `IncreaseNumTimesUsed`'s copy. Only the draft calls it, so the matching build never emits it.

**Learned:**
- **The x-term swap.** It follows the count of valued locals. For 422620 and 42f3c0 it took exactly two more: probes with `int ddN = 0; ddN++;` showed that +2 or +6 match. Both are FAKEMATCH #1328. See `docs/symptoms/2026-11-09-1505-*`.
- **Case order.** Writing a switch's cases in the order the jump table lays out their bodies keeps identical bodies apart (436a90). See `docs/symptoms/2026-11-08-1213-identical-case-bodies-*`.
- **Inline weights.** A `while (true) { if (..) break; }` link search changes the inlining of everything after it. See `docs/symptoms/2026-11-09-1834-*`.
- **Branch merging.** A store shared by every branch and placed last lets the branches merge into the else. See `docs/symptoms/2026-11-09-1903-*`.
- **Header declarations move matched functions elsewhere:**
  - Adding `MADDRIVERS_CHEAT` to cheat.h, together with gamelogic.h's `gbLARiots_NoPoliceCars` extern, moved `CStats::ConstructStatLine` (55a780) by 3 bytes. That only showed up after merging main. Each one alone was not enough to fix it.
  - Members added to `CAutoPilot`, `CCarPathLink` or `CVehicleModelInfo` move 4c27d4.
  - All of these additions are declared only under `NONMATCHING`, since only drafts use them.

**Decided:** I worked through the functions with sequential helper agents, one group each, so that no single context had to hold several 2-8 KB functions.

**Next:**
- The PickNextNode*, FollowPath and GenerateOneRandomCar drafts are off in register, slot or x87 scheduling only. Each draft's comment says where.
- `DealWithBend_Racing` is the closest: one `lea` is scheduled before a store.
