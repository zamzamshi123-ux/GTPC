# r15c keeps a one-`if` range test only in the original's operand order, but two ifs fit either order, so the rows must pick the one `if`

Family: flow

**Symptom:** an early return tests a null, a count and a range (`viewNum >= NumPresetViews`, `viewNum < 0`), and
Android's text or ours could have it as one `if` or as two, with the range's two compares either way round. An r15c
splice of each gives libGTASA's bytes for most of them, so the bytes alone don't say which.

**Try:** splice the forms in both shapes and read them together with the rows. lds7 (#3686) on `RsSetPresetView`
(619780, skeleton.cpp), 164 bytes in libGTASA:

- one `if` with PC's order, `!camera || !NumPresetViews || viewNum >= NumPresetViews || viewNum < 0`: 164/164;
- one `if` with `viewNum < 0` ahead of `viewNum >= NumPresetViews`, bracketed or not, or as
  `!(viewNum >= 0 && viewNum < NumPresetViews)`: 0/164 (clang reassociates the whole chain);
- two ifs, `if (!camera || !NumPresetViews)` and then the range test, with `viewNum < 0` first or second: 164/164
  both (also as `else if` and with the compares bracketed). Three ifs, `viewNum < 0` alone ahead of the count test,
  give 0/164.

So the bytes rule out only the one-`if` form in the other order. The rows decide between the rest: the first `||`'s
short-circuit is at 955:17, `NumPresetViews`' load at 955:21, and the range test clang merged from the last two compares
(`cmp r1, #0x0` at 4d46b6) at 956:9. That is the column of the `||` joining them, as the first token of a continuation
line indented eight columns
([11-20-1052](2026-11-20-1052-a-logical-operator-starting-a-continuation-line-takes-the-short-circuit-branchs-row-so-the-line-break-shows.md)).
Of the layouts spliced, this is the only one that puts it there. What landed, same bytes under cl 13 (skeleton.cpp:441-445):

```cpp
    if (!camera || !NumPresetViews || viewNum >= NumPresetViews
        || viewNum < 0)
    {
        return FALSE;
    }
```

`RsSetNextPresetView` and `RsSetPreviousPresetView` (619840, 619880) came out flat the same way. Their rows (the `||`
at 993:17, `++`/`--` at :9, the call's test at :10) rule out a post-increment and a `? TRUE : FALSE` return. Splices:
`~/.cache/gtasa-pc/fm/lds7/specs/sp*.py` and `sp*.out` (zsrv's machine).
