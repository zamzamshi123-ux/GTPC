# Which of a comparison's two calls goes first isn't the source's order

Folded into docs/decompiling.md#where-the-numbers-come-from on 2026-11-15.

Family: order

**Symptom:** a comparison of two call results calls them the other way round from the original, with the first
result kept in a callee-saved register. `CGroupEventHandler::ComputeResponseLeaderEnteredCar` (5f8900) inlines
`SetDefaultTask` -> `SetTask` twice: in the leader's copy the original calls `p[i].m_pTask->GetTaskType()` first, as ours
does, and in the followers' copy (in the loop) it calls `Task.GetTaskType()` first, keeping `m_pTask` in `edi` and the
first result in `ebx`. Both copies come from one inline body.

**Try:** turning the `!=` round in the source doesn't change the call order in either copy (it only swaps a `cmp`'s
operands in another inlined copy), and 1 to 32 unused locals change nothing, so the order is cl's own choice for each
copy. No logged stage shows it (no `commute` line for a comparison). Look for what differs between the two call sites
rather than at the inline.
