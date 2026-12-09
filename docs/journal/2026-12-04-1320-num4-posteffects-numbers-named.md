# 2026-12-04: (num4) the post effects' numbers named (#4452)

PostEffects.cpp's literals are the members' initial values, screen quads, colours and the heat haze settings.

## Done

- PostEffects.cpp, invented: `PE_QUAD_NUM_VERTICES` and `PE_QUAD_NUM_INDICES` (the filters' screen quad: pe_vertex,
  pe_index, its unread copy and the three draws) and `NUM_FX_SPEED_VARS` (FX_SPEED_VARS' speed bands and the loop down
  them).
- Existing names: dma.h's `DEFAULT_SCREEN_WIDTH` for Grain's 640.

## Decided

- Comments in place of names: the members' initial values (tuning, named by the members they set), the grain raster's
  bytes, each heat haze type's intensity and speeds, and the quads written out vertex by vertex in
  ImmediateModeFilterStuffInitialize, HeatHazeFX and Radiosity.
- `#define`s and existing names only, no new includes. Same bytes.

`tools/bare-literals.py`: PostEffects.cpp 255 → 246 counted literals.
