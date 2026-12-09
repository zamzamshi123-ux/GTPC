# Spellings with the same CFG give the same block order at `order regs`

Family: flow

**Symptom:** a function whose CFG and block bodies are already the original's, and only the block order differs.
Rewriting its control flow by hand (an if/else inverted, `continue` against nesting, a `for` as a `while`, a
`for (;;)` with `break` or `goto`s, a test's result in a bool, a `do { } while (0)` with `break`, the outer test nested,
as an else-if chain, a `switch` on it, `goto` to the else arm) keeps giving the same order.

**Try:** don't. In 4629e0 (`CRoadBlocks::GenerateRoadBlocks`) a generator wrote 2074 distinct texts from 15 such
knobs, and each was compiled with the stock C2 and the NOLAYOUT copy (the late pass nopped, docs/decompiling.md, the
late layout pass). The 381 whose final CFG and bodies were still the original's all had the same pre-layout block
list. The only other one (111 texts) came from the script block's distance test inverted, which reordered only that
block's own pieces. So the reverse postorder at `order regs` depends on the CFG and on which side of each `jcc` is
its target, and the front end gives every one of these spellings the same of both. Only code that is still there at
the ordering and gone in the final CFG can move a block: a test or edge that threading or the jump optimiser removes
later, or a copy that cross-jumping merges. The search scripts are in the 2026-11-17 hd3 journal entry.
