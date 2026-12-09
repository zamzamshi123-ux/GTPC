# 2026-12-04: (num6) Frontend_PC.cpp's numbers (#4452)

Frontend_PC.cpp had no #4452 note: it was left for the port's antialiasing menu work, which has merged.

## Done

- Frontend.h: `NUM_MENU_KEYS` for `key_pressed`'s size and `MENU_KEY_UP`/`MENU_KEY_DOWN` for the two slots
  RedefineScreenUserInput uses; `REDEFINE_BINDINGS_X` and `REDEFINE_EXTRA_BINDINGS_X` for where the redefine screen's
  bindings start (all invented, marked "real name unknown").
- Frontend_PC.cpp: Menus.h's `MENU_TEXT_KEY_LENGTH` for the two GXT key copies, `NUM_OF_CLASSIC_ACTIONS + 1` for
  ControllerList (NULL-terminated at that index), and the names above.
- Comments where a value stays bare: gta_sa.set's 29-byte header read, the bare SCR_DISPLAY_ADVANCED row, path and
  `_strdate` buffers, the stats categories (Android's are bare too), the bar chart's per mille, the `0xba` in the HTML
  stats page; and one after the includes for the menus' layout, font scales and CRGBA components.
- The GTA_FIXES and GTA_PORT blocks are untouched.

## Decided

- `#define`s and existing names only, no new includes. Same bytes.

`tools/bare-literals.py --per-file`: Frontend_PC.cpp 135 → 126 (commented 3 → 8), Frontend.h 4 → 3.
