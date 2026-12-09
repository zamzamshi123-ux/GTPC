# A member call's column tells `if (p->F())` from `bool b = p->F();`, which puts it 14 columns later

Family: locals

**Symptom:** ours keeps a call's result in a bool and tests that (`bool bCanBeUsed = pObj->F(); if (bCanBeUsed)`),
libGTASA's DWARF has no such local, and cl gives the same bytes with the call in the `if`.

**Try:** count the call's column. With the call in the condition it sits right after `if (pObj->` (10 characters
after the indent); the declaration puts `bool bCanBeUsed = pObj->` (24) in front of it instead, 14 columns more.
`CCover::Update` (6997e0, cover.cpp; lds5 #3637): libGTASA's row for `CanBeUsedToTakeCoverBehind` is 165:15, which is
`if (pObj->` at depth 4. The bool, which has no DIE, would put it at 29. The object test above it is one condition (163:8 and 163:42 at depth 3), so:

```cpp
            if (pObj && pObj->GetMatrix().GetUp().z > 0.95f)
            {
                if (pObj->CanBeUsedToTakeCoverBehind())
                {
```

Same bytes under cl. The difference is the text before the call, so work it out for the name the declaration would
have.
