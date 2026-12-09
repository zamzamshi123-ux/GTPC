# 2026-11-30: (mren) magic numbers: shadows, coronas, point lights and special fx (#4542, part of #4452)

## Done

- `Coronas.h`: the corona textures' count and name length, the flare lists' size, Update's camera look bits and
  brightness frames, LightsMult's floor and rates, GetDayNightBalance's dawn and dusk minutes, the reflections' ground
  test depth, height, range and brightness, the sun reflection's fade distance, distance and segments, the neon fade
  distances, the sun's and its corona's distance, sizes, range and off-screen mark, and RegisterCorona's usual pull
  towards the camera and fade speed.
- `Shadows.h`: the stored, static and permanent shadow counts, the poly bunches and their points, the index fan, the
  script's shadow texture numbers, the usual shadow depth and static shadow draw distance, the vehicle shadows' depth
  and distances, the car light shadow's distance, a tree shadow's keep time and the burnt oil's time and spread
  distance. Shadows.cpp's sector maths uses World.h's `SECTOR_FROM_COORD` and `NUM_SECTORS_X/Y - 1`, and
  RenderBuffer's limits Sprite.h's `TEMPBUFFERINDEXSIZE` / `TEMPBUFFERVERTSIZE`.
- `pointlights.h`: AddLight's camera margin, the fog effect's radii, foggyness, directional length, grids and camera
  distances, and ProcessVerticalLineUsingCache's depth.
- `RealTimeShadow.h`: the shadow count, the shadow cameras' sizes, the blur passes and the fade step and limit.
- `StencilShadows.cpp` (the defines sit with CStencilShadowObject, which only that file declares; StencilShadows.h is
  not included there): the object count, its two types, the raster depth, the volumes' extrusions and the range.
- `specialfx.h`: the bullet traces, streaks and their points, user markers, direction arrows, 3D markers, checkpoints
  and light fxs; the free marker and checkpoint type (257); the no-roof height; the default pulse fraction; the marker
  render, shrink and fade ranges; the bright lights' distances. The marker and checkpoint type tests use the DWARF's
  `MARKER3D_*` / `CHECKPOINT_*` values.

98 new defines, about 320 uses. All names are invented and marked `// real name unknown`: Android's headers only
have the ones that were already here (MAX_NUM_CORONAS, NUM_POINTLIGHTS, the classes' enums).

## Left

- The 2D effect light flags (`m_flags & 0x20`, `0x40`, `0x800`, ...) in ProcessLightsForEntity: they belong in
  2DEffect.h.
- The sun reflection's five places to fade out at, the flare definitions' rows, the light flash timings
  (`& 512`, `& 1024`, `>> 11`, ...), colours, UVs and screen-space vertex maths.
- specialfx's screen definitions and traffic light offsets, the streak and trace vertex colours.
