# 2026-11-18: #3265, TriStripStripTris's initial offset and trial setup order (no natural form matches)

**Done:** tried 17 spellings of the pass-top setup, the initial edge selection and the join of `TriStripStripTris`
(759790, `src/RenderWare/world/bameshop.c`) with `try-func.py --symbol _TriStripStripTris`. Each one changed the matched
body in one place, starting from #3272's text, except v1, which is Android's whole arrangement. The FAKEMATCH tag and the
code are unchanged.

| # | Change from the matched text | Result |
|---|---|---|
| v1 | Android's form: `bestOffset = 0;` at the pass top, the selection writes `bestOffset`, then `cacheOffset = bestOffset; bestSize = 0; trisUsedTemp = trisUsed;` and the if/else select before the label | frame 0x44 → 0x4c, 1866 bytes off, 0x8fc long |
| v2 | join `bestOffset = cacheOffset;` in place of `bestOffset = offset;` | **matches** (the same text, spelled differently) |
| v3 | join order `cacheOffset`, `bestOffset`, `trisUsedTemp` | 9 bytes off at +4bb |
| v4 | join `bestOffset = cacheOffset = offset;` | **matches** (the same text, spelled differently) |
| v5 | `bestSize = 0;` moved from the pass top to the join, select left at the top | 0x905 long, 1819 off |
| v6 | select moved from the pass top to the join, `bestSize` left at the top | 0x8f9 long, 1804 off |
| v7 | `case 0: offset = cacheOffset;` (Android's, no `% 3`) | 0x8fa long, 909 off from +123 |
| v8 | `bestSize = 0;` after the select instead of before it | 13 bytes off at +12f |
| v9 | join order `trisUsedTemp`, `bestOffset`, `cacheOffset` | 4 bytes off at +4c5 |
| v10 | the selection writes `bestOffset`, join `trisUsedTemp = trisUsed; cacheOffset = bestOffset;` | 0x914 long, 1817 off from +24 |
| v11 | the selection writes `cacheOffset`, join `trisUsedTemp = trisUsed; bestOffset = cacheOffset;` | as v10 |
| v12 | v10 with the join's two lines swapped (Android's order) | as v10 |
| v13 | v11 with the join's two lines swapped | as v10 |
| v14 | `bestSize = 0;` and the select moved to the start of the else arm (before `i = 1`) | 192 bytes off from +12b |
| v15 | `trisUsedTemp = trisUsed;` moved to the pass top (before `bestSize = 0;`) | 0x90c long, 1915 off |
| v16 | the select as `currentAttempt = preprocess ? 0 : 3;` | 0x906 long, 1866 off |
| v17 | the select as `currentAttempt = 3; if (preprocess) currentAttempt = 0;` | 0x902 long, 1831 off |

**Learned:**
- Each of the three things the tag names is pinned on its own. A one-place change to any of them breaks the match:
  - The selection must write `offset`, a local that the switch after the label sets again. Writing the selection into
    either local the trials carry round the goto loop (`bestOffset` or `cacheOffset`, v10 to v13) costs 0x14 bytes
    from +24 on, whichever order the join uses.
  - `bestSize = 0;` must come right before the if/else select at the pass top (v5, v6, v8, v14).
  - The join must save `trisUsedTemp`, then `cacheOffset`, then `bestOffset` (v3, v9, v15).
- Only v2 and v4 also match, and both say the same as the matched text. Neither is any closer to Android.
- Android's `case 0: offset = cacheOffset;` doesn't match. The PC body needs the `% 3`, so the PC source wasn't
  Android's text in at least one other place.
- The issue asks for a check against Android's DWARF line table (`tools/lines.py` in the Android repo). That wasn't
  possible on this machine: neither `lib/armeabi-v7a/libGTASA.so` nor `llvm-dwarfdump` / `llvm-objdump` is there.
  Android's source puts the setup after the selection (its `nextAttempt:` comment shows its author read the line table
  there), and v1 shows that order doesn't give the PC bytes.

**Decided:** notes only (Refs #3265). v2 and v4 are no more natural than the current text, so the code stays.

**Next:** with the Android binary and llvm tools available, run `tools/lines.py` on Android's
`TriStripStripTris`. Look at where the line table puts `bestSize = 0` and the `currentAttempt` select relative to
the bin search. If they sit on the pass-top lines, the PC order is the original after all and the tag can go.
Otherwise the two builds' sources differ here.
