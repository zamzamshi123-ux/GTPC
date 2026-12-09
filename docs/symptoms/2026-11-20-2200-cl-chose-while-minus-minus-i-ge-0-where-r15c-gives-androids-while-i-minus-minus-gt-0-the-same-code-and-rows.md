# cl chose `while (--i >= 0)` where r15c gives Android's `while (i-- > 0)` the same code and rows

Superseded by docs/symptoms/2026-11-21-0112-a-loop-decrement-on-line-0-is-two-source-decrements-merged-an-init-of-n-minus-1-and-the-step.md: libGTASA's decrement is on line 0, which neither `while` form gives (aud10, #3634), so cl's choice wasn't between row-fitting forms; RsSetModelTexturePath is now `i = (Int32)rwstrlen(x) - 1; for (; i >= 0; i--)`.

Family: loops

**Symptom:** a count-down from a length, `for (i = len - 1; i >= 0; i--)` in ours, where libGTASA's header has only the
keyword's column and its decrement isn't an add-immediate step the loop-form sweep can place.

**Try:** splice the `while` forms under r15c, then let cl choose among those that fit. In `RsSetModelTexturePath`
(619670, skeleton.cpp; nst2 #3630, lpf's lead) our `for` doesn't give libGTASA's code under r15c (276 bytes against
272). Android's `while (i-- > 0)` and `while (--i >= 0)` both give its code and the same rows, the test at the keyword
(896:5, 917:5), so libGTASA can't tell them apart. cl can: Android's form is 176 bytes off at +3b (PC decrements before
the test, `dec`/`js`), and `--i >= 0` gives the same bytes:

```cpp
    rwstrcpy(imagePath, objectPathName);
    i = rwstrlen(imagePath);
    while (--i >= 0)
    {
        if (imagePath[i] == '.')
```

Both loops of the function took it. That's a spelling picked by cl among forms the original's debug info backs equally,
as with
[11-20-1052](2026-11-20-1052-cl-picks-between-row-fitting-forms-by-a-float-tests-sense-jp-or-je-after-test-ah-41h.md)'s
float tests.
