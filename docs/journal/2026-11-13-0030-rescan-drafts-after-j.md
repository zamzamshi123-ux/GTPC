# 2026-11-13: rescan, the game drafts after /J

**Done:** compared every cl 13 game draft (236, status `nonmatching` under `config/matched/Game`) on main 6941b09dc
with `try-func --flags /DNONMATCHING --diff`, ranked by normalised differing instructions, against the same scan from
15:40 the day before (6b4e6e129, 275 drafts).

- 39 of the old rows are gone (all matching now), 14 drafts are closer, 2 are further off (GetControllerSettingTextKeyBoard
  52fe10 by one instruction, Process_DW_BirdyCam 51b850, in #2019's Camera.cpp), 220 are unchanged.
- Only CWaterLevel::CalculateWavesForCoordinate (6e6ef0) matches as it is, and it was already known to: compiling its body
  changes RenderHighDetailWaterTriangle_OneLayer (6e8780), so it stays a draft.
- No draft has a char-signedness difference left: across all 236 listings there's no aligned pair that differs only in
  `movsx`/`movzx`, `jl`/`jb`-style jumps or `setl`/`setb`-style sets. #2091 already gave the drafts Android's char forms
  where that mattered, so `/J` explains none of the remaining gaps.
- FAKEMATCH #1003: CPopulation::LoadPedGroups (5bcfe0) and LoadCarGroups (5bd1a0) match with Android's `char line[1024]`
  and no casts, now that char is unsigned. The blank test stays before the zero test (`line[start] <= ' ' &&
  line[start] != '\0'`): Android's order is 48 and 241 bytes off, as it was before `/J`. That's the PC source's own
  order, with the same meaning, so it isn't marked.
- FAKEMATCH #887's remaining half (`else bFoundExtraCol = false;`) still makes LoadCutsceneData_preload (5b05a0) match;
  without it one byte (a jump target) differs, as before.

**Next:** the closest drafts now are tie-shaped (x87 operand order, a register swap, swapped stack slots): 5ea220,
4a1940, 66ebe0, 501960, 4d8490, 5e2530 (an `xor dl`/`xor cl` swap only), 687530 (the break-fight MagnitudeSqr's term
order only). They need the count/order techniques, not char forms.
