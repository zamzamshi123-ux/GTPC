# One shared call that several case labels reach doesn't back writing them out apart, so a form cl needs that way is a lever

Family: flow

**Symptom:** cl matches only with several case labels written out one statement each, the same tail copied under
every label. PC's code has a single copy of that tail, and every label's jump goes to it. Nothing in libGTASA shows
the labels.

**Try:** don't take that form as backed. Tag it. `CTaskComplexHitPedWithCar::CreateNextSubTask` (657af0): lds6 (#3671)
matched it by un-stacking the five finishing cases
([11-21-0528](2026-11-21-0528-with-one-return-after-an-all-break-switch-cl-keeps-the-originals-layout-only-when-identical-case-tails-are-written-once-per-label.md)),
and landed it untagged on the strength of libGTASA's line count. Mobile compiled those cases to nothing, so its rows
580-601 have no code, and Android's text has no such switch. aud14 (#3678) read PC's bytes: there is one
`CreateSubTask(TASK_FINISHED)` call (657b1a), and all five cases jump to it. Five source copies that cl merges back
into one are possible, but the bytes don't show them. Only the 20 code-free lines are evidence, and a line count
isn't evidence of a form. Stacked with one return the function is 58 bytes off, so cl needs the written-out form, and
aud14 tagged it as a new issue:

```cpp
    // FAKEMATCH (#3675): only that line count backs the five finishing cases being written out one statement each.
    // PC's code has one CreateSubTask(TASK_FINISHED) call (657b1a) that they all reach; stacked, it's 58 bytes off
    CTask *pNextSubTask = NULL;
    switch (m_pSubTask->GetTaskType())
```

The other direction is in [11-21-0530](2026-11-21-0530-a-call-per-arm-in-pcs-bytes-rules-out-androids-single-call-form-even-where-libgtasas-rows-back-it.md):
a call per arm in PC's bytes rules out a single-call form. A single call in the bytes doesn't settle the source the
same way, since cl can tail-merge copies, so it leaves the form undetermined, and a form cl needs is a lever.
