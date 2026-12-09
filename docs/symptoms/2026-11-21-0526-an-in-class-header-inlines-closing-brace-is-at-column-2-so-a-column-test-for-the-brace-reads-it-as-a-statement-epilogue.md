# An in-class header inline's closing brace is at column 2, so a column-1 test for the brace reads it as a statement epilogue

Family: tools

**Symptom:** a scan of libGTASA's epilogue rows
([11-19-1233](2026-11-19-1233-a-ret-row-at-the-closing-brace-is-a-return-per-path-a-return-var-has-a-row-of-its-own.md))
says a function has one shared `return var;` (its epilogue on a row at a statement's column, not on the brace), and
the source has nothing of the kind to change. `CTaskSimpleSlideToCoord::Clone` (66d300): the epilogue is on
TaskGoTo.h's 1913:2, which uar's re-scan (#3666) took for a statement at column 2.

**Try:** compare the epilogue's column with the column of the body's own keywords (`switch`, `if`) rather than with 1.
A member function defined in its class has its closing brace one tab in, `\t}`, so its brace row is column 2, while its
statements are deeper. 1913:2 is Clone's brace, so it returns per path, as ours does. The real single returns uar
landed in headers had the epilogue at the column of the `switch` keyword itself: `CAutomobile::IsDoorReady` and
`IsDoorMissing(uint32)` have theirs on Automobile.h 297:6 and 378:6, the `switch`'s column, and with the
door cases written `b = IsDoorReady(FRONT_LEFT_DOOR); break;` and one `return b;` an r15c splice into Android's header
gives libGTASA's code, b's location list and that epilogue row (Android's `return IsDoorReady(...)` per case puts it on
the brace), and cl gives the same bytes:

```cpp
    // one return, as libGTASA's inline has it (its epilogue on Automobile.h 297's `return b;`, at the switch's depth):
    // the door cases assign b and break, as in IsDoorFullyOpen and IsDoorClosed
    bool b = false;
    switch (iDoorIndex)
    {
    case CAR_DOOR_LF:
        b = IsDoorReady(FRONT_LEFT_DOOR);
        break;
    ...
    case CAR_WINDSCREEN:
        b = true;
        break;
    }
    return b;
```
