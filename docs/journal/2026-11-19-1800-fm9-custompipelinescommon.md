# 2026-11-19: fm9, the four D3D9 render helpers are CustomPipelinesCommon.cpp's (#3021)

**Done:** part of a pass over the 27 FAKEMATCH cleanup issues whose tags all sit in src/Game/Weapons, Pipes, RwStuff,
win or Collision. `D3D9RenderNotLit` (5da640), `D3D9RenderPreLit` (5da6a0), `SetSurfacePropertiesWithSpecular`
(5da790) and `RestoreSurfaceProperties` (5daac0) move from CustomCarEnvMapPipeline.cpp to a new
src/Game/Pipes/MBR/CustomPipelinesCommon.cpp, with their rows in config/matched, config/labels and functions.csv.
#3021's two probes go: the `#pragma auto_inline(off)`/`(on)` round the helpers and the dead `EscapeColour(&color)`
call in `CCustomCarEnvMapPipeline::CustomPipeRenderCB` (5d9900). Both units match, and so does the whole build. The
exes' bytes don't change.

**The evidence:**
- libGTASA has a compile unit `Pipes/MBR\CustomPipelinesCommon.cpp`. It has no code on mobile, as the driver there is
  OpenGL. In the CU order it sits between CustomCarEnvMapPipeline.cpp and PC_GrassRenderer.cpp.
- The original has the four helpers' code at 5da640-5daae0, after CustomCarEnvMapPipeline's last function (5da610) and
  before PC_GrassRenderer's first (5daae0). It has their data (`material`, `surfaceProps`, `whiteColour`,
  8d12d8-8d132c) between CustomCarEnvMapPipeline's `.data` (ends 8d12d8) and PC_GrassRenderer's (starts 8d132c).
- All three pipelines' CustomPipeRenderCB call them: CustomBuildingDNPipeline's (5d66f1, 5d66fd) and
  CustomBuildingPipeline's (5d7a41, 5d7a4d) as well as the car pipeline's. So they're shared code, and the pipelines'
  common file is where shared code goes. Android has its header, CustomPipelinesCommon.h, which the three include.

With the helpers in another unit, CustomPipeRenderCB sees only their declarations. That's what both probes stood in
for: cl can't inline what it can't see, and an unknown callee makes `&color` escape, so the byte copy is scheduled
store by store. inl2 (2026-11-12) and d99 (2026-11-17) had found that the fix was a separate file whose name they
didn't know.

**Also:** the declarations only the helpers used (the D3D9 material types and render-state values, the four
`_rwD3D9*` draw calls, `RwD3D9SetMaterial`, `AmbientSaturated`, the three data externs) move with them. Removing them
from CustomCarEnvMapPipeline.cpp changes nothing there.

**Not settled:** `IsGeometryFlagSet`, the one-line inline the bEnvMap2 test goes through, had been tagged under #3021 by
#3248, but it isn't about the helpers. Written in place, the test is still 951 bytes off from +f3 with the helpers
gone (`!= 0`, bare and `!!` tried). Its tag moves to its own issue, #3470.

**Data:** the helpers' data stays in asm/data/008d12d8_material.asm, declared `extern` in the new file. Defining it
there (a `.data` row for the unit) is left for #2746's data work.
