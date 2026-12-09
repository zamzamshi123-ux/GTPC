# A late `push` of a saved register follows where the early return is at register allocation

Folded into docs/decompiling.md#the-register-allocator on 2026-11-15.

Family: locals

**Symptom:** the original saves a callee-saved register (`push edi`) only after the early-exit tests, and those tests
jump to a return block at the END of the function. cl gives one or the other: the save at entry with the return block
at the end, or the late save with the return block laid out right after the tests. Seen in
`CTaskSimpleStealthKill::ProcessPed` (62e540, a draft).

**Try:** the block-layout log's `order regs` line shows where the return block is when the save is placed, which is
before cross-jumping and the layout pass. In line after the tests (separate `if (...) return true;`) gives the late
save; at the end (`||`, nested ifs, a flag, the body in `if (!a && b) { }`) gives the save at entry. So the original's
shape had the block in line at register allocation and something moved it to the end afterwards: a block nothing falls
into that the layout pass can `pull`/`move`, or a `tail` merge of the rule that moves the kept copy to just before a
label after a jump. None of 14 forms in 62e540 did; look for that kind of move in the log when a draft shows this.
