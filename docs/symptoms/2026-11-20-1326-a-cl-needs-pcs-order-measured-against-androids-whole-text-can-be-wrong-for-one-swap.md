# A "cl needs PC's order" measured against Android's whole text can be wrong for one swap

Family: order

**Symptom:** a comment says cl needs our statement order because Android's differs by N bytes, and libGTASA's rows
contradict our order. `CCurves::CalcCorrectedDist` (43c880, conversations.cpp): ours set `*pInterPol` first, with
"PC sets *pInterPol first (stored before the sine; Android's order is 83 bytes off)" (#1594). libGTASA has
`CorrectedDist += ... Sin(...)` on 492 (492:16, the `+=` at depth 1; Sin's call_line 492) before
`*pInterPol = ... Cos(...)` on 496 (Cos's call_line 496).

**Try:** measure the one swap the rows ask for, in our text, not Android's whole function. The 83 bytes were measured with
Android's text for the whole function. aud6 (#3590) swapped just the two statements in ours and got the same
bytes:

```diff
-    *pInterPol = 0.5f - 0.5f * CMaths::Cos(Current / Total * PI);
     CorrectedDist += (Total / TWOPI) * SpeedVariation * CMaths::Sin(Current * TWOPI / Total);
+    *pInterPol = 0.5f - 0.5f * CMaths::Cos(Current / Total * PI);
```

The same goes for payment costs measured on an older main
([11-20-1052](2026-11-20-1052-re-measure-a-blocked-payments-cost-on-current-main-before-paying-it.md)): a recorded "cl
needs ours" is a measurement of one text at one time. Before tagging or keeping a contradicted order on its strength,
re-measure the smallest change the evidence asks for.
