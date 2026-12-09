# A tail call on line 0 is two calls merged, and `x = Call(); return x;` keeps the epilogue on the return's row

Family: flow

**Symptom:** a task's `ControlSubTask` returns `CreateSubTask(...)` or a base class's `ControlSubTask(...)` from several
places in our text (and Android's). In libGTASA the tail call to that function sits on line 0, and there is a single
epilogue at a statement's column.

**Try:** read the line-0 tail call as two calls to the same function that clang merged. One epilogue on the return's
row means the original assigned the result of each call to the returned local. Spliced under r15c (epi3, #3571):

- `x = Call(); ... return x;` keeps the epilogue on the `return x;` row, even when the call ends up as a tail call;
- `return Call();` puts the epilogue on the closing brace, just as any other early return does;
- two `pReturnTask = CreateSubTask(...)` arms with one return give the line-0 tail call (0:18) and the return-row
  epilogue, while Android's single call gives the call a nonzero line.

`CTaskComplexScreamInCarThenLeave::ControlSubTask` (644360: epilogue 6152:5, tail call 0:17) and
`CTaskComplexWanderCop::ControlSubTask` (674d80: epilogue 4913:2, tail call 0:10) both took this shape, and cl gave the
same bytes:

```cpp
if (m_pTargetVehicle->pDriver == NULL)
    pReturnTask = CreateSubTask(CTaskTypes::TASK_COMPLEX_LEAVE_CAR_AND_FLEE, pPed);
else if (m_pTargetVehicle->CanPedStepOutCar(false) || m_pTargetVehicle->CanPedJumpOutCar(pPed))
    pReturnTask = CreateSubTask(CTaskTypes::TASK_COMPLEX_LEAVE_CAR_AND_FLEE, pPed);
else
{
    pReturnTask = m_pSubTask;
    pPed->Say(CONTEXT_GLOBAL_PAIN_PANIC, 0, 1.0f, false, false, false);
}
...
return pReturnTask;
```

This agrees with ScreamInCarThenLeave's older comment: PC's code has two copies of the call, which cl never makes
by itself. The original wrote two calls, and clang merged them.
