# 2026-11-08: Frontend.cpp part two

**Done:** three more of `Game/FrontEnd/Frontend.cpp`'s PC-only bodies match, written from the asm (#181):
`SwitchMenuOnAndOff`, `PrintBrief` and `PrintStats`. `DrawBackground` is a draft at the same size as the original.
`m_field8` is now Android's `BriefDisplay` (PrintBrief and AdditionalOptionInput use it as Android's
`AdditionalOptionInput` does), `m_field35` is declared, and `CPad::ClearMouseHistory` is a member, as every caller passes
the pad (accepted again in Pad.cpp).

**Learned:** the three symptoms of today's date: parentheses keep a chain of float constants apart, `0.7f * 0.7f` is a
constant one ulp under `0.49f`, and a cast at each use keeps a converted byte in `ebx` where a `uint8` local spills it.
`SwitchMenuOnAndOff` needed `CurrentOption = 0` in both arms of the cheat test; hoisted above it, the store and the test
swap. `DrawBackground` inlines `StretchX`/`StretchY` in the user-track block and calls them in the others, and inlines
`GetEscapeJustDown` once and calls it twice, and cl did the same from plain source.

**Decided:** `DrawBackground` stays a draft: the original keeps three identical top-right background cases as three blocks
with the width in different scratch registers, and cl merges two of them whatever the case order (all 120 tried).

**Next:** `PrintMap` (0x11f0), `DrawStandardMenus` (0x1fa0, Android has it) and `AdditionalOptionInput` (0x1990, an aligned
frame, the map's controls) are left. The four older drafts (`DrawWindow`, `DisplaySlider`, `ProcessFileActions`,
`CalculateMapLimits`) are unchanged; `CalculateMapLimits`'s operand order makes no difference to cl.
