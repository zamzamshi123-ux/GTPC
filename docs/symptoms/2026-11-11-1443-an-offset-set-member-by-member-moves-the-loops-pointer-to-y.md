# An offset set member by member moves a loop's array pointer to the member it reads second

Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-15.

Family: locals

**Symptom:** in a loop over an array of structs, the original steps a pointer to the element's `vecPosition.y` and reads
x at `[edi - 4]`, where ours points it at `vecPosition.x` (`lea edi, [eax + edx + 8]` against `+ 0xc`). Seen in
`CPhoneInfo::FindNearestFreePhone` (4542d0) and `CPhoneInfo::GrabPhone` (454010), both drafts written with
`(ms_aPhone[i].vecPosition - v).Magnitude2D()`.

**Try:** Android's form for FindNearestFreePhone, the offset's members set one by one and then measured:

```cpp
    vecOffset.x = ms_aPhone[i].vecPosition.x - vecPos->x;
    vecOffset.y = ms_aPhone[i].vecPosition.y - vecPos->y;
    vecOffset.z = 0.0f;
    fDistance = vecOffset.Magnitude();
```

Both matched with it (GrabPhone also needed the tail below). So did two float locals for the differences with
`CMaths::Sqrt(dx * dx + dy * dy)`, a `CVector2D` or `CVector` built from the two differences, and Magnitude or
Magnitude2D after them; the sum written out inline in the `Sqrt`, with no locals, put the pointer right but multiplied
the terms in the other order.

**Also:** GrabPhone's `return nNumScriptPhones++;` gave `lea ecx, [eax + 1]` and kept the old value in eax, where the
original has `inc eax`, the store, and `lea eax, [edx - 1]`: `nNumScriptPhones++; return nNumScriptPhones - 1;`
gives that.
