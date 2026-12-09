# 2026-12-04: (num3) the radar's numbers named (#4452)

Radar.cpp was one of the files num1 listed as not simple tuning: its blip shapes, sizes and the map legend's switches.

## Done

- `Radar.h`, all invented and marked `real name unknown` (Android has the literals):
  - `BLIP_COLOUR_RED_ALT` (5) and `BLIP_COLOUR_BLUE_ALT` (6), GetRadarTraceColour's repeats of red and blue.
  - DisplayThisBlip's force: `BLIP_DISPLAY_BY_LEGEND` (-99, DrawRadarSprite's), `BLIP_DISPLAY_PLACES` (1),
    `BLIP_DISPLAY_OTHERS` (2) and `BLIP_DISPLAY_PEOPLE` (3), which Draw's loop goes through.
  - The legend's icon size and text offsets (`RADAR_LEGEND_*`), the blips' and the runway's half sizes, the map's "you
    are here" sprite (`MAP_HERE_HALF_SIZE`, `MAP_HERE_DISTANCE`), the radar edge test (`RADAR_BLIP_EDGE`), the runway
    lights (`RUNWAY_LIGHTS_RANGE`, `RUNWAY_LIGHT_STEP`, `RUNWAY_LIGHT_TIME`) and the 3D markers over blips
    (`BLIP_MARKER_*`).
- `Frontend.h`: the map legend's five groups (`MAP_LEGEND_GROUP_*`, m_field45's indices), named for what Radar.cpp
  reads each for.
- Names already in main used where it's the same quantity: `NUM_LEGEND_ARROW_COLOURS` for ArrowBlipColour's
  definition, `RADAR_NUM_TILES - 1` for RemoveMapSection's range, `RADAR_WIDTH` for the searchlight circle's scale,
  Streaming.h's `STRFLAG_DONTDELETE | STRFLAG_FORCE_LOAD` for RequestMapSection's 10, and the `RADAR_AIRSTRIP_*` enum
  for SetupAirstripBlips' distances.
- Comments for what stays bare: the legend arrow's and ShowRadarTraceWithHeight's shapes (outline and fill sizes),
  DrawRadarMask's corners and quarter circles, ClipRadarPoly's quad and its 8-point result, the tile name's buffer, the
  searchlight circle.

`tools/bare-literals.py --file FrontEnd/Radar.cpp`: 278 → 215 counted. What's left is mostly CRGBA colours, the
shapes' sizes the comments explain, and Frontend's blip tables.

## Decided

- Frontend.cpp's legend menu keeps `m_field45[0]` to `[4]`: they're the menu's rows, set one by one.
- `RADAR_LEGEND_ICON_SIZE / 2` folds to the same 8.0f. `#define`s and existing enums only, no new includes. Same bytes.
