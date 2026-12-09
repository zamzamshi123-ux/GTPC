# 2026-11-15: the Steam exe as second witness for game drafts without a steam.csv row (steamdr)

**Done:** found the Steam counterpart of 15 game drafts that `config/steam.csv` doesn't map (they aren't rewritten
functions) by the closest VC10 instruction sequence between their neighbours' rows, and compiled each draft and the
forms its comment records with both compilers. Table: ~/.cache/gtasa-pc/nearmiss/steam-drafts.txt.

- **588050 `CRadar::DrawBlips` matches**: the first `TransformRadarPointToScreenSpace` takes `CVector2D(0.0f, 0.0f)`.
  VC10 then gives Steam's 5a59f0 byte for byte (only `FrontEndMenuManager`'s member offsets differ, Steam's
  CMenuManager being 4 bytes off there), from 576 bytes.
- **5ea220 `CPedAttractorManager::IsApproachable` matches** in the DWARF's text (clangcol's `DotProduct(n, vPedPos) +
  d`, `DotProduct(w, n)`, the constant first in the compare), which was 15 bytes off when recorded and now matches; VC10
  gives Steam's 606ff0 byte for byte with it.
- 4e2ee0: `fRatio = (fForwardSpeed - 0.0f) / 1.0f;` from Steam's `fldz; fsub`: cl 13 5 -> 0 masked (3 bytes of branch
  displacement left in the later clamps); Steam's bike clamp exactly.
- 6e91d0: the index test YLoop first, as 1.0's asm and Steam both have (Android tests XLoop first): 106 -> 103 masked.
  Steam rules out the four Start*Waves locals escaping: VC10 from the plain text has Steam's frame.
- 4e7990 and 554fe0: VC10 compiles the draft's text to Steam's bytes exactly; every alternative form recorded for
  4e7990 takes VC10 off Steam.
- Steam's copies of Resolutions, 5d8590 and 629920 are changed code; 575130 (PrintMap) and 747eb0 (MainWndProc) have no
  close Steam function.
- Not done: 738b20 (the permission system refused a variant run), and no form tests on the mapped drafts beyond their
  current text.

Helpers: build/sd/ in the worktree (copied to helpers/steamdr/): steamfind.py (find a draft's Steam function),
dualx.py (dual.py with one extra steam.csv row), var.py (named variants measured with rank-drafts and dualx).
