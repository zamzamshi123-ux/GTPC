# The inline weight is the cost scaled by the call block's frequency, and a `for` leaks its loop onto what follows

Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-14.

Family: calls

**Symptom:** the original calls a function where cl inlines it (or the reverse), the logging compiler's `weighted` is
under `inlT=74` at every site, and no nesting of `if`s moves it. `CPedPath::CalcPedRoute` (453690): eight
`PossiblyAddThisNode` calls at `weighted=55-56` with `early=83`, 1833 bytes off.

**Try:** read `weighted` as a frequency. C2 computes it (107717f0-1077181c) as `(early * 100000000 / frequency +
2 * early) / 3`, where `frequency` is its static estimate for the call's block, about 1e8 at the function's top. So
`weighted` runs from `early * 2/3` (a block it thinks very hot: 55 for 83, a floor nothing in the call's own block
can lift) up through `early` (the top level) and beyond for cold blocks. Measured with a scratch callee (frequency
relative to the top level, from `3 * weighted / early - 2`):

| the call is | frequency |
|---|---|
| under one `if`, or after `if (c) return;` | 0.7 |
| under two `if`s, `if (a && b)`, or after two returns or `if (a \|\| b) return;` | 0.45 |
| in a `while` or a goto loop / a `do` / a `for` with an increment | 5.5 to 7 / 6 to 8 / 3.6 to 4.5 |
| in two loops | 14 to 26 |
| after a `while`, a `do`, a `for (;;)` or a `for` with no increment expression | 1 (nothing) |
| **after a `for (init; cond; inc)`**, at any distance, nested or not | 4.5, as if still inside it |
| after two such `for`s one after the other / three | 14 / 26 |
| after `if (c) { for ... }` | 2.7 (half of each path) |
| in a loop whose condition has two tests (`p && !Done`; measured in CalcPedRoute only) | about half the loop's |

So every `for` with an increment ahead of a call makes it likelier to inline, a call right after one weighs about half
(`AdvanceCurrentScanCode` 78 without the node loop ahead of it, 38 with), and a function whose calls must stay calls
can't have such `for`s before them. In `CalcPedRoute` the node-clearing `for` stays (the original inlines
`AdvanceCurrentScanCode` after it), the sector and `aDistList` loops as `while` give the sites 64/74, and `!Done` in
the inner search loop's condition, `for (p = ...; p && !Done; p = p->pNext)`, gives 74/87: all eight are calls, and
the function went to 519 bytes, then matched with the other findings of 2026-11-13-0801. The `while` forms are a
FAKEMATCH (#2181), as Android has `for`s. An earlier pass had found the `while` forms by sweeping loop shapes; the
formula says why, and what else to try (an exit test, a level of `if`, a loop form) and by how much.
