# The scheduler and the x87 stack are logged; commutative operand order is neither's

Folded into docs/decompiling.md#operand-order on 2026-11-14.

Family: tools

**Symptom:** a near-miss draft differs from the original in an x87 operand order (which of `fld a; fmul b` and
`fld b; fmul a`), in which value stays on the x87 stack, or in two instructions of a block issued the other way round,
and it isn't clear which part of cl decides it.

**Try:** the logging compiler's new `x87` and `sched` lines (docs/decompiling.md, "The x87 stack" and "The scheduler").
Seen on five drafts: IsApproachable (5ea220)'s z term already reaches the scheduler as `fld w.z; fmul n.z`, so operand
order is settled in the IL, before code generation (the code generator loads the first operand), and neither the x87
allocator nor the scheduler moves it; PlayerControlFighter's squared x, z, y order is the same kind. Render (4a1940's
draft, fxEmitter.cpp) keeps `_blue` on the stack and spills `_green`, `_red` and `_alpha`, all four at `prio=20`, the
first taken (the highest `order`) winning. AddAudioEvent (506800)'s store of the event volume (`n=10`, ready at cycle 4,
three cycles after its `movsx`) issues after the `fadd 0.25` (`n=2`, ready at 3, higher priority): for the original's
order it has to be ready by cycle 3, so the difference is upstream of the store, not a priority tie. ProcessPlayerJet
(501650)'s `and eax, 0FFFFFF01h` waits for a 7-cycle edge from `mov al`/`shr al` and issues at cycle 25, where the
original has it four instructions after the `shr`.
