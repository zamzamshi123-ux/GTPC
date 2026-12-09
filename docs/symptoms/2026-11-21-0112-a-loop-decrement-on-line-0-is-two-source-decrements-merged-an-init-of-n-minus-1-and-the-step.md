# A loop decrement on line 0 is two source decrements merged: an init of `n - 1` and the step

Family: loops

**Symptom:** a count-down loop whose decrement (`subs r1, r0, #1`) has a line-0 row in libGTASA's line table, where
every single-decrement form gives it a row of its own on the loop header. `RsSetModelTexturePath` (619670,
skeleton.cpp) had `i = rwstrlen(x); while (--i >= 0)` in both loops, and libGTASA's decrement is at line 0 in both
(4d45d6, 4d4610).

**Try:** write the decrement in two places, an init of `n - 1` and the loop's step, which LLVM merges into one
instruction with line 0, as it does any two copies
([11-14-0243](2026-11-14-0243-a-line-0-row-on-plain-code-is-two-copies-clang-hoisted-or-merged.md)). aud10 (#3634)
spliced the forms under r15c, all 272 of 272 bytes: `while (--i >= 0)` puts the decrement's row on the header at the
`--` (+2:12), Android's `while (i-- > 0)` at +2:13 and `for (; --i >= 0; )` at +4:12. Only `for (i--; i >= 0; i--)`
and `for (i = i - 1; i >= 0; i--)` give line 0. The counter's location list picks between those: libGTASA has `i` in
r1 only (two ranges), while an init that stores the raw length first (`i = len;`) keeps `i` in the call's result
register too (r0/r1/r0/r1, four ranges). The form that gives the line-0 decrement, the two-range list and libGTASA's
rwstrlen column (+2:16, 11 characters after the indent) for both loops is the one aud10 landed, with the same bytes
under cl:

```cpp
    rwstrcpy(imagePath, objectPathName);

    i = (Int32)rwstrlen(imagePath) - 1;

    for (; i >= 0; i--)
```

Without the cast r15c gives other code (0 of 272). Which 11 characters stand before rwstrlen, and `for (;` against a
`while` with the step last, aren't shown. This replaces
[11-20-2200](2026-11-20-2200-cl-chose-while-minus-minus-i-ge-0-where-r15c-gives-androids-while-i-minus-minus-gt-0-the-same-code-and-rows.md):
the two `while` forms cl chose between weren't row-fitting after all, as the decrement's row rules out both. A line-0
instruction alone doesn't always prove two copies: `GetBoatLook`'s merged `movs r0, #0` is 0:1 under Android's
single-return text too, so splice before reading one as two returns.
