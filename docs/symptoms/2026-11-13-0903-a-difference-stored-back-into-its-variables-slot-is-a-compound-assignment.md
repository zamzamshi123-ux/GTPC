# A difference stored back into its variable's own slot is a `-=`, and it frees a callee-saved register

Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.

Family: locals

**Symptom:** a draft whose code is the original's but for which values hold the callee-saved registers all through
it: `this` and a zero where the original has a constant mask and `this`, an immediate pushed where the original
pushes a register. `CTaskSimpleDead::ProcessPed` (630600) was 92 bytes off that way, with `TimeSinceDeath - 2000`
(written at each of four uses, as Android has it) shared in ebp. In the original that value is never in a register:
it's `mov edx, [esp + 58h]` / `sub edx, 7D0h` / `mov [esp + 58h], edx`, written back to the slot `TimeSinceDeath`
was loaded from, and every later use reads that slot (`cmp eax, 1388h` and a `fild` of it).

**Try:** read where the shared value lives before looking at the allocator's priorities. A subexpression cl shares
gets a temporary of its own (a register, or a new slot); one that lands in the slot of the variable it was computed
from is that variable assigned: `TimeSinceDeath -= 2000;` after the position's copy, with the later tests and the
shadow's sizes on `TimeSinceDeath` itself. With it the shared temporary's live range is gone, the 200 takes ebp in
the blood loop, the mask of `SetUsesCollision(false)` takes edi and `this` ebp, and the function matched in one
change. The allocator's log would have shown it too (`tv1503 prio=-4 -> ebp`, a temporary of C2's where the original
has none), but the slot says which statement to write.
