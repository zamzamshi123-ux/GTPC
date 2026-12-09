# 2026-12-04: the car pipeline's specular light no longer takes one of RenderWare's lights (GTA_FIXES, from SilentPatch, sp4, #5007)

**Done.** SilentPatch's "lights now get cast on vehicles and peds properly - previously, they would disappear under
some conditions" (SilentPatch for GTA SA, MIT, by Silent, used with his permission; its "all lights get casted at
vehicles" patches of the original's 5d9a88, 5d9a91 and 5d9f1f), rewritten as plain source under `GTA_FIXES`:
`CCustomCarEnvMapPipeline::CustomPipeRenderCB` (CustomCarEnvMapPipeline.cpp) sets and enables its specular light as
D3D9 device light 8, not 1; the Linux port's copy (`PortPipeSetSpecular`, rwmbr_custompipes.cpp) no longer switches
RenderWare's light 1 off.

**Cause, in our source.** RenderWare's D3D9 driver numbers its lights from 0 as it first enables them
(`D3D9LIGHTGETINDEX`, D3D9lights.c): the sun, then the six extra directionals the game's lights use
(`pExtraDirectionals`). For each mesh with a specular map, `CustomPipeRenderCB` called `RwD3D9SetLight(1, ...)` and
`RwD3D9EnableLight(1, TRUE)`, so the specular light replaced whichever of the atomic's lights had index 1 (the first
extra directional, which `CPointLights::GenerateLightsAffectingObject` gives a nearby point light: headlights, a fire,
an explosion), and after the mesh `RwD3D9EnableLight(1, FALSE)` left it off for the atomic's remaining meshes;
`_rwD3D9LightsEnable` only puts it back for the next atomic. So that light came and went on a vehicle's parts
depending on their materials. The Linux port reproduces PC there on purpose (`_rwOpenGLLightEnableIndex(1, FALSE)` in
its specular set-up), so the fix goes to both.

**The change.** Under `#if defined(GTA_FIXES)`: `SPECULAR_LIGHT_INDEX` is 8 (1 otherwise, so the matching builds' code
is the same), past every index RenderWare gives the world's lights; the port's glue keeps light 1 on.

**Checked** by reading only: the index allocation in D3D9lights.c, `RwD3D9SetLight`/`RwD3D9EnableLight`'s caches in
d3d9device.c and the pipeline's calls. Not drawn (it needs a light from the extra directionals on a car with a
specular material, then a mesh after it in the same atomic). The port's change wasn't built here: it is one call
put under `#if !defined(GTA_FIXES)`.

**Next.** #5007's visual items.
