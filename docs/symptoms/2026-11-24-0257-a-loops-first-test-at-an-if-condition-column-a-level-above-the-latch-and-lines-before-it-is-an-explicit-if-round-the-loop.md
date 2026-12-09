# A loop's first test at an `if (` condition column a level above the latch, and lines before it, is an explicit `if` round the loop

Family: loops

**Symptom:** a `while` loop over a list compiles to a test before the loop and a test at the latch. In libGTASA the
first test's row is a few lines above the latch's, at the column of an `if (` condition one level shallower than the
`while`, and the body's rows are a level deeper than ours.

**Try:** write the guard as an `if` round the loop. cl 13 folds the repeated test, so the bytes don't change.
`RsDestroyPresetViews` (6198c0) has the `PresetViews` load and its `cbz` at 1046:9, the latch's `cmp r5, #0x0; mov r4,
r5; bne` at 1049:9, the description test at 1052:17, its Free at 1054:17 and the view's Free at 1056:13 (re-read). The
file is indented with four spaces, as the `PresetViews = NULL;` and `NumPresetViews = 0;` stores at 1061:17 and 1062:20
show. So 1046:9 is `if (` at depth 1, 1049:9 is a `while` keyword at depth 2, three lines on, and the body is at depth 3
with the description's Free at depth 4. lds21 (#4000) wrote it that way (skeleton.cpp:397-410):

```cpp
    if (PresetViews)
    {
        view = PresetViews;
        while (view)
        {
            ptr = view->next;
            if (view->description)
            {
                CMemoryMgr::Free(view->description);
            }
```

The exact splice matches every row from the test on with the same line steps (12 column mismatches before, 1 after),
and `view`'s list became libGTASA's (R5 alone, where it was R4 then R5). A `for` loop gives the same rows, and a
`do`/`while` puts the latch on the wrong line. libGTASA's DIE order, `ptr` before `view`, isn't reproduced by any form
lds21 tried, the swapped declaration included, so declaration order doesn't decide it.
