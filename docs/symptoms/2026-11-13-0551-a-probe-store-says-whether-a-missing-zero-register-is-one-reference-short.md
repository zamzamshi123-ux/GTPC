# A probe store says whether a missing zero register is one reference short

Folded into docs/decompiling.md#the-register-allocator on 2026-11-14.

Family: locals

**Symptom:** the original keeps 0 in a callee-saved register for part of a function (`xor ebx, ebx`, then `cmp eax,
ebx` for the NULL tests and `mov [eax + 34h], ebx` for one store, until the register is given to something else) and
the draft has `test` and immediates there, with everything else the same instruction for instruction.
`CTaskComplexKillPedOnFootArmed::ControlSubTask` (62cce0), from the duck task's test to the inlined
`ChangeFiringTask`'s `m_nNextAttackTime = 0`: four instructions.

**Try:** before rewriting anything, put one more integer zero store inside that range as a probe (`m_nLosBlockedTime =
0;` next to the last use, there) and compare again. If the register appears and the rest of the function is the
original's but for the probe's own instruction, the constant's live range is exactly one reference short: in the
allocator's log its `tv0` node goes from `weight=0` (`memory`) to `weight=1` (picked) on the last colouring, and the
function is recoloured several times, so the first rounds' numbers don't show it. Compares don't count for it (`cmp
reg, 0` becomes `test` either way): it's a store or a push of an integer zero that's missing in that range, as in
2026-11-13-0514, where it was a float clamp written as an `if`. Here nothing found it: `== false` on a bool call's
test, the unused local Android declares given a value, pointers initialised to NULL before their call, another case
order and dead locals all leave the weight at 0, so the draft keeps the probe out and says so.
