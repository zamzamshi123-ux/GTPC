# A Sqrt record with no Magnitude record and no row for z is a 2D sum written out

Family: floats

**Symptom:** ours takes a 2D distance through a CVector with z cleared (`vecOffset.z = 0.0f;` then `Magnitude()`) or
through `Magnitude2D()`, and cl 13 gives the same bytes for the dead `z` store and for the helper, so the bytes can't
say what the original wrote.

**Try:** look at libGTASA's records for the line. If it has a `CMaths::Sqrt` record and no `Magnitude`/`Magnitude2D`
one, and its rows leave no line for a z store, the original wrote the sum of squares itself. `CPhoneInfo::GrabPhone`
(454010, mth #3730): x and y are their own subtractions on 549 and 550 (a vsub at :43 each, no `operator-` record, so
Android's `pos - CVector(CoorX, CoorY, 0.0f)` doesn't fit either) and Sqrt is inlined at 551, the next line. Without
the `z` store it's the same bytes (phones.cpp:137-139):

```cpp
vecOffset.x = ms_aPhone[i].vecPosition.x - CoorX;
vecOffset.y = ms_aPhone[i].vecPosition.y - CoorY;
fDistance = CMaths::Sqrt(vecOffset.x * vecOffset.x + vecOffset.y * vecOffset.y);
```

The other way round, a `Magnitude` record where ours has `Magnitude2D` means a 3D length of a vector whose z was
zeroed or never set. `SteerAIBoatWithPhysics*` (428be0, 428de0, 429090) inline `Magnitude` at 9920, 10013 and
10120 where PC's speed is 2D. There Magnitude gives other bytes, so PC's text stays with RV notes (carctrl.cpp:7303,
1974, 2063). A z cleared on one path only shows as a predicated store
([11-21-1958](2026-11-21-1958-a-predicated-store-of-0-0-with-no-record-is-a-conditional-zero-store-so-libgtasas-dist2d-zeroes-z-and-calls-magnitude.md)).
