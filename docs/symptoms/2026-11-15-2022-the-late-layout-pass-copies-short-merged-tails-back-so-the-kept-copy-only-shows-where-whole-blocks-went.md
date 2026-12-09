# The late layout pass copies short merged tails back, so the kept copy only shows where whole blocks went

Folded into docs/decompiling.md#block-order-the-late-layout-pass-and-if-conversion on 2026-11-15.

Family: flow

**Symptom:** you expect a tail that cl 13 cross-jumped (`merge sunk` or `merge tail` in the blocks log) to appear once,
with the other arms jumping to it, but the final code has a copy in every arm, sometimes in the kept copy's instruction
order. Or the original keeps a short tail (`mov al, 3; jmp`, a `return false` copy, a short call tail) in an arm where
the merge you'd predict would have removed it. The question is which copy cl keeps: the first in layout, the last,
the one nothing falls into, or the one after a `jmp`.

**Try:** the order is fixed. The jump optimiser runs to its fixpoint first, and the late layout pass (`10761e35`) runs
after it, in the same driver (`10756ee4`, read by #2602). Every copy the late pass made in these tests is still in the
final code. Measured with the logging compiler plus the #2539 jump-list hook, on 15 small
functions (`/home/owner/.cache/gtasa-pc/ida/tailm/kit/t1.cpp`-`t5.cpp`, notes in `ida/tailm/NOTES.md`):

1. **`merge sunk` (tried at each `jmp`, in instruction order) always keeps the copy that falls into the jump's label.**
   This is the arm laid out last before the join, whatever the source order. In three `if (x) {...; f(5); f(6);
   return;}` arms, a three-arm if/else chain and a four-case switch with identical call tails, every other arm's tail
   was sunk into the last arm's copy. In `if (c == 3) {x = 5; return false;} ... if (a == 1 || b == 2) {x = 5; return
   false;}` the `||` arm is laid out last, so its copy is kept whichever of the two is written first.
2. **`merge tail` at a label keeps P, the first live jump in the label's list, which is the jump attached LAST.** For
   direct `return`/`break` jumps that's the last one in SOURCE order, not in layout. A compare-chain switch (cases 1-3)
   lays its cases out by descending value. With the cases written 1, 2, 3, case 3's `return 0` copy was kept, and it
   is laid out first. With the same cases written 3, 2, 1, case 1's copy was kept, and it is laid out last. The
   swaps and the cost test are the 2026-11-14-2316 symptom's.
3. **The late layout pass then copies the block a remaining `jmp` goes to back in place of that jump, when the block
   costs at most 20.** The block runs from the label to its first `jmp` or `ret`. The cost is its encoded bytes, summed
   until the total passes 20, with a `jmp` counted as 5. Calls do NOT stop the copy: `push 5; call f; push 6; call f;
   add esp, 8; ret` (18) was copied into both other arms, and so were a `__stdcall` tail (8) and an epilogue (1).
   Three calls (21, with the sum stopping at the third call) and a two-call tail under an EH frame (22) were not
   copied. The `call=` field of the `copy` line stayed 0 in every case tried, so "the copy refuses calls" (2026-11-15-0711,
   #2231) is wrong for plain, `__stdcall`, pointer and EH-frame calls.

So for a short tail, a `merge sunk` or a fallen-into `merge tail` that leaves a `jmp` behind is undone. Every arm ends
up with its own copy, and the only trace of the merge is the order of the instructions inside each copy: sunk sinks
the matched instructions to the end, and the copy is taken from the kept one. The choice of copy shows in the final
code only where a WHOLE block was deleted: the label or table entry of a copy that started after a `jmp`, a `ret` or
the table jump, or the `jcc` round an if-arm that runs straight to the exit, is moved into the kept copy, so no `jmp`
is left to copy back. In a switch this applies even to `sunk`. `case 0: r = 3; break;`, laid out right after the
table jump, was sunk into case 3's fallen-into `r = 3`, and case 0's table entry now points at case 3's
`mov al, 3`. Tails longer than 20 stay merged, with the jumps going to the copy chosen by rule 1 or 2.

How to use it: for a short shared tail, look at where the arms' jcc's and table entries land, not at the jumps. Give
the copy you want to keep the last-attached jump (written last, or threaded out of an inner `if`) or put it last
before the join. A short tail the original has in every arm needs no work. For 627600 (FIXED_RHS's own
`mov al, 3; jmp` after the table jump), the late copy can't bring it back, because the case's table entry goes into
the kept copy and leaves no `jmp`. So the requirement stays as #2539 found it: FIXED_RHS's jump must be P at the
switch's end label against both other `mov al, 3` copies. 6ee5a0's call tails are 92 instructions long, so the late
copy doesn't apply, and its remaining difference is the registers of the sunk region. 68dc60's difference is where
its store block is laid out (it falls into the shared `return NULL`), not which copy is kept.
