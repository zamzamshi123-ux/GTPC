# 2026-12-04: (num6) TxdLoad.cpp's, text.cpp's and savegame_overlay.cpp's numbers (#4452)

## Done

- savegame_overlay.cpp: the headers' existing names for its loop bounds: AERadioTrackManager.h's
  `RADIO_*_HISTORY_SIZE` (the radio history's four lists), specialfx.h's `MAX_NUM_USER_3DMARKERS`, Stats.h's
  `MAX_STAT_MESSAGES`; lines for main.scm's jump over the globals (`ScriptSpace[3]`) and the player's full accuracy.
- TxdLoad.cpp: `sizeof` for CAPS.DAT's four 4-byte reads; a line for `gGameState == 8` (GameState.h's
  GS_INIT_PLAYING_GAME, a header the unit doesn't include, so it stays bare); a comment after the includes for the
  converting screen's layout and colours.
- text.cpp: lines for the three single letters GxtCharToAscii maps (Ñ, ñ, ¿), check_value's 4 bytes and the save
  name's filter; a comment for the upper-case tables' 128-255 range and the file name buffers.

## Decided

- `#define`s and existing names only, no new includes. Same bytes.
- check_value's loop keeps its 4: `sizeof` would make the UInt16 counter's compare unsigned.

`tools/bare-literals.py --per-file`: savegame_overlay.cpp 45 → 33, TxdLoad.cpp 47 → 43; text.cpp 43 (commented 0 → 5).
