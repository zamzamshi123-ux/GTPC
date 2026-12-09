# clang merges per-arm readnone maths calls into one, on the first arm's line

Family: calls

**Symptom:** libGTASA has one inlined record for a maths call (`CMaths::ATan`) inside the first arm of an if/else
chain, and nothing in the other arms, so the call looks hoisted out of the arms as Android's text has it.

**Try:** check the result's location list before hoisting. `atanf` is readnone under `-fno-math-errno`, and GVN merges
the same call in each arm into one call that keeps the first arm's line, so a lone record inside the first arm means a
call per arm. `CGeneral::GetRadianAngleBetweenPoints` (53cbe0, epi #3559): the inlined ATan is at 51, inside the first
arm, and the DWARF's `fReturnAngle` (33) has 3 location-list entries, which is what an ATan per arm assigned to it
gives; Android's hoisted ATan gives 5, and cl's bytes differ with it. With one return (epilogue at 73):

```cpp
if (fXdiff > 0.0f)
{
    if (fYdiff > 0.0f)
        fReturnAngle = PI / 2.0f - CMaths::ATan(fXdiff / fYdiff) + PI / 2.0f;
    else
        fReturnAngle = PI / 2.0f - (CMaths::ATan(fXdiff / fYdiff) + PI / 2.0f);
}
else
...
return fReturnAngle;
```
