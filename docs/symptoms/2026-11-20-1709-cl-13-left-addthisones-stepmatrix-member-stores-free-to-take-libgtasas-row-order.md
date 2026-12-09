# cl 13 left AddThisOne's StepMatrix member stores free to take libGTASA's row order

Family: order

**Symptom:** a run of stores to one member matrix (constants and values just loaded) is in another order in ours
than in libGTASA's rows, and cl keeps the order of other stores
([11-20-1526](2026-11-20-1526-cl-keeps-the-source-order-of-same-value-tests-chained-assignments-constant-stores-and-an-x87-copys-store.md):
constant stores to locals, chained assignments), so changing it looks risky.

**Try:** measure it; here it was free. In `CEscalator::AddThisOne` (717970, fluff.cpp) lhd2 (#3607) put the twelve
`StepMatrix` stores in the order of libGTASA's rows 3083-3095, with `bGoingDown` after them at 3097, which took 12
hunks of ours alone to none in an r15c splice, and cl gave the same bytes with ours' old order and with this one
(fluff.cpp 0 failed):

```cpp
    StepMatrix.xz = 0.0f;
    StepMatrix.yz = 0.0f;
    StepMatrix.zz = 1.0f;

    StepMatrix.xy = Forward.x;
    StepMatrix.yy = Forward.y;
    StepMatrix.zy = 0.0f;

    StepMatrix.xx = Forward.y;
    StepMatrix.yx = -Forward.x;
    StepMatrix.zx = 0.0f;

    StepMatrix.tx = StepMatrix.ty = StepMatrix.tz = 0.0f;

    bGoingDown = ArgGoingDown;
```

Ours had had `yx, xz, xy, yy, xx`, then `bGoingDown`, then the other seven one by one. In an earlier draft of the
same function the place of `StepMatrix.xz = 0.0f` did matter (decompiling.md's greedy row: moving it took 13
instructions to 5), so this freedom is the matched function's, not a rule for member stores; measure each run.
