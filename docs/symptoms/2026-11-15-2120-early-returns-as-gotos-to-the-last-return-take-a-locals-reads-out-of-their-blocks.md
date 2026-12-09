# Early returns written as gotos to the last return take a local's reads out of their blocks

Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.

Family: locals

**Symptom:** a function returns a local (`return pNewSubTask;`) from several places, and the original keeps that local
only in its stack slot while a constant or another range gets the register the local takes here. The colour log has
the local's last split piece at a positive weight, and its prio comes from the `return` reads in their own blocks.

**Try:** cross-jumping merges the returns' `mov eax, [slot]` copies only after register allocation (2026-11-15-0045),
so each written-out `return x;` still counts as a read of x in its block. A `goto` to a label on the last `return x;`
leaves those blocks with no reference to x before allocation. In `CTaskComplexFollowPedFootsteps::ControlSubTask`
(695090) the KeepWithin arm's and the route arm's `else return pNewSubTask;` as `else goto done;`, with `done:` on
the final return, give pNewSubTask's last piece weight 0 (memory), the constant 1 then gets ebx from the top, and the
frame packs total_length/d2 below pNewSubTask as the original does: the function matches. Either goto alone changes
nothing (23 masked); `CTask *volatile pNewSubTask` instead gets the registers but swaps the two slots (pNewSubTask's
six references in the frame list put it first). The gotos aren't Android's text: FAKEMATCH (#2691).
