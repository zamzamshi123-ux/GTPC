# cl 13 drops a movzx only when its one narrow use is in the same block

Folded into docs/decompiling.md#dead-stores-and-copies on 2026-11-15.

Family: locals

**Symptom:** the original widens a byte or word with `movzx eax, al` (or `movzx eax, ax`) and then masks it with
`and eax, 1`, where cl gives only the `and`. Or the original's widening is `xor eax, eax; mov al, bl` where ours is
`movzx eax, bl`. The movzx is folded by a demanded-bits pass inside C2's global optimiser (1072C8AB, read in the IDA
copy ida/movzx): a widening becomes a plain copy, free when both sides share a register and `xor r, r; mov r8, src`
when they don't, when the widened value has ONE use, that use needs only the low 8 (byte) or 16 (word) bits (an `and`
with a constant below 0x100 or 0x10000, a byte- or word-sized use, a shift count), and that use is in the same block
or in one the pass already visited. The pass visits each block once, in order, so a use in a later block never reaches
the widening. Two uses always keep it, even two `& 1`s. Register pressure plays no part: the pass runs before
colouring. Tiny cases a, b, d, g.cpp in ida/movzx/kit.

**Try:** if the original keeps `movzx; and`, the `&` was in a later block than the widening when this pass ran:
`int x = (UInt8)(v >> 9); if (k) x = 0; return x & 1;` keeps it, `x = ...; return x & 1;` and an inline returning
the byte don't. A join that has only one way in is merged before the pass, so the boundary has to be a join whose
other edge dies later. In 5d8980 `IsEnvirinmentMappingSupprted` the whole function matches with
`RwBool r = (bool8)(pCaps->ShadeCaps >> 9); bool bDebug = false; if (bDebug) r = 0; return r & 1;` (an empty
`for (i = 0; i < 0; i++)` loop does it too, `if (0)` doesn't). That text is invented (#2626's late-folded reader
family), and the function is PC only with nothing in libGTASA, so it stays a draft with the form in its comment. To
get rid of an unwanted movzx, put the mask in the same statement as the widening, and give the value one use.
