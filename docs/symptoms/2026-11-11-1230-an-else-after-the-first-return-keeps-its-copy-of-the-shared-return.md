# An `else` round the rest of a function keeps the first return's copy of a shared return

Folded into docs/decompiling.md#tests-and-branches on 2026-11-15.

Family: flow

**Symptom:** several early returns of the same value (`return false;`, `return NULL;`) are merged into one block, and
the code is the original's but for which copy is kept: the original keeps the first test's, right after it, and the
later tests jump back to it, where cl keeps a later one (the last before some other code) and the earlier tests jump
forward. Seen in `CPedGroupIntelligence::AddEvent` (5f7470, #56: the original keeps the event type test's
`return false`, cl the `IsMember` test's) and `CTaskComplexFollowPointRoute::CreateNextSubTask` (671630, #52: the
TASK_FINISHED test's `return NULL` against the `bInVehicle` test's), and `CPedGroupPlacer::PlaceChatGroup` (5fce80) and
`PlaceRandomGroup` (5fd330), where the original keeps the `iGroupSize` test's `return false` and `AddGroup`'s failure
jumps back to it.

Found by a sweep: every game draft of score 0.6 or more with a top-level early return (133 of them) was compiled with the
rest of the function after its first one in an `else`. These four matched; none of the others did.

**Try:** put everything after the first early return in an `else`:

```cpp
    if (rEvent.GetEventType() != CEventTypes::EVENT_GROUP_EVENT)
        return false;
    else
    {
        // the rest of the function, unchanged
    }
```

Both matched at once. What the drafts' comments had tried before didn't move the merge: early returns as they were,
nested `if`s (Android's form, which puts the kept copy at the end), an `else if` chain with one exit, a ternary, and
turning a test round. The `else` only changes which copy is kept: the tests and the code inside are compiled as before.
