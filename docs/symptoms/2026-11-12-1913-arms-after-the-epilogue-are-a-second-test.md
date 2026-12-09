# Arms placed after the join's epilogue are a second test of the first arm's condition

Folded into docs/decompiling.md#the-block-layout on 2026-11-15.

Family: flow

**Symptom:** an `if / else if` chain whose arms all end at a shared block (here a buffer refill that ends the
function). In the original the FIRST arm falls straight into the shared block, and the remaining arms sit after its
epilogue, each ending in a `jmp` back up to it. cl gives source order instead: every arm in turn, the shared block after
the last one, the first arm jumping forward over the others. Same instructions otherwise. Seen in
`CAEStreamingChannel::Service` (4f2550): the starved arm, then the refill, then the silenced, switching, refill and
finishing arms. An earlier pass had already ruled out nested if/else, early returns, the test turned round, a switch on
the status and a copy of the refill in each arm, and every polarity/nesting of the four tests (36 forms) kept the order.

**Try:** let the first arm set a local flag and put the other arms in `if (!flag) { ... }` after it. cl threads the
flag's constant value, so its second test costs nothing, and the other arms' blocks come after the shared block. That
matched 4f2550 from 102 differing instructions. Where the flag is set doesn't matter (top or end of the arm, or a true
flag cleared there). A second test of the member itself (`if (m_trackStatus != STARVED)`) isn't threaded: cl keeps the
compare (30 off). In a small function (`IsEnvirinmentMappingSupprted`, 5d8980) cl folds such flags away. It's #2034's
"test the flag twice" for a whole if-else chain, and complements it: there the threaded arm lands inside a later loop.
To find such drafts, look for `jmp` back up to the block right after an earlier arm, or use the scan in
`/home/owner/.cache/gtasa-pc/helpers/brt/` (tier B/D in `nearmiss/branch-only.txt`).
