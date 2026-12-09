# 2026-12-04: (num6) the interiors' numbers (#4452)

num5's #5030 did InteriorGroup.cpp; the furnishers and the manager had no note, and Interior.cpp only num1's float
one.

## Done

- Interior.h's (and Android's) `INTINFO_DESK` and `INTINFO_SHOP_SHELF` for the two AddInteriorInfo calls that passed 6
  and 8; `TILE_WINDOW`, `TILE_FURNITURE`, `TILE_ROUTE`, `TILE_GOTO_PT` and `TILE_EMPTY` in SetTilesStatus, as Android
  has them; Object.h's `GAME_OBJECT` for the furniture's ObjectCreatedBy.
- InteriorManager.cpp: InteriorGroup.h's `MAX_GROUP_INTERIORS` for the three loops over a group's interiors; lines for
  the bounding box's 8 corners and the near-entity buffer.
- A comment after the includes of InteriorOffice.cpp, InteriorShop.cpp, InteriorLounge.cpp, InteriorBedroom.cpp and
  InteriorKitchen.cpp, and an int note beside num1's float one in Interior.cpp: directions 0 to 3 (`(dir + 2) & 3`
  the opposite one), percentage rolls, the layout in tiles, the exit points by index. Android writes all of them as
  literals.

## Decided

- Existing names only, no new includes. Same bytes.

`tools/bare-literals.py --per-file`: Interior.cpp 91 → 85, InteriorManager.cpp 33 → 30, InteriorOffice.cpp 49 → 48,
InteriorShop.cpp 35 → 34; the rest is covered by the block comments, which the scan doesn't see.
