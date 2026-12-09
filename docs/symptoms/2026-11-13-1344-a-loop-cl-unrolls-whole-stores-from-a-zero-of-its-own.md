# A loop cl unrolls whole stores from a zero of its own; stores from the function's shared zero are statements

Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-14.

Family: loops

**Symptom:** a run of zero stores to an array (or a few globals) uses a different zero from the rest of the function: a
fresh `xor eax, eax` of their own ahead of a loop that has its own zero in another register, or, the other way round,
the shared `xor ebx, ebx` every other zero store in the function uses, where the draft has a fresh one.

**Try:** count the stores in the logging compiler's `constant ... key=0 refs=<n>` line. A small `for` loop that cl unrolls
whole (`for (i = 0; i < 4; i++) a[i] = 0;`) is unrolled after the constants pass, so its stores never join the shared
zero (refs=11 with the loop, 15 with the four statements in `CGarages::Init`, 447120) and get a zero of their own,
scheduled first. So stores from the shared zero were written as statements (#778), and a pair with a zero of their own
ahead of the next loop was a loop of its own (`CHeli::InitHelis`, 6c4560: `pHelis` cleared in a loop before the lights'
loop, #791; in one loop they take the lights' zero). The allocator and constants lines are otherwise the same both ways.
