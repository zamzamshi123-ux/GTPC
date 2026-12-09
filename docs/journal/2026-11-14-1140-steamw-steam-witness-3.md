# 2026-11-14: steamw, Steam's build as a second witness for nine more rewritten drafts

**Done**
- Ran `dual.py --nonmatching --diff` (VC10 against Steam, all pairs `certain`) on 4cc970, 6af420, 6aab50, 436540,
  41da30, 4dd4a0, 4eccf0 and 430050, and fixed what the diffs showed at source level. Skipped 48a320 (idainl matched
  it) and 527fa0 (idareg's).
- **6af420** `CAutomobile::PlaceOnRoadProperly` **matches**: each second test is Android's nested if/else with the
  body in both arms and `bHeightFound = true;` after it, which VC10 and cl 13 both merge into Steam's and 1.0's one
  body. cl 13 matches byte for byte (the crack's patch there is undone in the compact exe), so it's `matching`.
- **430050** `GenerateOneRandomCar`: the FractionBetweenLinks clamp in each arm, 466 -> 166 masked, 0x12c frame.
- **4eccf0** `ProcessMissionAudioEvent`: mesh gate tests `!= 0` with the arms swapped, case 1131 ahead of 1145,
  433 -> 367.
- **6aab50** `CAutomobile::PreRender`: both gas tests `CMaths::Abs(GetGasPedal()) > 0.0f`, 444 -> 438.
- **41da30** `CCarAI::UpdateCarAI`: fStaticTimeToGetOut as a default and an if (VC10 273 -> 266; cl 13 unchanged).
- **4dd4a0**: VC10 is Steam's but for one constant Steam changed; **436540**: VC10 is Steam's but for the wobble sums;
  **4cc970**: VC10 is Steam's exactly with `raster->cFormat * 256` in both format tests (cl 13 then gives
  `movzx; shl` where 1.0 has `xor; mov ah`). Notes in each draft's comment.

**Learned**
- A VC10 diff that loads a value per path, or duplicates a block per arm, means the source wrote that code in both
  arms (symptom 2026-11-14-1140-steam-shows-*). Both exes' block order tells an if's then-arm and a case's place.
- One differing immediate can be the re-release's own change: check 1.0's bytes at the same site before chasing it.
- `dual.py --diff`'s output is easiest read through a sequence diff with relocations and jump-table bytes masked
  (build/steamw/seq.py in this worktree).

**Next**
- 436540: what makes the original's x and y wobble sums two expressions (only casts that change the sum's type split
  them in VC10, with the wrong shift or schedule).
- 4cc970: an expression that is a shift for cl 13 (`mov ah`) but that neither compiler folds into a byte test.
- 4eccf0: the remaining case blocks against Steam's layout, case by case.
