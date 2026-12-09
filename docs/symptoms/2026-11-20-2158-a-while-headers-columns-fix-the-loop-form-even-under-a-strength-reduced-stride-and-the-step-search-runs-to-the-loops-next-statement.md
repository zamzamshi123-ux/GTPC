# A `while` header's columns fix the loop form even under a strength-reduced stride, and the step search runs to the loop's next statement

Family: loops

**Symptom:** ours has `for (x = 0; x < N; x++)`, the loop-form sweep didn't flag it, and libGTASA's header row has a
pointer add on it, which reads like a `for`'s step. Or the counter step libGTASA has as a statement sits deep in the
body, several lines past the last body line line-diff mapped.

**Try:** read the header's columns, not what the instructions on them do. A `while (x < N)` header has the keyword's
column, `x`'s at keyword + 7 and the `<`'s at keyword + 7 + len(x) + 1; LLVM's strength-reduced pointer stride lands on
the `<`'s column, and a `for`'s `++` column is absent. `CScriptsForBrains::GetIndexOfScriptBrainWithThisName` (46aa30,
script10.cpp) has header columns 2 and 14 on 664 with `adds r5, #0x14` (the array's stride) at 664:14, the `<` of `while
(loop < 70)`, and the counter's `adds r6, #1` on a line of its own, 672:8. lpf (#3628) landed it, same bytes:

```cpp
    UInt16 loop;
    loop = 0;
    while (loop < 70)
    {
        if (ScriptBrainArray[loop].TypeOfBrain == BrainType &&
            strcasecmp(ScriptBrainArray[loop].ScriptName, pScriptName) == 0)
            return loop;
        loop++;
    }
```

lps's `ev.py` (#3555) had missed five of lpf's ten for two reasons: it counted the stride at a `while` header's `<` as a
header step, as here, and it looked for the step only up to three lines past the last mapped body line
(`HasCarModelBeenSuppressed`'s 230:7, header 224 at 2, 9 and 14, came back with no step at all). lpf's `fm/lpf/ev.py`
searches down to the original line of our first statement after the loop. Over 2,808 loops in 1,687 functions that gave
38 rows against our header and ten `for`s turned into `while`s, all the same bytes: script10 x3, script11, script9,
record.cpp's `+=` on its own line, ControllerConfig's SaveSettings inner loop (step at depth 4), Interior x2 and
VehicleModelInfo's PreprocessHierarchy first loop. In RemoveFromSuppressedCarModelArray an r15c splice puts the step on
its own line for a `while` or a step-less `for` and at the `++` for Android's `for`. Pointer walks are the same shape
with the walk as the step: train.cpp's `RemoveAllTrains` (nst2, #3630) has headers 2490:4/2496:4 with only the keyword,
and the `pTrain = pTrain->pLinkedToForward` steps on their own rows, 2493:22/2499:22. This extends
[11-20-0711](2026-11-20-0711-a-for-whose-counter-step-is-a-statement-at-the-bodys-end-in-libgtasa-was-a-while-and-cl-takes-it.md).
