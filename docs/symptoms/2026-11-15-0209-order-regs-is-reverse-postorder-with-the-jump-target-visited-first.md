# The block order at `order regs` is a reverse postorder with the jump's target visited first

Folded into docs/decompiling.md#block-order-the-late-layout-pass-and-if-conversion on 2026-11-15.

Family: flow

**Symptom:** the `blocks ... order regs` line (and so the frame walk's ties and the register allocator's per-block walk,
which follow it) has blocks in another order than the source's: the `else` of an `if (a || b)` ahead of its `then`, a
`for` loop's increment after its body, a jump table's `default:` after every case, the cases of a small switch in
descending value order whatever the source order, or a block that leaves a loop (`{ ...; return; }` or
`{ ...; break; }`) after the loop.

**Try:** compute it. Read in C2.DLL and checked with a tuple dump between every pass of the optimiser driver
(`107686ba`) on 1026 functions of WaterLevel.cpp, Automobile.cpp, Radar.cpp and Ped.cpp, all exactly:

1. The front end's order is the source's, with an inlined callee's blocks where the call was. A `for` is `init; jmp
   test; incr; test: jcc exit; body; jmp incr`, a `while` is `test: jcc exit; body; jmp test`.
2. `10735cd3` relinks the blocks in reverse postorder of a depth-first walk from the entry (`1070c355`) and puts the
   exit block last. The walk takes each block's successors in its list's order: a conditional jump's target first, its
   fall-through second; a jump table's `default` (or the end) first, then the cases in reverse source order, after a
   range test whose target is the `default`; a switch lowered to compares (fewer than four case ranges at `/O2`) its
   cases in ascending value order, then the `default`. What the walk reaches last comes right after the branch, so
   after a conditional jump the blocks only the fall-through reaches come first and everything the target reaches after
   them. For a plain `if`/`else` and loops that is the source order; the rest is the list in the symptom.
3. The loop pass (`1070ce76`): blocks inside a loop's span that aren't in the loop are moved out to just after it
   (`107408e1`, the jump to them inverted), and a loop whose last block jumps back to a header that ends in a test
   leaving the loop is rotated (`10784177`): the header's test is copied to the bottom, the header stays as the guard.
4. Nothing after that moves a block before `order regs`: the optimiser's threading (`retarget known`) gives jumps new
   labels where the code already is, and register allocation adds empty edge blocks right before each edge's target.

So a block whose only successor is a later block X is always walked before X: in `CWaterLevel::RenderBoatWakes`
(6ed9a0) the `RenderWakeSegment` call's block always comes before the inner and the outer loop's latches, and the
original's frame order came from a different argument, not a different layout
([2026-11-15-0211](2026-11-15-0211-a-slot-passed-twice-to-one-call-can-be-two-locals-one-never-set.md)). The final
layout differs from this by the jump optimiser's cross-jumps and the layout pass's pulls, moves and copies (#2539).
