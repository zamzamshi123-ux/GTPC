# A reference local for a pointer member is the extra temporary an lea's base wants

Folded into docs/decompiling.md#operand-order on 2026-11-15.

Family: order

**Symptom:** an address `lea r, [a + b + k]` has base and index the other way round, the `commute` line shows a value
read through one of C2's temporary pointers (`add tv313 4e40 [tv305+0] 4008 #4`), and the count of temporaries ahead of
it is one or two short (a temporary pointer ranks `(n mod 4) * 4000h + 8`, symptom 2026-11-13-0630). Bracket probes
confirm the count and aren't the fix. `CTaskComplexFollowNodeRoute::CalcGoToTaskType` (66ebe0), 1 byte: `lea edi, [edi +
edx + 4]` for the original's `[edx + edi + 4]`, where `CTaskComplexFollowPointRoute`'s copy of the same text matches
with tv304.

**Try:** name the pointed-to object with a reference local for the reads ahead of the line, and leave the later reads
on the member:

```cpp
const CPointRoute &route = *m_pPointRoute;
int index = m_iProgress;
if (index >= route.GetSize())
    index = route.GetSize() - 1;
...
vec_to_current = m_pPointRoute->Get(index) - GetLastWaypoint(pPed);
```

`try-func.py` printed `matches` for 66ebe0 with that and nothing else changed (measured once, by ch21, before seeing
that the function was claimed by another agent, so it isn't in this pull request). The same reads through a
`CPointRoute *` local, a size local (`int size = m_pPointRoute->GetSize();`, declared after `index`) and a progress
local leave the byte; Android's ternary fixes the lea and then loads the size before `m_iProgress` (4 bytes), and the
size local declared first, an `if`/`else` for the index and the ternary the other way round are 4 to 6 bytes too (their
diffs weren't read). The reference is a local Android doesn't have, so it's a FAKEMATCH where it's used, but it is the
first form with no brackets that gives the count.
