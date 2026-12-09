# 2026-12-04: (num4) the road signs' numbers named (#4452)

CustomRoadsignMgr.cpp's literals were on num3's list as the quad vertex arithmetic.

## Done

- `ROADSIGN_LINE_VERTICES` (each line of a sign is one quad), invented: the geometry's vertex count, the corner table
  and each line's first vertex, UV and colour, and the two triangles' indices.

## Decided

- Comments in place of names: the quads' corner subscripts (from the bottom left, anticlockwise), getCharPXPY's
  cells (column and row in the font's grid, one per character, as Android writes them) and the texture name's 10
  characters. The material colours are the palette's (ROADSIGN_PAL_*), the white prelighting is full colour.
- `#define`s only, no new includes. Same bytes.

`tools/bare-literals.py`: CustomRoadsignMgr.cpp 152 → 143 counted literals; the getCharPXPY cells are most of the rest.
