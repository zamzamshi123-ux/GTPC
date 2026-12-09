# Every comparison turned round, one at a time, finds the `if`s whose spelling the loops under them show

Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-15.

Family: loops

**Symptom:** a long function of `if (a < b) for (ascending) else for (descending)` blocks is hundreds of instructions
off, and reading for which `if` the original wrote as `b > a` (2026-11-13-0437: after `b > a` only the ascending loop
loses its entry test) has to be done block by block against a diff that no longer lines up after the first one.
`CWorld::ProcessLineOfSight` (56ba00): 2841 bytes, 382 differing instructions of a sequence diff, after three passes
by hand.

**Try:** generate them. For every `if`, `while` and `for` condition of the draft, each comparison with its operands
exchanged (`a < b` as `b > a`, `==` and `!=` too), one variant each, every variant compiled alone and ranked by the
differing instructions of a sequence diff (jump targets and addresses normalised), not by bytes; then the ones that
lower the count added one after another, best first, keeping each that lowers it again. 31 variants for 56ba00, 14
lower it, and three of them together (`nEndX > nStartX` over the row's loops, `LastYTile > CurrentYTile` over both
last columns') take it from 382 to 140, 50 with stack slots and loop padding masked, each agreeing with the
original's entry tests. The byte count went the other way, 2841 to 4240, as the rest no longer lines up: a sweep
ranked by bytes throws these away. Over all the game's drafts (ch23, 2026-11-13): 1967 such variants, 1797 compile,
592 move a draft, 17 lower its count, and this function and `CWaterLevel::SplitWaterTriangleAlongYLine` (6ee5a0,
`if (Y3 > Y1)` as `Y1 < Y3`, 247 to 178, not ours to edit) are the two that move a long way. What it doesn't reach:
a block that keeps BOTH entry tests (56ba00's first column, `cmp ebp, eax; jle; cmp eax, ebp; jg`), which none of the
32 spellings of that block gives (the `if` either way, each loop on its own variable or the `if`'s, each loop test
either way).
