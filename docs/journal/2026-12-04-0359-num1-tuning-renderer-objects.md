# 2026-12-04: (num1) the renderer's and objects' tuning literals explained (#4452)

Part of the leftover pass on #4452, as the earlier tuning PRs did: one comment per tuning-heavy file, before its first
function, saying its bare float literals are tuning and arithmetic with no name known, and how many of their values
Android's file of the same name also has as literals.

## Done

Renderer's specialfx, clouds, Coronas, weather, Shadows, PostEffects, RealTimeShadow, PointLights, birds, fluff, glass
and watercannon; RwStuff's VisibilityPlugins; Objects' BreakObject and Object. Comments only.

## Learned

- Android's files have 90-100% of these files' float values, and name none of them.

## Decided

- Radar.cpp, font.cpp and streaming.cpp don't get this comment: Radar's leftover floats are the blips' and legend's
  shapes, font's are glyph metrics, not tuning; they're left for a pass of their own.

## Next

- The remaining smaller files (audio managers, scripts, peds, buildings, interiors).
