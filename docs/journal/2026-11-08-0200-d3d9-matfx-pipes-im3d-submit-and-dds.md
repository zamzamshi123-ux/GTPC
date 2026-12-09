# 2026-11-08: D3D9 material effects pipelines, the Im3D submit node, DDS textures and three misfiled core objects

**Done:** part 6 of #341 (built on #956, #971, #996, #1033 and #1046), each SDK object in its own file:
- `src/RenderWare/src/os/win/osintf.c` (new): `_rwpathisabsolute` and `_rwgetcurrenttime`, both matching, from Android.
- `src/RenderWare/src/pipe/p2/p2renderstate.c` (new): all five functions match from Android's source; PC's
  `RxRenderStateVectorLoadDriverState` reads the U and V address modes on their own when `rwRENDERSTATETEXTUREADDRESS` fails.
- `src/RenderWare/src/pipe/p2/p2altmdl.c`: `_rxEmbeddedPacketBetweenNodes` matches; `_rxEmbeddedPacketBetweenPipelines` is a
  draft (16 bytes: newPacket's slot).
- `src/RenderWare/driver/d3d9/nodeD3D9SubmitNoLight.c`: the two node definitions and `D3D9ImmInstanceNode` match;
  `_rwD3D9Im3DRenderOpen` and `rxD3D9SubmitNode` are drafts.
- `src/RenderWare/plugin/matfx/d3d9/effectPipesD3D9.c` (new): 10 of 21 match (pipelines create/destroy/setup, the instance
  callbacks, `RpMatFXGetD3D9Pipeline`, the black render, `_rwD3D9MaterialMatFXHasBumpMap`); the default render, the render
  callback and `_rpMatFXSetupBumpMapTexture` are drafts. `_rpMatFXPipelinesCreate` is a FAKEMATCH (#1055).
- `src/RenderWare/driver/d3d9/d3d9dxttex.c` (new): `RwD3D9RasterIsCompressed` matches; `RwD3D9DDSTextureRead` is a draft.

**Learned:** every object here is the 9044 compiler's, and the drafts are its usual differences: callee-saved pushes on
entry where cl pushes them past an early return (`_rpMatFXSetupBumpMapTexture`, `ApplyEnvMapTextureMatrix`), address-taken
locals in dead argument slots (`_rwD3D9AtomicMatFXRenderCallback`'s lighting), constants kept in registers
(`_rwD3D9Im3DRenderOpen`). New: an inlined `memcpy` into a local array aligns a RenderWare frame, and a two-value test that
compiles to `dec`/`sub` is a switch (two files in symptoms/). The game's matfx env and bump map renders read Rockstar's
`sniperZoomValue` into the effect coefficient. `rpMatFXD3D9VertexShaderAtomic*Render` have no callers or references in the
game.

**Decided:** `ApplyEnvMapTextureMatrix` is written under `NONMATCHING` but not recorded: it's static and only the env map
renders (still in asm) call it, so nothing compiles it. `rxD3D9SubmitNode` is external while it's a draft so that the node
definition can refer to its asm.

**Next:** effectPipesD3D9's big renders (dual pass, env, bump map, `CalculatePerturbedUVs` and the three vertex shader ones),
and d3d9dxttex's DXT decompressors, `DecodeAlpha3BitLinear` and Rockstar's `RwD3D9RasterStreamReadDDS`, are still in asm.
The drafts' comments say what differs.
