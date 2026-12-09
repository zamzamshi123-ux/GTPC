# 2026-12-04: (num3) the font's numbers named (#4452)

font.cpp's glyph metrics were on num1's list of files that aren't simple tuning.

## Done

- `font.h`, all invented and marked `real name unknown` (Android has the literals): the font textures' grid
  (`FONT_TEXTURE_COLUMNS`, `FONT_TEXTURE_ROWS`, `FONT_TALL_TEXTURE_ROWS`, a double as the original divides by it), a
  glyph's size in texture coordinates (`FONT_GLYPH_U`, `FONT_GLYPH_V`, `FONT_TALL_GLYPH_V`), the first glyph drawn in a
  short cell (`FONT_FIRST_SHORT_GLYPH`, 192) and fonts.dat's widths a line (`FONT_PROP_WIDTHS_PER_LINE`).
- The `FO_PS2_*` enum for the button sprites Initialise loads (Init_overlay.cpp) and Shutdown deletes (the d-pad's
  four, `FO_PS2_DPAD_UP` up to `FO_PS2_CROSS`); GxtCharMakeUpperCase's 32 as `'a' - 'A'`.
- Comments for what stays bare: PrintChar's texture insets, the 3-character tokens, the buffers, FindSubFontCharacter's
  code-to-glyph map, foreign_table's codes, RemapCharacterWithoutGraphic.

`tools/bare-literals.py --file Renderer/font.cpp`: 117 → 92 counted (the rest: the sub-font map's codes, the insets,
the 255 caps, the token arithmetic).

## Decided

- `#define`s and existing enums only, no new includes. Same bytes.
