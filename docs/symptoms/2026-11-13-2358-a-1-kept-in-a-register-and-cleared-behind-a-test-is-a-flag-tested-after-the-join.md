# A 1 kept in a register and cleared behind a test is a flag tested after the join

Folded into docs/decompiling.md#tests-and-branches on 2026-11-14.

Family: flow

**Symptom:** the original keeps the constant 1 in a callee-saved register (`mov ebx, 1`) and uses it for unrelated
stores and pushes, and further on clears its low byte at the end of one arm (`xor bl, bl`), then, at the join, does
statements common to both arms before `test bl, bl; je`. Ours has an `if`/`else` that returns from one arm, keeps 0 in
that register from the top instead and pushes the 1s as immediates; 442 bytes. `CTaskComplexFacial::ControlSubTask`
(690fc0): Android has

```cpp
if (m_pSubTask->GetTaskType() == TASK_SIMPLE_FACIAL && ((CTaskSimpleFacial *)m_pSubTask)->GetFacialType() == m_request)
{
    ((CTaskSimpleFacial *)m_pSubTask)->m_timer.Set(CTimer::GetTimeInMilliseconds(), m_requestTime);
    m_request = -1;
}
else
{
    int request = m_request;
    m_request = -1;
    return new CTaskSimpleFacial(request, m_requestTime);
}
```

**Fix:** a bool set to true ahead of the test, cleared in the arm, and tested after the shared statements:

```cpp
bool bNewTask = true;
if (...)
{
    ...m_timer.Set(...);
    bNewTask = false;
}
int request = m_request;
m_request = -1;
if (bNewTask)
    return new CTaskSimpleFacial(request, m_requestTime);
```

That gave 2 bytes (a store order, below) and then a match. The flag's `true` is the 1 the original keeps in `ebx` for the
rest of the function (the timer's `m_bStarted = true` stores `bl` too), so the 1-in-a-register and the zero register
the draft had in its place were both this one variable. cl doesn't thread the test into the arms here, as the two
paths share the stores after the join. The two-byte rest was the stop-all arm's two clears: the original stores
m_stopAll first, so they're written in that order (equal-priority stores go in source order, 2026-11-13-0354).
