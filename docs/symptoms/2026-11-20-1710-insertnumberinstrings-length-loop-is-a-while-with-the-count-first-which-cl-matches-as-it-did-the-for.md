# InsertNumberInString's length loop is a while with the count first, which cl matches as it did the for

Family: loops

**Symptom:** a string-length loop matched as a `for` that steps the pointer
([decompiling.md](../decompiling.md#loops-loops), `CMessages::InsertNumberInString`'s row), and libGTASA's rows show
a `while` and a body statement that isn't the pointer's step.

**Try:** the `while`, with the count first in its body. In `CMessages::InsertNumberInString` (69de90, messages.cpp)
row 700:9 is the load after `while (` and 702:23 is the count's increment, a line inside the body. lhd2 (#3607)
landed it, same bytes:

```cpp
    OriginalStringLength = 0;
    pCurrChar = pOriginalString;
    while (*pCurrChar != 0)
    {
        OriginalStringLength++;
        pCurrChar++;
    }
```

Only that order matched: `pCurrChar++;` first, or `pCurrChar = pOriginalString;` before `OriginalStringLength = 0;`,
puts the values in other registers. That fits the earlier row, where `while (*p != 0) { p++; len++; }` folded the
pointer into the counter and the pointer set before the counter was 11 bytes off.
