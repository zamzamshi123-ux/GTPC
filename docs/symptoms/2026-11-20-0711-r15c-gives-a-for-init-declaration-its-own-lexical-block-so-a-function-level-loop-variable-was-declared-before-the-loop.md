# r15c gives a `for`-init declaration its own lexical block, so a function-level loop variable was declared before the loop

Family: loops

**Symptom:** our loop is `for (int i = 0; ...)` (or Android's `for (int32 i = ms_numTags; i--;)`), and libGTASA's DWARF
lists the variable directly under the `DW_TAG_subprogram`, with a `decl_line` before the loop's header.

**Try:** declare it before the loop. Under r15c a declaration in the `for` header gets a `DW_TAG_lexical_block` of its
own, with the variable's `decl_line` on the header line (lps2, #3561, splicing both forms into Android's tag.cpp). So a
variable libGTASA has at function level on an earlier line wasn't declared in the header. Of 1880 `for` loops with a
mapped header, 128 had ours declaring in the header against an earlier libGTASA declaration and 8 the reverse
(`fm/lps2/kit/scope.py`). The clean ones, declared on the line just before the header, all kept cl's bytes:
EventGroup.cpp x9, PedTaskRecord.cpp x6 and Directory.cpp's two `FindItem`s (lps2, #3561), and RpAnimBlendClump.cpp x4
(rsw, #3558):

```cpp
int i;
for (i = 0; i < m_iNoOfEvents; i++)
```

Where the initial value goes (the declaration or the header) isn't decided by this: the zero folds and has no row
either way. tag.cpp's five count-downs (CTagManager::ShutdownForRestart, FindTagDesc, UpdateNumTagged, SetAlphaInArea,
GetPercentageTaggedInArea) have `i` at function scope (38/69/225/173/194) with the `ms_numTags` load on that line at
column 10, and a header with only the keyword's and `i--`'s columns. Spliced into Android's FindTagDesc this gives 52 of
52 bytes, with these rows and scope; the `for`-init form puts `i` in a block:

```cpp
int32 i = ms_numTags;
while (i--)
```

`while (i--)` and `for (; i--;)` give the same rows; Android's own ShutdownForRestart and GetNearestTag use `while`.
CEventGroup::Remove was left: its `i` is at function scope, but our loop is inside `if (pEvent) { ... }`, so a
declaration there is still in a block until the `if`'s shape is settled.
