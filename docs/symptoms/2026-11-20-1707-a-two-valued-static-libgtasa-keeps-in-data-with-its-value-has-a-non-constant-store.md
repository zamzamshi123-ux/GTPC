# A two-valued static libGTASA keeps in `.data` with its value has a non-constant store

Family: data

**Symptom:** a `bool` static (or global) is only ever set to `true` and `false` in ours, Android's text has one of
those stores as a toggle (`x = !x`), and cl gives the same bytes for both, so nothing in PC's code says which.

**Try:** look at the symbol's section in libGTASA (`llvm-nm`: `d` with its initial value, or `b`). LLVM's GlobalOpt
turns a global whose stores are all constants into an inverted flag in `.bss`, so one that libGTASA keeps in `.data`
with its value has a store that isn't a constant. aud8 (#3609) used this for `CRadar::DrawYouAreHereSprite` (584960):
libGTASA has `ToDisplayPlayer` in `.data` (`d`, 6ae3c8) with value 1, which backs Android's toggle in the 500 ms arm
(unp, #3601) against our earlier `= false`. The toggle's own row (3072:20) is a `movs #0`, as clang folds `!x` where it
knows `x` is true, and cl does the same, so the code alone doesn't tell them apart:

```cpp
    static UInt32 LastFlash;
    static bool8 ToDisplayPlayer = true;

    if (ToDisplayPlayer)
    {
        if (GETTIMEINMILLISECONDS() - LastFlash > 500)
        {
            LastFlash = GETTIMEINMILLISECONDS();
            ToDisplayPlayer = !ToDisplayPlayer;
        }
    }
```

This is what the Android decompilation found when it matched the line: its note there says that with `= false`
(constant stores only) GlobalOpt shrinks the static to an inverted flag in `.bss`, that the toggle keeps it in `.data`
with value 1 as in libGTASA, and that a toggle in the other arm too doesn't match.
