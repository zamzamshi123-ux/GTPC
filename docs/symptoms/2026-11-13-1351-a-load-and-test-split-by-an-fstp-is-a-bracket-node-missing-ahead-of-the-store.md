# `mov al, [m]; test al, n` where the original has `test byte ptr [m], n`: a bracket node missing ahead of a store

Folded into docs/decompiling.md#the-scheduler on 2026-11-14.

Family: floats

**Symptom:** a flag test reads the byte into a register first (`mov al, [edi+56h]; fstp [esp+18h]; test al, 10h`)
where the original tests memory (`test byte ptr [edi+56h], 10h; fstp [esp+18h]; jne`), with the same instructions
otherwise. cl selects a load and a `test` and folds the load into the `test` only when they end up next to each other
after scheduling. Here a float result (an inlined function's return value) is stored at the start of the same block: its
`fstp` is ready in cycle 0 and issues beside the load, splitting the pair. `CAESoundManager::Service` (4f0000) had three
such sites, each an inlined `GetRelativePlaybackFrequencyWithDoppler()` followed by the inlined
`GetSlowMoFrequencyScalingFactor()`'s `GetUnpausable()` test.

**Try:** a `#615` node in that block ahead of the store, so the `fstp` waits a cycle and the load and test go first:
brackets round the inlined function's returned product (`return (GetDopplerRelativeFrequency(...) * m_Freq);`). The
`sched` log then shows `#615` at n=1 and the region issuing `mov al` (cycle 0), `test` (1), `#615` and `fstp` (2). That
fixed all three sites and the function's length. Brackets round the call at the call sites changed nothing (no node for
a call's value).
