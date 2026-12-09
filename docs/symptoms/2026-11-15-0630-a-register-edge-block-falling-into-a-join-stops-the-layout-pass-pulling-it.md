# A register edge block that falls into a join stops the layout pass pulling it up

Folded into docs/decompiling.md#block-order-the-late-layout-pass-and-if-conversion on 2026-11-15.

Family: flow

**Symptom:** the original has one arm of an `if`/`else` laid out after the join and the join's code up to the next
unconditional `jmp`, and the arm jumps back up to the join (a backward `jcc`/`jmp` that a loop count takes for a
loop). Ours has the arms in source order and a `jmp` over the second arm to the join, and the join is entered by
falling out of a short block that only reloads a register (`mov ebx, [esp+14h]`), from the other arm's jump to it.
Seen in `CPickup::Update` (457410): the empty-slot arm (the 1500 ms test, `PlayerCanPickUpThisWeaponTypeAtThisMoment`)
sits after the bribe test's `jmp 0x457cd4` in the original and jumps back to `if (bPickedUp)` at 457bde.

**Why:** at `order regs` both are in reverse postorder (#2564), so the arm sits right before the join. The layout
pass (`10761e35`) then pulls a block up behind an unconditional `jmp` to it (`pull L<n> after jmp@<line>` in the
logging compiler's `blocks` lines) only when nothing falls into it, and the blocks in between go down behind the
pulled code's next `jmp`. In the original the arm's last block ends in a `jmp` (its other path is threaded to the
end), so the join isn't fallen into and gets pulled. Here the register allocator gave `this` another register on the
two sides of the edge, so it put an edge block on it, which falls into the join, and nothing is pulled.

**Try:** nothing in the source's shape: Android's arm order and `||` condition give the same order at `order regs`.
Look at the `blocks ... order regs` line for a label numbered above the front end's right before the join (the edge
block), and work on the register difference: once the edge needs no reload, the pull should follow.
