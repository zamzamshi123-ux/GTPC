# A NULL test after an else-if chain puts its arm between the arms and the join, so the join is pulled

Folded into docs/decompiling.md#block-order-the-late-layout-pass-and-if-conversion on 2026-11-15.

Family: flow

**Symptom:** one arm of an if/else-if chain is laid out first and falls into its copy of a shared tail and the code
after the join, up to the next unconditional `jmp`. The other arms come after that `jmp`, and each one jumps back
into the first arm's copy. Ours keeps source order, with the last arm falling into the join. The original's
`blocks ... pull` puts the join behind the first arm's jump.

**Why:** the late layout pass (C2 `10761e35`, docs/symptoms/2026-11-15-0711-*) pulls a jump's target up only when
nothing falls into it. At order regs (#2564's reverse postorder) the else-if chain's arms come in source order and
the last arm runs straight into the join. The join's tail merge then keeps the copy that falls into the label
(`merge sunk`), and nothing can be pulled. Writing the chain's own `else` as a test of the value the arms set, after
the chain:

    StringToPrint = NULL;
    if (a) { ...; StringToPrint = x; }
    else if (b) { ...; StringToPrint = y; }
    if (!StringToPrint) { ...; continue; }

gives the same paths once jump threading (`retarget known`) has passed the NULL test on every arm. But the test's
own arm keeps the test's place in the block order, between the last arm and the join. Now no string copy falls into
the join, so the tail merge is a `merge tail` that keeps the first arm's copy as a new label. Both arms jump to it,
and the late pass pulls it and the join behind the first arm's `jmp`.

Shown on `CPickups::RenderPickUpText` (455000). Order regs went from `A | B ins M | H ... | C` to `A | B ins | C | H`,
with `pull L50904@1203 after jmp@1205` in the log and every byte of the original's layout. It needs the NULL test's
arm to hold code: with its dead store dropped, the arm is only a `continue`, its jump is threaded too, and the join is
fallen into again. That is why the store is kept with `volatile` there (FAKEMATCH #2610).

**Try:** when the original's arms are laid out after the first arm's `jmp` and jump back into a copy of a shared
statement, look for a statement that tests what the arms computed, after the chain, with an arm that does something.
Dump the list before and after the pass (`ida/pull/kit/xdump.py`, sites 10756f31 and 10756f4b) to see where that arm
lands.
