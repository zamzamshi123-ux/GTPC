# A statement shared after an inner if/else delays that if's `sunk`, so a later arm's merge goes first

Folded into docs/decompiling.md#block-order-the-late-layout-pass-and-if-conversion on 2026-11-15.

Family: flow

**Symptom:** a chain of `if / else if / else` branches, each holding an inner `if/else`, ends in shared code. The
original moves one instruction of an early branch's arm to the END of a later branch's arm that falls into the shared
code (that arm's statements come out in an odd order, such as First, Third, Second), and the later branch's other arm
keeps its own copy of the assignment both arms make. Here the later branch's two copies of that assignment are merged
into one in front of the shared code instead, and the early arm keeps its instruction.

**Why** (read with the jump-list hook of 2026-11-14-2316): `merge sunk` runs at each unconditional `jmp` in
instruction order, in the jump optimiser's first pass. An early branch written as `if (a) {x; y;} else {x'; y';} z =
v;` gives its then-arm's `jmp` the inner if's join as target, the block holding `z = v` (empty when `v` is already in
the register). Its `sunk` is tried against that block (`-> 0`), and only then is the jump threaded on to the shared
code (`retarget same`); the walk doesn't come back to it in that pass. A later branch's arm, reached afterwards in the
same pass, already jumps straight to the shared code, so its `sunk` runs first and merges the two copies of its own
`z = ...` (`merge sunk n=1`). With the early branch's arm jumping straight to the shared code from the start, its
`sunk` comes first, takes the one instruction it shares with the fallen-into arm and moves it to the end of that arm;
the later arm's `sunk` then finds nothing (`-> 0`) and keeps its copy.

**Try:** write the join's assignment in each arm of the inner if (`{x; y; z = v;} else {x'; y'; z = v;}`) in the
early branch, and in the later branch whose arms keep their own copies. cl adds no store the source lacks, so an arm
that keeps its own copy of an assignment had it in the source. Matched `CWaterLevel::AddWaterLevelTriangle` (6e7d40):
432 bytes, from 67 off.
