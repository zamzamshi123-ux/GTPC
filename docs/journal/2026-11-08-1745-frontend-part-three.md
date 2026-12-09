# 2026-11-08: Frontend.cpp part three

**Done:** `CMenuManager::DrawStandardMenus` (0x1fa0) matches, from Android's source with PC's sizes, options and save
slots (#181). `PrintMap` and `AdditionalOptionInput`, PC-only bodies that Android's MobileMenuMap.cpp took over as
Menu_MapRender and Menu_MapUpdate (whose names they use), are drafts: `AdditionalOptionInput` is four bytes off, `PrintMap`
differs only in the x87 stack in one loop's tests. PC's `DrawRadarSectionMap` lost its opacity parameter (its matched row
renamed), `DrawBlips()` its argument, and `CPad` gained `GetMsWheelForward`/`GetMsWheelBackward` as inlines.

**Learned:** the five symptoms of today's 1745 files: case order decides tail merging, a negated x87 compare means an `||`
with swapped branches, a constant at a join is an assignment in that branch, a ternary's setcc follows the written
condition, and the map functions' PC signatures. `(x / 128.0f) * 7.0f` needed parentheses again (part 2's symptom), and
`0.7f * 0.6f` is the slot font's width as `0.7f * 0.7f` was the brief's.

**Decided:** both map functions stay drafts after about fifteen variants each. In `AdditionalOptionInput` the first inlined
`CalculateMapLimits` adds `MAP_OFFSET_X + NEW_MAP_SCALE` where ours adds them the other way round, while the second inline
matches; no source order changed it. In `PrintMap` the original keeps each converted loop index on the x87 stack where cl
multiplies from memory.

**Next:** those two differences; the older drafts `DrawWindow`, `DisplaySlider`, `ProcessFileActions`, `CalculateMapLimits`
and `DrawBackground` are unchanged. `RedefineScreenUserInput` belongs to Frontend_PC.cpp.
