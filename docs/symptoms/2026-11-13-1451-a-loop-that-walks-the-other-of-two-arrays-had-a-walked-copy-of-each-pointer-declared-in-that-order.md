# A loop that walks the other of two arrays had a walked copy of each pointer, declared in that order

Folded into docs/decompiling.md#loops-and-16-bit-values on 2026-11-14.

Family: loops

**Symptom:** a loop reads `a[i]` and writes `b[i]`, and cl keeps one walked pointer and reaches the other array as
walked + (other - walked). The original walks `a` (`esi`) and has `b - a` in `edi`; ours walks `b`. The original also
copies the walked pointer ahead of the loop's entry test (`rep movsd / mov esi, eax / jle`), where ours copies it after
the test, in the loop's preheader. `copyAtomicGeometry` (5dd100, PC_PlantsMgr.cpp), 29 bytes, through seven passes: the
two locals' declarations either way round, the indexes as `p + i`, a local for the call's result, 1 to 8 dead locals.

**Try:** give each array a second pointer that the loop steps, declared in the order of the walked one first:

```cpp
RpTriangle *pTri = pTriangles;
RpTriangle *pNewTri = pNewTriangles;
for (int32 i = 0; i < numTriangles; i++)
{
    RpGeometryTriangleSetMaterial(pNewGeometry, pNewTri, RpGeometryTriangleGetMaterial(pGeometry, pTri));
    pTri++;
    pNewTri++;
}
```

cl still joins the two into one walked pointer and a difference, and the first one declared is the one it walks: with
`pNewTri` declared first it's 24 bytes off (the new array walked), and the order of the two `++` statements, or the
steps in the `for`'s third clause or as post-increments in the call, changes nothing. One walked copy alone is worse (66
bytes: two pointers stepped), and stepping `pTriangles` and `pNewTriangles` themselves is 93. The copy ahead of the
entry test is the sign: an index form's walked pointer is made inside the test.
