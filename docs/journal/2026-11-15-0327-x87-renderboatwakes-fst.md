# 2026-11-15: RenderBoatWakes matches; the last `fst` was a neighbouring statement (x87)

**Goal:** the one x87 difference #2564 left in 6ed9a0 `CWaterLevel::RenderBoatWakes` (the original stores vec2dDirB.y
with `fst` and multiplies it from the stack, ours writes `fstp; fld`), then the other drafts whose comments name an
x87 difference.

**RenderBoatWakes:** vec2dDirB's members are `x87 memory` in our build (weight -4), so #2481's keep-or-spill verdicts
aren't involved, and they're the same whichever form is compiled. The logging compiler's `sched node` lines already
show `fst` (or `fstp` and `fld`), so the choice comes before scheduling: cl writes `fst` for a store followed directly
by a load of the same location. Android's `bRenderSegment = true;` sits between `vec2dDirB.y = ...;` and the length
test, so the store and the test's first read of `.y` aren't neighbours; with the flag set at the top of the loop body
(or between the x and y stores) the function matches. libGTASA has no row for the flag (clang keeps it in a register),
so the line table can't place it; the top of the body is the more natural of the two places that match.
In the matching build the function only matches with `RenderWakeSegment`'s body in the file: when the callee is under
`#ifdef NONMATCHING`, cl doesn't know that it never reads its width reference, and the frame changes (#2173's effect).
`RenderWakeSegment` (6ea260) stays a draft but is now compiled outside the `#ifdef`, as in AnimManager.cpp and others.
Symptom: 2026-11-15-0317-*.

**6d05e0 CalculateDriveAcceleration (lead from #2568):** no change. With Android's gear fraction kept in fMult and
fMult set again at the end of the third arm (with the declaration's 1.0f) the code is the draft's (7 masked). Android's
arrangement (fraction in fMult, `fMult = 1.0f` after the chain) is 12-13; `fMult = 1.0f` at the end of each arm 12;
both `||` forms (`gears == 1 || gear < 1` with a nested if/else, and the reverse test) 15, as the defs become `fld 1.0f`
in each arm and are sunk into the join. None puts the spilled 1.0f's store into the first two arms.

**4e2ee0 CAEPedAudioEntity::Service:** not the store/load neighbour effect: an integer statement between
`fRatio = fForwardSpeed;` and the bike clamp leaves `fst; fcomp st(1)` as it is, so the clamp reads a forwarded
fForwardSpeed (6 masked against 5). An if/else clamp with nothing between is 10.

**Others:** a diff scan of all 79 game drafts for `fst`/`fstp` hunks found no other close draft whose difference is a
store and reload of one location (45f380 has one, but is 397 instructions off); the remaining x87-named drafts (575130, 6feda0, 723750, 6669d0, 738b20, 527fa0) differ
mainly in temporary numbering, inlining or frame layout, and the rest were claimed in the last six hours.
