# A predicated store of 0.0 with no record is a conditional zero store: libGTASA's Dist2D zeroes z and calls Magnitude

Family: floats

**Symptom:** ours chooses between two helpers on a flag (`if (Dist2D) d = v.Magnitude2D(); else d = v.Magnitude();`),
and libGTASA's DWARF has a record for only one of them, `Magnitude`. Next to it, on a `.cpp` row of its own, there's a
predicated `vmovne` of 0.0 (an IT block, no inlined record).

**Try:** read the `vmovne` as a conditional store of zero, written in the unit: `if (flag) v.z = 0.0f;`, then one
helper call for both cases. `CWorld::FindObjectsKindaCollidingSectorList` (565000) has the `vmovne` at 2909:8 and
Magnitude at 2915, and `FindNearestObjectOfTypeSectorList` (565450) at 3329:9 and 3335 (mth, #3730). Check with cl
before landing: in these two, `if (Dist2D) Diff.z = 0.0f;` plus Magnitude gives other bytes (the first also moves
seven more of World.cpp's functions), so ours keeps Magnitude2D with RV notes (World.cpp:1271, 1451). It's a lead
wherever a function's DWARF has fewer distinct helpers than ours and a predicated constant store sits between them.
The unconditional case, a z store with no row at all, is
[11-21-1958](2026-11-21-1958-a-sqrt-record-with-no-magnitude-record-and-no-row-for-z-is-a-2d-sum-written-out.md).
