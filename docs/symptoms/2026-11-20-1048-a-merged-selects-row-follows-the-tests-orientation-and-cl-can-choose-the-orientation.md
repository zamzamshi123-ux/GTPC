# A merged select's row follows the test's orientation, and cl can choose the orientation

Family: flow

**Symptom:** a function ends in two constant or value returns that clang merges into one select (`it`/`mov`) before a
single `bx lr` or `pop`, and you want to know which way round the `if` was written.

**Try:** look at which return's row the select sits on. Under r15c it takes the row of the `return -1;`, whichever way
round the test is written (both functions below; aud6 checked 5d8dd0 with a splice of each order, +12:3 and +10:3,
both the `return -1;`). So the row shows where that return is, its line and depth, and through that the test's
orientation. `CLoadedCarGroup::PickLeastUsedModel` (611e90; measured by epi3 #3571, landed by epi4 #3576):

- `if (BestUsage > MaxUsage) return -1; return MI;` puts the select on the first return's row (the `return -1;`
  inside the `if`);
- `if (BestUsage <= MaxUsage) return MI; return -1;` puts it on the last one, right before the brace. That is what
  libGTASA has (the select on 5249:2, the brace epilogue on 5250:1), and cl gives the same bytes:

```cpp
if (BestUsage <= MaxUsage)
    return MI;
return -1;
```

Where the rows allow both orientations, cl's bytes choose. `CCustomCarEnvMapPipeline::pluginSpecMatStreamGetSizeCB`
(5d8dd0) has its select on 1469:3, a depth-2 return, which fits either orientation with an `else` (epi2 #3563). There,
Android's `== -1` order gives cl's `sete` form, 6 bytes off, and `if (ms_specularMapPluginOffset != -1) return
sizeof(...); else return -1;` gives PC's bytes. Which constant ends up added last follows the order the two values are
written in: crI's
[11-20-1028](2026-11-20-1028-a-returned-selects-base-constant-is-the-value-written-second.md).
