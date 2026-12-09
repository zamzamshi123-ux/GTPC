# A statement epilogue not on the function's last line is still its only return when the later lines are a same-file inline

Family: tools

**Symptom:** libGTASA's epilogue sits on a `return var;` row at a statement's column, which says one shared return
([11-19-1233](2026-11-19-1233-a-ret-row-at-the-closing-brace-is-a-return-per-path-a-return-var-has-a-row-of-its-own.md)),
but the function has rows in its own file on later lines than that return, so the scan's test that the epilogue is on
the function's last own-file line
([11-20-0711](2026-11-20-0711-a-frameless-leaf-functions-ret-often-has-no-epilogue-row-of-its-own.md)) throws it
out. `CTaskComplexHitPedWithCar::CreateNextSubTask` (657af0): both epilogue copies are on TaskCollisionResponse.cpp
602:5, and the function also has rows at 624 and 642.

**Try:** check whether the later lines belong to a function of the same file that was inlined into it. In 657af0 they
are `CTaskComplexHitPedWithCar::CreateSubTask`'s (its inlined record's lines), so 602 is the function's own last
statement and its one return. uar (#3666) re-ran epi's scan with a second pass for these, and lds6 (#3671) landed
657af0 with the single return (what cl needed on top of it is in
[11-21-0528](2026-11-21-0528-with-one-return-after-an-all-break-switch-cl-keeps-the-originals-layout-only-when-identical-case-tails-are-written-once-per-label.md)):

```cpp
    CTask *pNextSubTask = NULL;
    switch (m_pSubTask->GetTaskType())
    {
    ...
    }
    return pNextSubTask;
```
