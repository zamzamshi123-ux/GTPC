# A DWARF local with a location means not every arm returns, even under a brace epilogue

Family: flow

**Symptom:** libGTASA's epilogue rows sit on the closing brace, which by
[11-19-1233](2026-11-19-1233-a-ret-row-at-the-closing-brace-is-a-return-per-path-a-return-var-has-a-row-of-its-own.md)
means a return per path. Our text (or Android's) assigns a result local in each arm and returns it once, and the DWARF
lists that local.

**Try:** look at the local's location before you turn every arm into a return. If every arm returns, the local is never
assigned and has no location. So a location means at least one arm still assigns it, while the brace shows that some
other arm returns. `CAEVehicleAudioEntity::GetFlyingMetalVolume` (4f6150, epi2 #3563) has two epilogues at 8469:1, and
the DWARF gives `Volume` a location (d0). Spliced under r15c, the forms where every arm returns lose that location. Only
this form gives both libGTASA's rows and its location list, and cl gives the same bytes for it:

```cpp
if (fTurnSpeedSqr < 0.00001f * 0.00001f)
    return -100.0f;
else
    Volume = 10.0f * CAEAudioUtility::AudioLog10(fTurnSpeedSqr);

return Volume;
```

A local with no location points the other way. `CCurves::CalcSpeedVariationInBend` (43c660, #3563) has its epilogue at
267:1, and the DWARF's `ReturnVal` (curves.cpp:245) has no location, so each of the three arms returns its value
directly. `ReturnVal` stays declared but unused, with a comment saying so. cl gave the same bytes there too.
