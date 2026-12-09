# An early `return false` the draft lays out at the end was two ifs

Folded into docs/decompiling.md#the-block-layout on 2026-11-15.

Family: flow

**Symptom:** the original's first early return is in place, `test al, al; jne L; mov al, [flag]; test al, al; je next;
L: xor al, al; jmp epilogue`, where the draft's `if (A() || B) return false;` sends both tests (`jne`) to an `xor al,
al` block laid out just before the epilogue. The `blocks` log has it there at `order regs` already, with no `merge` or
`pull` line, and the function's other returns (`mov al, [esp + N]; jmp epilogue`) come out a byte or two different
around it, as their load no longer falls into the epilogue.

**Try:** `if (A()) return false; if (B) return false;`. In `CPopulation::AddToPopulation` (614720) that put the block
back in place, and the gang and couple paths' `return bMorePedsNeeded` lost their own `mov al` loads (they
merged into the shared one at the end again), 88 masked instructions to 61.
