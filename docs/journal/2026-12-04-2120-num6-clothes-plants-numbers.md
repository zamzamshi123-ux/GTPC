# 2026-12-04: (num6) ClothesBuilder.cpp's and PC_PlantsMgr's numbers (#4452)

## Done

- ClothesBuilder.h: `CLOTHES_PALETTE_SIZE` (256, invented, marked "real name unknown") for ReducePaletteRaster's
  octree, temporary palette and the scratch pad's offset; a line for the octree pool's 0x3c00 (the rest of the
  16384-byte scratch pad) and for RequestTexture's four special txd slots; a comment after the includes for the blend
  shapes, bone weights, RGBA bytes and stat scales.
- PC_PlantsMgr.h: `PLANT_SLOT_OBJECTS_ONLY` (invented) for the close list an objects-only location triangle goes on;
  PlantSurfPropMgr.h's `PLANTSURFPROP_NUM_PLANTS` for ReloadConfig's loop; a comment in PC_PlantsMgr.cpp (wind,
  ambient colour, lighting) and PC_PlantsMgr_overlay.cpp (plants.dat's columns, the grass sets' subscripts).

## Decided

- `#define`s and existing names only, no new includes. Same bytes.

`tools/bare-literals.py --per-file`: ClothesBuilder.cpp 50 → 46, PC_PlantsMgr.cpp 49 → 46, PC_PlantsMgr_overlay.cpp
33 → 32; the rest is covered by block comments, which the scan doesn't see.
