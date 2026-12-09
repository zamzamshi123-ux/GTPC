# An inlined call's parameter locations give the argument order by their kinds

Family: order

**Symptom:** a commutative helper or operator (`DotProduct`, `operator+`, `FromAdd`, `CMaths::MultNorm`) takes its
arguments in one order in our text, cl 13 gives the same bytes in either order, and the rows have no column that
separates them.

**Try:** read the kind of location each of the inlined call's `DW_TAG_formal_parameter`s has in libGTASA, and splice the
swapped text into Android's file under r15c to see whether every parameter then matches (arg, #3490; lds, #3482). A
parameter keeps a register when its value is pointer-held (a member, `*p`, a matrix row), has no location when it's a
local SROA split up, and has a `const_value` when it's a constant, so a swap shows as two kinds exchanged. arg paired
16,648 rows' inlined calls this way; each swap it landed made all the function's inlined parameters match (score n/n),
and several splices went byte-exact with it (`CCurves::CalcCurvePoint` five times, `PlacePedAtEffect`,
`CTaskComplexBeInCouple::GetPartnerSide`):

```diff
-            resultCoor = startDir * CurrentDist_Time + startCoors;
+            resultCoor = startCoors + startDir * CurrentDist_Time;
-    vUsePos.FromAdd(vScaledForwardDir, vAttractorPos);
+    vUsePos.FromAdd(vAttractorPos, vScaledForwardDir);
-    float fDist = DotProduct(vRight, pPed->GetPosition()) + fPlaneDist;
+    float fDist = DotProduct(pPed->GetPosition(), vRight) + fPlaneDist;
```

In `CPointLights::GenerateLightsAffectingObject` (6ffbb0) the colours are MultNorm's first argument, as libGTASA's
inlined `a` holds the colour (231-233), and a constant parameter (`2.0`, `0.0`) pins its own position:

```cpp
Multiplier = CMaths::MultNorm(
    Multiplier, CMaths::Max(0.0f, CMaths::MultNorm(DotPr - 0.5f, 2.0f)));
...
CMaths::MultNorm(aLights[Light].Red, Multiplier),
```

Compare parameters by name and count a parameter with no concrete DIE (abstract only) as "no location", or the most
common swap, a local against a pointer, is invisible. A register-against-register difference counts only when the
splice is byte-identical. Skip nested chains (a helper inlined in another inlined function of Android's file compares
Android's text of the outer one), and constructor parameter names that differ between libGTASA and Android's headers.
cl's x87 DotProduct can care about the order: `CAECollisionAudioEntity::ReportCollision`'s DWARF order
`DotProduct(*pvNormal, GetUp())` is 2 bytes off at +a1 (tagged #3487), where 6 other functions kept their bytes. The
`const &` argument in memory is [11-14-0420](2026-11-14-0420-an-inlined-calls-argument-in-memory-is-the-only-one-with-a-location.md).
