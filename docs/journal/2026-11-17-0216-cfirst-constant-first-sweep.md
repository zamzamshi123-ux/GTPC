# 2026-11-17: constant-first sweep over the drafts and the test-shaped FAKEMATCHes

**Done:** `CGroupEventHandler::ComputeResponseLeaderEnteredCar` (5f8900) still matches without FAKEMATCH #2707's dead
debug-flag block: the first of its three `for (i = 0; i < CPedGroupMembership::LEADER; i++)` loops is written
`CPedGroupMembership::LEADER > i`. The tag stays, for the order alone (Android has the bound on the right, and libGTASA
unrolls the loops, so no row decides).

**Learned:** the constant-first form of #2983/#2986 also works as a numbering lever with no code of its own: a relational
integer compare turned round gives the same compare (cl 13 ranks the operands, #2375) but numbers the tree the other way,
and one or two of the three loops so written stand in for the dead block (all three don't). Symptom
`2026-11-17-0215-a-loop-bound-written-constant-first-renumbers-temporaries-with-no-code.md`.
Swept: every compare against a constant and every truth term in the 17 drafts (750 single flips; none closes, the only
gains are 80e270's 154 -> 148 masked with more bytes off and 457410's 281 -> 280), and 24 matched functions with pad or
dead-block FAKEMATCHes with the workaround dropped (only 5f8900 went back to 0). #2637's shade bit can't use it (the mask
is a returned value, every constant-first spelling folds the movzx), and #2625's IsWeaponFlagSet callers get closer but
don't match (67e7b0 2 masked, 609f80 10): the original's `shr ecx, 1; test cl, 1` is the bool getter's.

**Next:** CBike::ProcessControl's pad (#2345) wasn't swept (246 sites); 67e7b0's last 2 instructions with
`0 != (m_nFlags & WEAPONINFO_AIMWITHARM)`.
