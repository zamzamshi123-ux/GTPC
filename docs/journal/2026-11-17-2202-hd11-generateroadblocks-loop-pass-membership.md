# 2026-11-17: hd11, GenerateRoadBlocks (4629e0): the loop pass's membership rule (notes only)

**Done:** for `CRoadBlocks::GenerateRoadBlocks` (4629e0, #54), read cl 13's loop pass (`1070ce76`) far enough to state
which blocks it keeps in a loop's span. hd9's per-pass order hooks were extended with one hook before each call inside
`1070ce76` and inside `1071c796` (scratch copy of `tools/patch-c2.py`). They showed which callee moves hd9's probe store:
`107408e1`, the mover, which `107409fc` calls for each loop. I then read the loop finder `107402f9`, its membership walks
`10740698` and `1077eeb1`, the irreducible check `1077ee39`, and the edge-block inserter `10778a1c`.

**Learned:**
- **Membership** (docs/symptoms/2026-11-17-2202-*). A header H has a predecessor that it dominates (`+90h` bit
  vectors) and that's numbered at or after it. The latch is H's highest-numbered predecessor. The members are the
  blocks that reach the latch backwards without passing H's layout predecessor (the preheader made for entries that
  jump to H). Dominance isn't checked. An irreducible loop takes the blocks between H's and the latch's numbers that
  reach the latch. Loops flagged 4 (a function flag, and a block with `+0A8h` set in the span) are left alone.
- **The move.** Each run of non-members between H and the latch goes after the latch. Nothing is ever moved into a span.
  So a block that can't reach the latch is never kept inside the span, whatever the dominance or the edges into it.
- **What that means for 4629e0.** The original has the script road block in the node loop's span, and its create block
  only reaches the destructors, so it was never a member. It is the loop's exit target too, so the reverse postorder
  lays it after the latch. The place therefore comes after `order regs`, through rb1's jump-only J and the late pull or
  move. An edge removed late is only needed for J: to be laid after the Width arm, J has to reach the latch at
  `1071c3bd`'s run and lose that edge after `order regs`. Of the late rules, only `flags` (a jcc sent past a jcc decided
  by the same flags) and `over` drop an edge to a block that stays.
- **Edge blocks.** `1071c796` runs `1071ca07`, `1071c817`, `10722795` and `1072311b`. The last two add the new blocks,
  through `10778a1c`, which puts each one immediately before its target. On the draft, the block on the outer tests'
  edge sits right before the store (it's gone when the outer test is a single test), so an edge block can't be J.

**Tried:** nothing new in the source. The point of step 3 (a store or script copy reaching the loop through a late-dying
edge) falls away, since the script block's create block can't be a member under any edge to or from the store. J
with an edge into the loop that `flags` removes would need the outer tests' target to branch into the loop on flags a
loop block tests again. I found no natural statement with that shape.

**Decided:** notes only (the maintainer is on the function at decomp.me). The draft's comment block gets this and
hd12's inline-helper result (83 variants in scratch, best 226 masked).

**Next:** look for a J that reaches the node loop's latch at `1071c3bd`, starting with what Android's text could
give it: an edge from the outer tests' target into the loop that `flags` or `over` removes after `order regs`. Or show
the original wasn't built by this pipeline.
