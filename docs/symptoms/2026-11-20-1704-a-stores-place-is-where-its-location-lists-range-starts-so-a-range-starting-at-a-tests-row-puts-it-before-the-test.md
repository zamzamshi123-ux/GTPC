# A store's place is where its location list's range starts, so a range starting at a test's row puts it before the test

Family: order

**Symptom:** a run of stores to locals sits next to an `if` (ours after it, Android's text after it too), the stores
have no rows of their own (clang folds the constants into the local's location list), and the rows alone can't say
which side of the `if` they were written on.

**Try:** read where each local's location-list entry for the new value starts. In
`CCam::Process_1rstPersonPedOnPC` (50eb70, Camera.cpp) the DWARF gives `AlphaStep`, `AlphaMultiplier`, `BetaStep` and
`BetaMultiplier` a first entry of constant 0 from the block start and a second entry (`0x3c75c28f` = 0.015f,
`0x3dcccccd` = 0.1f) that starts at 0x3cc0ba, the first instruction of the `if (Mode != MODE_SNIPER_RUNABOUT)` row
(5024:6). An r15c splice of Android's file with the stores after the `if` puts the switch that follows at +0x4c; with
the stores above the `if` it is at +0x3a, libGTASA's. aud7 (#3606) moved them, and Camera.cpp's whole file stayed at
0 failed:

```cpp
        TargetCoors = ThisCamsTarget;
        AlphaStep = 0.015f;
        AlphaMultiplier = 0.1f;
        BetaStep = 0.015f;
        BetaMultiplier = 0.1f;
        if (Mode != MODE_SNIPER_RUNABOUT)
            FOV = 70.0f;
```

A range starting at a test's first instruction means the value was set before the test, not inside or after it. The
same kind of reading for constants after an `if` is in
[11-20-0136](2026-11-20-0136-a-location-list-of-constants-after-an-if-is-an-update-not-a-fresh-store.md) and for
initialisers in [11-20-1524](2026-11-20-1524-an-equals-k-entry-at-a-locals-start-tells-t-r-equals-k-from-a-default-arms-r-equals-k.md).
