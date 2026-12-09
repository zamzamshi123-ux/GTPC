# With one return after an all-break switch, cl keeps the original's layout only when identical case tails are written once per label

Family: flow

**Symptom:** libGTASA's epilogue row says one return after a switch, and with every case leaving by `break` cl lays it
out differently from the original: the shared return block comes first and an arm gets an epilogue of its own.
`CTaskComplexHitPedWithCar::CreateNextSubTask` (657af0): with the hurt case's `return pNextSubTask;` written `break;`
and the five finishing cases stacked on one `pNextSubTask = CreateSubTask(TASK_FINISHED); break;`, it was 58 bytes off
at +14. PC's FINISHED arm falls into the shared return, and only the hurt arm has its own (`mov edi, eax; pop edi`).
uar (#3666) tried nine variants (else-NULL arm, NULL default, both, no initialiser, the WillKillPed test inverted, the
hurt case moved after the FINISHED cases), all 53 to 80 bytes off, and listed it as cl needing ours.

**Try:** un-stack the labels: give each one its own copy of the tail. lds6 (#3671) found that only the full one copy
per label matches; the groupings 1+4, 4+1, 1+1+3, 1+1+1+2, 2+1+1+1, 3+1+1 and the stacked form all differ, and the hurt
case matches written first or last. Each stacked copy goes after the return block with its own epilogue, where the
copies written once per label fall into the shared return:

```cpp
    case CTaskTypes::TASK_SIMPLE_HURT_PED_WITH_CAR:
    {
        CTaskSimpleHurtPedWithCar *pTaskHurtPed = (CTaskSimpleHurtPedWithCar *)m_pSubTask;
        if (!pTaskHurtPed->WillKillPed())
            pNextSubTask = CreateSubTask(CTaskTypes::TASK_COMPLEX_FALL_AND_GET_UP);
        break;
    }

    case CTaskTypes::TASK_NONE:
        pNextSubTask = CreateSubTask(CTaskTypes::TASK_FINISHED);
        break;

    case CTaskTypes::TASK_COMPLEX_FALL_AND_GET_UP:
        pNextSubTask = CreateSubTask(CTaskTypes::TASK_FINISHED);
        break;
    ...
    }
    return pNextSubTask;
```

Mobile compiles the finishing cases to nothing, so its rows can't show the labels; the 20 lines libGTASA has between
the hurt case's brace (580) and the switch's (601) fit five three-line cases with a blank line between each, which is
a line count only, so the spelling landed untagged and flagged. aud14 (#3678) then tagged it FAKEMATCH (#3675): PC
has one shared `CreateSubTask(TASK_FINISHED)` call for all five, so the bytes don't back the copies
([11-21-0714](2026-11-21-0714-one-shared-call-that-several-case-labels-reach-doesnt-back-writing-them-out-apart-so-a-form-cl-needs-that-way-is-a-lever.md)). Before calling a single-return form "cl needs ours",
un-stack the case labels. The tail-copy rule this differs from, where a `return` inside the switch picks the kept copy,
is [11-20-1028](2026-11-20-1028-any-return-inside-a-switch-makes-the-earliest-identical-break-tail-the-kept-copy.md).
