# Nothing after `order regs` lets a jump reach a block it couldn't reach at the reverse postorder

Family: flow

**Symptom:** the final CFG is the original's and only the block order differs. The original has a block that only the
first tests reach (an else arm reached by the function's first `je`) laid in the middle of the function, and ours has it
last. You look for a test or block that exists at the ordering and is folded later, so that the block was reached from
somewhere else when the order was taken.

**Try:** don't look after the ordering. In C2's back end (`107bb222`), after `order regs` (the call to `1075a093`) come
`107590a8`, `1070c094`, the jump optimiser `1075632d(0)` (no cross-jumps), the peepholes `10758484`, `10756f7a`, then
`10756ee4`: `1075632d(1)` (up to 17 rounds of `10755fcc`, cross-jumps on), the late layout pass `10761e35`, `1070bedb`
(labels at the same place, `same`) and `10761bf4` (labels nothing jumps to). Every jump that gets a new label goes through
`10707aa3`, and `tools/patch-c2.py` logs each of its callers, with an unknown one printed in hex. After the ordering
these are `skip`, `flags`, `thread`, `over`, `same`, `swap`, `invert`, `twin` and the merges (`sunk`, `tail`, `hoisted`).
All but the merges and `twin` only shorten a path, so the new label was already reachable from the jump. `over` also
turns a diamond with a one-instruction arm into straight code, and the optimiser deletes dead code. Threading before
the ordering (`retarget known`) also only shortens paths. So whatever the first tests reach at the end, they could
already reach at the reverse postorder. The walk takes their `je` first, so all of it is finished first and laid last.
The one way round is a copy kept by a merge, which takes the deleted copy's label. That needs a live copy of the arm on
another path at `order regs`, and nothing removes that live edge afterwards.

In `CRoadBlocks::GenerateRoadBlocks` (4629e0), hd3's evaluator gave either the draft's pre-layout order or another final
CFG for each of these:
- the outer test's result in a bool, a value merged from both arms, or a local copied from a constant, tested again at
  the Width arm's end (before or after the arm), with a `goto` to the else store or with a copy of the store and a `goto`
  to the script block;
- a `switch` on that bool;
- the arm in a `do { } while (--Once > 0)` that runs once;
- the loop bound tested again;
- a test at the end of the loop body that the else arm `goto`s into, where every body differs.

Each of these tests is in `order il` and either gone by `order regs`, folded by the optimiser as a value known in the then
arm, or still there in the final code (the loop bound, the shared test).
