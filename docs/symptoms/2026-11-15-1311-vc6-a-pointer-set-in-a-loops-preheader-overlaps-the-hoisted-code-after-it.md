# VC6: a pointer set in a loop's preheader overlaps the code hoisted to its end

Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.

Family: locals

**Symptom:** under VC6, two short ranges before a loop have their registers the other way round from the original
(here a byte read and a pointer: `mov eax, [esp+2ch]` / `mov edx, [esp+48h]` where the original has edx / eax), every
instruction otherwise the same, and the colour log shows the range that should have eax left with one free register.
The blocker is a range coloured earlier that the final code doesn't show overlapping: a pointer the source sets just
ahead of the loop (`const RwUInt8 *rle = &meshRLE[startRLE * 2];` before `do { ... } while (--n);`). VC6 puts the
loop-invariant code it hoists (here the widening of a byte, `and edx, 0ffh`, stored to a dead argument slot) at the
END of the preheader, after that pointer's definition, so the pointer is live across the hoisted code and the byte's
range. The scheduler's input order (`sched node` lines of the logging VC6) shows it: `lea eax, [eax+esi*2]` before
`and edx, 255`. The object's own order of two equal-priority stores (the widened value stored before the counter)
tells the original's.

**Try:** set the pointer inside the loop instead, from an index (`for (i = 0; i < numRLE; i++) { const RwUInt8 *rle =
&meshRLE[(startRLE + i) * 2]; ... }`): VC6 turns the counter into the same down-counter and stepped pointer, and the
preheader holds the hoisted code alone. `_rpD3D9SkinVertexShaderAtomicRender` (7c8060) matched with it (#341). Keep
the guard the original has (`if (numRLE > 0)` round the `for`): without it the code is the same but a base and index
come out the other way round in the inner loop.
