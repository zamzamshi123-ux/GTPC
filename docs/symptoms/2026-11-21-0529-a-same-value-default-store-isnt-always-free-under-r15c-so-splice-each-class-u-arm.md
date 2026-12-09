# A same-value default store isn't always free under r15c, so splice each class U arm

Family: locals

**Symptom:** a single-return switch would take a `default:` that stores the value the result local already holds, and
[11-20-1028](2026-11-20-1028-a-result-locals-initialiser-holds-its-register-on-every-path-that-reaches-the-return-without-reassigning-it.md)
says r15c folds such a store away without a trace, so libGTASA can't rule it out (class U under #3418's ruling).

**Try:** splice it into Android's file anyway: it isn't always folded. In `CAutomobile::IsDoorMissing(uint32)`
(6a6500, uar #3666), with `bool b = false;` and the door cases written `b = IsDoorMissing(FRONT_LEFT_DOOR); break;`,
an r15c splice into Android's Automobile.h gives libGTASA's code, b's location list (=0, then =1 for the windscreen)
and the epilogue on 378's `return b;`. Adding `default: b = false; break;` changes b's location list in the splice,
so libGTASA's list rules the default out, and the landed form has none:

```cpp
    bool b = false;
    switch (iDoorIndex)
    {
    case CAR_DOOR_LF:
        b = IsDoorMissing(FRONT_LEFT_DOOR);
        break;
    ...
    case CAR_WINDSCREEN:
        b = true;
        break;
    }
    return b;
```

So the same-value arms of
[11-20-1028](2026-11-20-1028-a-result-locals-initialiser-holds-its-register-on-every-path-that-reaches-the-return-without-reassigning-it.md)
are class U only where the splice with the arm and the one without it give the same location lists (`dwcmp
--loclists`), as they did for its five functions; check that for each arm rather than carrying it over.
