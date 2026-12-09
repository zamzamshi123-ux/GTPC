# 2026-11-24: FAKEMATCH tags accepted as readable, Game/Renderer, RwStuff and Pipes (fma)

**Done.** The maintainer's 2026-11-24 ruling (step 1, see the RenderWare entry of the same morning) for
`src/Game/Renderer`, `src/Game/RwStuff` and `src/Game/Pipes`, comments only.

Accepted (19 sites): plain locals (Coronas.cpp, font.cpp #2397; fluff.cpp, VisibilityPlugins.cpp #3489;
CustomCarEnvMapPipeline.cpp #2387), single brackets (Shadows.cpp #3818 and #2735, specialfx.cpp #2206, worldscan.cpp
#2749, PC_GrassRenderer.cpp #3136), Shadows.cpp's functional cast and declaration place (#2834), occlusion.cpp's three
if-arms (#2244), d3d9raster.c's RwInt16 cast (#2670), `== true` (#1691) and the second copy of a write after an early
return (#2390).

Kept (unreadable): CustomRoadsignMgr.cpp's 39 dummy floats (#2671); Shadows.cpp's nest of four redundant bracket
pairs in the plane-z loop (#2735: a bracket pad, not a bracket a person would write); skidmarks.cpp's dead block
(#2732); d3d9raster.c's volatile read and goto (#2726) and debug-flag join (#2670). Kept as inlines outside their
own header, under the maintainer's second ruling of the day ("inlines outside of their own .h are most likely wrong
and will impact counts in the normal build"): GetViewMatrix's bodies in Sprite.cpp and occlusion.cpp (#3962),
RemoveTxd/RequestTxd (#3258) and rwD3D9RasterGetTopRaster (#2892).
