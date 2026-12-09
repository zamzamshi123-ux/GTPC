# 2026-11-30: (mint) magic numbers: interiors and clothes (#4544, part of #4452)

## Done

- **Android's names** (its Interior.h and InteriorGroup.h), copied with their comments:
  - the tile statuses `TILE_EMPTY` ... `TILE_NOGO`;
  - the interior info types `INTINFO_*`;
  - the local tile axes `INTERIOR_DIR_*`;
  - the group types `INTGROUP_*`.

  Every PC site where Android's text has one of these names in the same place now uses it (a token alignment of
  each PC file against Android's). Then every SetTilesStatus status argument, and the bedroom's `infoType`s, which
  Android writes as a switch where PC has an if chain.
- **New array sizes**, all marked `// real name unknown`:
  - Interior.h: `MAX_INTERIOR_TILES` (30, with the `* 30` row strides and `< 29` edges), `MAX_INTERIOR_GOTO_PTS`,
    `MAX_INTERIOR_EXIT_PTS`, `MAX_INTERIOR_INFOS`;
  - InteriorGroup.h: `MAX_GROUP_INTERIORS`, `MAX_INTERIOR_GROUP_PEDS`;
  - InteriorManager.h: `MAX_INTERIORS`, `MAX_INTERIOR_GROUPS`, `MAX_STEAL_INFO_SETUP_IDS`, `MAX_STEALABLE_INFOS`,
    `MAX_INTERIOR_PEDS`, `MAX_INTERIOR_EFFECT_PARTS`, `MAX_VISIBLE_INTERIOR_EFFECTS`;
  - FurnitureManager.h: `MAX_FURNITURE_ENTITIES` (512), `MAX_FURNITURE_SUBGROUPS` (128), `MAX_FURNITURE` (256).
- **Clothes:**
  - clothes.h's key arrays use the DWARF's `CLOTHES_MAX_MODELS` / `CLOTHES_MAX_TEXTURES`;
  - new `MAX_CLOTHES_RULES` (600) and `CLOTHES_MOTION_STAT_THRESHOLD` (500);
  - ClothesBuilder.h's `PLAYER_IMG_MAX_ENTRIES` (550; directoryBuffer is that many `CDirectory::DirectoryInfo`s),
    `CLOTHES_MAX_BONES` (64), `CLOTHES_BLEND_NUM_COLOURS` (108), `CLOTHES_IGNORE_LIST_SIZE` (8) and
    `CLOTHES_IGNORE_NONE` (0xffffffff);
  - the clothes model slots are ModelIds.h's `MODEL_CLOTHES01` (384). ClothesBuilder.cpp now includes ModelIds.h, last,
    and the build still matches.

About 290 literals.

## Next

- Left: the furnishing's tile offsets and wall ids (0 to 3, one per wall), the random-chance percentages, and the
  infoDir values Android also leaves as numbers; WorkOutRatios' 200/800/1000 stat scaling; the tattoo cheat's 1..8.
