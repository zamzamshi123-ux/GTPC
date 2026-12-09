# 2026-11-19: hd62, Renderer's and RwStuff's IDA placeholders named (#3299)

**Done:** the 58 placeholders defined in src/Game/Renderer and src/Game/RwStuff have names, with their declarations
in Core, FrontEnd and Control; the C-side names of their rows in `config/aliases/`, `config/data/` and
`config/matched/` follow. The two folders go together because Game.cpp declares both's functions side by side.
- From libGTASA's DWARF (3), matched by use: watercannon.cpp's `WATER_CANNON_SPEED_FRACTION` and
  `WATER_CANNON_PUSH_FRACTION` (CWaterCannon::PushPeds), CustomRoadsignMgr.cpp's `pLockedCharsetPalette` (what
  Shutdown unlocks).
- Not in the RW 3.6 SDK's d3d9raster.obj: its symbol table (tools/libraries.py's `members` and tools/coff.py read
  it) names rwD3D9RasterCtor, rwD3D9RasterRenderQuad and the other statics this file already has, but none of
  sub_4c9e80, sub_4cb560, sub_4cb5b0, sub_4cc0c0 or sub_4cc5c0, so those are named in RenderWare's style
  (`rxD3D9VideoMemoryRasterListRemove` after `rxD3D9VideoMemoryRasterListAdd`, `_rwD3D9VideoMemoryRastersOpen` after
  `_rwD3D9VideoMemoryRastersClose`...).
- Invented, with `real name unknown` comments (55): StencilShadows' PC-only functions (`RenderStencilShadows`,
  `CreateStencilShadow`, `AreStencilShadowsEnabled`...), RwCam's Direct3D pools (`D3DPoolsInitialise`,
  `gtaD3D9TextureDestroy` after gtaD3D9CreateTexture...), CStreaming's PC-only txd removal
  (`IsTxdUsedByRequestedModels` after AreAnimsUsedByRequestedModels, `RemoveUnusedTxds`, `RemoveLeastUsedTxds`),
  the fire truck's constants, `EndSnapShot`, `nLastMarkerAlpha`, `IsFoggy`.
