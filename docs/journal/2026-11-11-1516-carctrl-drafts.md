# carctrl.cpp's drafts (#27)

**Done:** of carctrl.cpp's 23 drafts, three match: `SteerAIHeliToKeepEntityInView` (42aeb0, FAKEMATCH #1696, two extra
locals beside Android's unused `ThrottleExtra`), `SlowCarDownForOtherCar` (42d0e0, Android's order of the two matrix
reads, once `TestCollisionBetween2MovingRects` is compiled), and `SteerAICarWithPhysics` (437c20: Android's
`HandBrake = false` in the wait branch, which the draft had dropped, then the steer angle set before the handbrake and
`SteerAngle = GasPedal = 0.0f` in the wait branch as the other cases write it). Closer: `GenerateCarCreationCoors2`
(the speed test joins the big-road condition: 1059 to 1049 bytes; with three dummy locals only CurrentNode's register and
the loop's end differ, 494) and `GenerateOneEmergencyServicesCar` (`== true` dropped, 48 to 45; its stack layout now
matches, so only x87 scheduling is left).

**Learned:** re-trying Android's text pays even where a draft's comment says it was tried: the headers have moved since
(437c20 went from 1300 differing bytes to a match). A match can need several drafts compiled above it, and only together
(docs/symptoms/2026-11-11-1516-*). `GenerateOneRandomCar` went from 5725 to 3875 differing bytes by merging main alone.

**Tools:** the helpers used are under the worktree's `build/c27/` (not committed): `vt.py` runs source variants of one
draft (substitutions inside the function) with `/DNONMATCHING`; `probe.py` adds 0..N dummy valued locals; `cb.py` compiles
one draft block at a time and compares a function without NONMATCHING; `bis.py` compiles a chosen set of blocks (and
headers' NONMATCHING blocks) for the leave-one-out.

**Next:** `JoinCarWithRoadSystem` (42f5a0) is 1 byte off (a dead store's stack slot), `DealWithBend_Racing` (428040) 7
and `FindLinksToGoWithTheseNodes` (42b470) 10 (both one x87/integer scheduling swap), `FindNodesThisCarIsNearestTo`
(42bd20) 23. None moved with dummy locals. The rest are register allocation and tail merges, as their comments say.
