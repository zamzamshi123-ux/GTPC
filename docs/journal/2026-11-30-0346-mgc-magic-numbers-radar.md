# 2026-11-30: (mgc) magic numbers: the radar (#4470, part of #4452)

## Done

- `FrontEnd/Radar.h` gains named `#define`s for:
  - the radar map's tiles: `RADAR_TILE_SIZE`, `RADAR_MAP_HALF_WIDTH`, with the tile-coordinate centre written as
    `RADAR_NUM_TILES / 2`;
  - the radar's place and size on the 640 x 448 screen: `RADAR_LEFT`, `RADAR_TOP_FROM_BOTTOM`, `RADAR_WIDTH`,
    `RADAR_HEIGHT`;
  - its range and zoom: `RADAR_MIN_RANGE`, `RADAR_MAX_RANGE`, `RADAR_PLANE_MIN_RANGE`, `RADAR_FRONTEND_MAP_RANGE`,
    `RADAR_ZOOM_OUT_START`, `RADAR_ZOOM_OUT_END`;
  - a blip handle's layout: `BLIP_INDEX_MASK`, `BLIP_REFERENCE_SHIFT`, `BLIP_MAX_REFERENCE`;
  - the map legend's arrow entries: `LEGEND_ARROW_*`, `NUM_LEGEND_ARROW_COLOURS`;
  - the frontend map's timings, LimitToMap's half size and the zones-revealed threshold.
- `Radar.cpp` uses them. It also uses what already existed: `BLIP_COLOUR_THREAT` and `BLIP_COLOUR_GREEN` in
  SetEntityBlip (Android's form), and the DWARF's `BLIP_HEIGHER_THAN_PLAYER` / `LOWER` / `LEVEL` for the legend icon's
  shape cycle.
- `hud.cpp`: CHud::DrawRadar's radar place and size. Other `40.0f`, `94.0f` and `104.0f` in hud.cpp (the armour and
  breath bars, the vehicle name) are other things' coordinates and stay.

## Learned

- A float literal can become an int macro where an int constant converts at compile time: `/ 500.0f` as
  `/ RADAR_TILE_SIZE` (500), `11.0f -` as `(RADAR_NUM_TILES - 1) -`, and the zoom's `* 170.0f` as
  `* (RADAR_MAX_RANGE - RADAR_MIN_RANGE)`. All fold, so the bytes are the same. `180 - RadarZoomValue` stays an int,
  with a comment: `RADAR_MIN_RANGE` there would make the subtraction a float one.
- Android's text names none of these; its radar is the touch widget's. Every new name is ours, marked
  `// real name unknown`.
