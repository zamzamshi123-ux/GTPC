# A `return false` written once, after both arms, shares one epilogue

Folded into docs/decompiling.md#tests-and-branches on 2026-11-15.

Family: flow

**Symptom:** each `return false` has its own copy of the epilogue (with an EH frame: `xor al, al`, the `fs:[0]` restore,
the pops, `ret`), where the original has one, which the other paths jump back to; and the last test is a `setne al`
where the original branches to the `return true` epilogue. Seen in `CTaskSimpleDoHandSignal::ProcessPed` (660940,
#259), 0x116 bytes against 0xf0, with a `return false;` at the end of the `if` arm and another after the `if`/`else`.

**Try:** drop the one inside the arm, so the arm falls through to the trailing `return false;`, and write the `else`
arm's tests as two early `return true`s:

```cpp
    if (!m_initialised)
    {
        if (!pTask) { /* add the task */ m_initialised = true; }
        else if (pTask->GetTaskType() == CTaskTypes::TASK_COMPLEX_HANDSIGNAL_ANIM)
            return true;
        else
            pTask->MakeAbortable(pPed, ABORT_PRIORITY_URGENT, NULL);
    }
    else
    {
        if (!pTask)
            return true;
        if (pTask->GetTaskType() != CTaskTypes::TASK_COMPLEX_HANDSIGNAL_ANIM)
            return true;
    }
    return false;
```

That matched at once.
