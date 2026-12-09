# A value set in an if and tested after it raises every later call's inline weight

Folded into docs/decompiling.md#cl-13s-inliner-weights on 2026-11-15.

Family: calls

**Symptom:** a big function inlines small helpers all through it that the original calls (`CVector::MagnitudeSqr`,
`CMaths::Min`, `DotProduct`, `CVector * float`), while the few it inlines stay inlined, and `/d2inlT26` reproduces the
original: the logging compiler's `weighted` scores are all about 2 to 3 times too low, from the first block on. Seen in
`CPed::KillPedWithCar` (`5f0360`, #237), where Android's source tests the task type inside the `if` that fetches it:

```cpp
int nActiveTaskType;
if (GetPedIntelligence()->GetTaskActiveSimplest())
{
    nActiveTaskType = GetPedIntelligence()->GetTaskActiveSimplest()->GetTaskType();
    if (nActiveTaskType == TASK_SIMPLE_FALL || nActiveTaskType == TASK_SIMPLE_DIE) { ...; return; }
    else if (nActiveTaskType == TASK_SIMPLE_DEAD) return;
}
```

**Try:** give the local a value, set it in the `if` and test it after:

```cpp
int nActiveTaskType = CTaskTypes::TASK_NONE;
if (GetPedIntelligence()->GetTaskActiveSimplest())
    nActiveTaskType = GetPedIntelligence()->GetTaskActiveSimplest()->GetTaskType();
if (nActiveTaskType == TASK_SIMPLE_FALL || nActiveTaskType == TASK_SIMPLE_DIE) { ...; return; }
else if (nActiveTaskType == TASK_SIMPLE_DEAD) return;
```

The tests are the same instructions: where there's no task, cl threads the `je` past them, as their value is known.
`MagnitudeSqr` went from weighted 35 to over 100, `CMaths::Min` from 34 and 29 to 94 and 80 (all called, as in the
original), while the first `operator-` went from 21 to 47 and `ApplyForce`'s products from 24 to 66, still inlined as in
the original. The block the threaded tests skip, the `FALL || DIE` one, also moves to the end of the function, before
the epilogue, as in the original. A three-term test with a nested one, or a `switch`, changed neither (the `switch` gives a
`sub` chain). An `if (fImpulse == 1234.0f) return;` at the top raised the weights too, but unevenly.
