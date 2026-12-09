# 2026-11-30: (mren) magic numbers: clouds and post effects (#4542, part of #4452)

## Done

About 65 literals behind 22 `#define`s, all invented and marked `// real name unknown`. Android's clouds.h has only
the four already here (`NUM_VOLUMETRIC_CLOUDS`, ...); its PostEffects.h has none.

- `clouds.h`:
  - the sky's tables and their loops: low clouds (12), star positions (9) and stars (11), rainbow bands (6), the random
    values (80, with RenderBottomFromHeight's eight `% 80`s), bottom clouds (28) and fluffy clouds (30);
  - the moon's cycle (31 days);
  - the volumetric clouds: their distance, fade, creation distance ahead, switch height, fader speed and alpha range;
  - the moving fog's wind, spread and fade time.
- `PostEffects.h`: `NUM_HEAT_HAZE_PARTICLES` (180), the grain raster's size (256, and both grain loops), and infrared
  vision's death fade. Render's `CGame::currArea == 0` is `AREA_MAIN_MAP`.

## Left

- Already readable: most of clouds.cpp's and PostEffects.cpp's tuning sits in named locals and statics (Android's
  `createRandomX`, `fDistanceMax`, `m_HeatHaze*`, `fMaxMoveRadius`, ...).
- In clouds.cpp: the sky polys' geometry, colours, UVs, the moon's minutes (`220.0f` and `220` both), the star hours,
  and the immediate-mode vertex limits (2034, 2046).
- In PostEffects.cpp:
  - HeatHazeFXInit's five types (no enum in Android or the DWARF);
  - colours and UVs;
  - Render's no-rain height `900.0f`, which is `WEATHER_NO_RAIN_HEIGHT` from weather.h once #4568 merges;
  - UnderWaterRipple's `640.0f` / `448.0f`, which are skeleton.h's (mcore's) base screen size.
