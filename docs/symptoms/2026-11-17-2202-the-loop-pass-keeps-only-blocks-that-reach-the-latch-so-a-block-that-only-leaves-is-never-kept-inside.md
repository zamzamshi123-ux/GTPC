# The loop pass keeps only blocks that reach the latch, so a block that only leaves a loop is never kept inside it

Family: flow

**Symptom:** the original has a block that leaves the function (or reaches the loop's exit and nothing else) laid
between two parts of a loop body, inside the span from the loop's header to its last back edge. Ours has it after the
loop, and you look for a form that keeps it inside through cl 13's loop pass (`1070ce76`).

**Try:** don't. Read what the pass keeps. A block that can't reach the latch is never kept in the span, whatever the
dominance, and whatever edge leads into it. If such a block is there in the original, it got there after `order regs`
(the late pass's pull or move, docs/symptoms/2026-11-15-0711-*), so look for the jump that brought it up, not for a way
to keep it in.

What `1070ce76` does, in cl 13's C2.DLL:
- `1070c3d8` checks whether any block has a predecessor (block `+8` is the predecessor list, an edge's `+8` its block)
  numbered at or after it (`+0A4h`, the layout number). If none does, there are no loops.
- `107402f9` finds the loops. It clears every block's `+9Ch`, then walks the blocks in layout order. A block H is a
  header when a predecessor P has P's number >= H's and H in P's dominator set (`+90h`, a bit vector indexed by number).
  - If an entry edge jumps to H, or H's layout predecessor is in another loop, it makes a preheader (a new block with a
    label, type 2C1h), and moves every edge that H doesn't dominate to it.
  - The loop (`+14h` header, `+18h` latch, `+8` parent, `+4` children, `+48h` flags) takes as its latch H's
    highest-numbered predecessor.
  - Membership (`10740698`) walks the predecessors back from the latch only. It sets `+9Ch` to the loop and stops at a
    block already in it or at H's layout predecessor (the preheader). Inner loops are found later and overwrite `+9Ch`,
    so `+9Ch` is the innermost loop and the parent chain gives the rest.
  - A retreating edge that H doesn't dominate (an irreducible region) gives a loop flagged 1 (`1077ee39` checks the
    cycle). Its members (`1077eeb1`) are the blocks reaching the latch backwards whose numbers lie between H's and the
    latch's.
  - Loops flagged 4 are left alone. That's when the function has `+84h` bit 40000h or its symbol's `+20h` bit 1000h,
    and a block in the span has a nonzero `+0A8h`, which every new block has (-1).
- The mover runs `107409fc` over the loop tree, inner loops first, calling `107408e1` on each loop. It walks the layout
  from the header to the latch. Each run of blocks whose `+9Ch` chain doesn't hold the loop is spliced out and put after
  the latch, before the first later non-member block numbered higher than the run's first block. It never moves a
  block into a span, and never moves a member.

So in every run (after the ordering, in `107355ee` and in `1071c3bd`), a block that can't reach the latch can stay in
the span only in a loop flagged 4. Even then it's in the span only if the reverse postorder put it there.

`1071c796`, after the last run, adds blocks on edges for register allocation. `10778a1c` inserts each one immediately
before its target (a new label before the target's first instruction, the source's jump retargeted to it), so it can't
lay a block anywhere else either.

In `CRoadBlocks::GenerateRoadBlocks` (4629e0), the original has the script road block in the node loop's span. That's
the test of bActive, the distance test and the create block ending in `jmp` to the destructors (462d9f-462eb7), between
the Width arm and the paired search, with the latch (`4632e2`) at the end. The create block's only successor is the
destructors, so it can never be a member. The script block is also the node loop's exit target, and the reverse postorder
reaches it before the body (through the outer tests' `je` and the store, or from the loop test's exit, which the walk
takes first). So the reverse postorder lays it after the latch. So the place comes from after `order regs`,
whatever the source does to the else store's edges. This is rb1's jump-only block J after the Width arm. J has to reach
the latch at `1071c3bd`'s run to be laid there (an edge into the loop that is gone after `order regs`). It can't be one
of `1071c796`'s edge blocks, which are placed before the store.
