# 2026-11-14: solo56, line-diff.py finds a function whose first instruction is an inline's

**Done**
- `tools/line-diff.py` said `no symbol for Android's definition` for 50eae0 CIdleCam::GetLookAtPositionOnTarget and
  4e4200 CAEPedSpeechAudioEntity::GetSexFromModel (solo55, 11-14-1222). The cause is in `Elf.rows`, not in the
  functions. A leaf function with nothing to push starts on its inline's code. The line table then has two rows at
  the function's address: the definition's own line (Camera.cpp 2474, column 0) and, with prologue_end, the inline's
  (Placeable.h 96). `rows` keeps the last row per address, so `symbol_at` saw Placeable.h as the first row and turned
  the function down.
- `Elf.rows(name, first=True)` keeps the first row per address instead. `symbol_at` now takes the prologue row from it.
  The rest is the same: `rows` without `first`, which the diff uses, and solo40's guard (11-14-0908). The prologue
  row must still be a main-file line in the definition's range, so a function that only inlines ours, whose
  prologue is its own line, is still skipped. Of several candidates, the one with the most main-file rows in the
  range still wins.
- Checked:
  - 50eae0 and 4e4200 now compare, ours and Android's both at similarity 1.0. 4e4200 has one `=shift` that
    Android's text has too.
  - I ran 20 functions that compared before with `-v`, under origin/main's tool and the new one, and their output
    is the same. 11 came from solo46's `ld_*` set and the leads in solo40's journal, and 9 from the scan.
  - The whole scan (`--drafts --fakematch`, 211 functions) under both tools: the same 124 compare, and their JSON
    (hunks, tables, maps) is the same apart from the temporary directory.
- More that compare in the scan: none. 50eae0 and 4e4200 are matched and untagged, so the scan doesn't include them.
  Two scan functions get past the symbol step and now fail later, in "ours doesn't compile in Android's file":
  58a330 CHud::DrawRadar (m_field24, HUD_X) and 58b6e0 CHud::DrawHelpText (m_HelpMessage). Both need a `--prelude`.
  No function in the scan says "no symbol" any more.

**Next**
- Write preludes for hud.cpp's two, which also covers the HUD_X drafts from solo40's list.
