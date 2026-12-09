# A bare block after an early-returning `if` was the `if`'s `else`

Family: flow

**Symptom:** our text (or Android's) has `if (A) { ...; return true; }` followed by a bare `{ ... }` block and a final
return, and libGTASA has a single epilogue at a statement's column, which means one return
([11-19-1233](2026-11-19-1233-a-ret-row-at-the-closing-brace-is-a-return-per-path-a-return-var-has-a-row-of-its-own.md)).

**Try:** turn the bare block into the `else` and drop the early return. The block's braces are probably what is left of
the `else`. `CPedGeometryAnalyser::ComputeEntityBoundingBoxCornersUncached` (5f1fa0, epi2 #3563) has one epilogue at
530:2. Android's two-return text, spliced under r15c, puts it on the brace instead. This form gives libGTASA's return
row, and cl gives the same bytes:

```cpp
if (entity.GetType() == ENTITY_TYPE_BUILDING && entity.m_nFlags.bIsTempBuilding &&
    g_interiorMan.GetBoundingBox(&entity, corners))
{
    for (i = 0; i < 4; i++)
        corners[i].z = fHeight;
}
else
{
    const CMatrix &mat = entity.GetMatrix();
    ...
```
