# An early return whose test jumps straight to the one return with no code was an empty arm, and the next test on `else if(` columns its `else if`

Family: flow

**Symptom:** ours returns early on a test (`if (distSqr > 250000.0f) return pAtomic;`) and returns the same value at
the end, and libGTASA has one return: its epilogue is on the final `return` row, and the early test's taken branch
goes straight there with no code of its own. `CCustomRoadsignMgr::RenderRoadsignAtomic` (6ff350): the far test's
`bgt` goes to 1184:2, the return. The next test's row is 1164:10/18, where the far test, a plain `if(` at the same
depth, is at 1160:5/13.

**Try:** an empty arm and an `else if`. Five columns further on is `else ` before the `if(`, so the near test is
the far test's `else if`, and the far arm has nothing in it. uar (#3666) spliced this form into Android's file: r15c
gives the same code, those columns and the epilogue on the return row, where ours and Android's put it on the brace,
and cl gives the same bytes:

```cpp
    // libGTASA has one return (its epilogue on 1184's return row) and the far test's taken edge goes straight to it,
    // with no code of its own, while the near test is that test's `else if(` (1164:10/18, against 1160:5/13)
    if (distSqr > 250000.0f)
    {
    }
    else if (distSqr >= 1600.0f)
    {
        ...
    }
    else
    {
        ...
    }

    return pAtomic;
```

The same scan's other C single return, `RwStreamOpen` (7ecef0, bastream.c), needed only the failure arm's store:
`stream = NULL;` for `return NULL;` (libGTASA's `movs r4, #0` in that arm, the epilogue on 884:5), same bytes under
VC6.
