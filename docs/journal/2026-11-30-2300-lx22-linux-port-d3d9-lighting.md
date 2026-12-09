# 2026-11-30: Linux port: D3D9's lighting, material colour, blending, alpha test and fog (lx22, #4602, #4580, #4625, #4453)

The user's ruling (2026-11-30): prefer PC's own code and behaviour. RWMBR's render callback, lights, render states
and shaders were Android's; each place below now follows PC's D3D9 code and is marked `PC:` or `PC D3D9:`. Nothing in
`src/`; the matching builds are untouched.

**Lighting** (`RQES2ShaderBuilder.cpp`, `ImplShader.cpp`, `EmuLighting.cpp`, `opengllights.cpp`):

- `_rwOpenGLLightsSetMaterialProperties` is `RwD3D9SetSurfaceProperties` (d3d9rendst.c): the diffuse from the surface
  (times the colour under `rxGEOMETRY_MODULATE` with a non-white colour, with its alpha), the ambient as
  AmbientSaturated × surface ambient (× colour), `D3DRS_AMBIENT` white, and a prelit mesh's vertex colour as the
  emissive term, or, with a material colour, as the ambient one against `D3DRS_AMBIENT` = the colour, the emissive
  then the colour's ambient (`D3DMCS_COLOR1` for `D3DRS_AMBIENTMATERIALSOURCE`). The emulator's `glColorMaterial`
  was a no-op; it now records `GL_AMBIENT`/`GL_EMISSION` and the shader reads it (`SHADERFLAG_COLORMATERIALAMBIENT`).
- The shader's lit colour is D3D9's fixed function: emissive + global ambient × material ambient + Σ light diffuse ×
  N·L × material diffuse, saturated; alpha the material's diffuse alpha (`D3DRS_DIFFUSEMATERIALSOURCE` is
  `D3DMCS_MATERIAL` on PC). Android's added the vertex colour ×1.5 (shader item 2), multiplied the ambient and
  emissive by the material's diffuse, kept the vertex alpha, and `emu_glLightModelfv` brightened the global ambient
  ×1.5 (gone).
- Lights: `SHADERFLAG_DIRLIGHT1..3`'s three bits are now a count, 0 to 7 directionals (PC's game: pDirect and six
  pExtraDirectionals; D3D9's device lights 8). Android's took three, the third behind `GetMobileEffectSetting() > 0`
  (answered 0, so two). Four more uniform pairs (`DirLight4..7`), and the bones' reserve of vertex uniforms goes from
  32 to 48 (`RQES2Misc.cpp`).
- No mobile specular (`Out_Spec`, shader item 3: the env map's `pow(..., 10)` × coefficient × 2 and the skin's ×0.125):
  PC's D3D9 matfx and skin pipelines leave `D3DRS_SPECULARENABLE` off. No back light (item 4).
- Light indices are D3D9's (`D3D9LIGHTGETINDEX`): a light keeps the index it gets when it first lights something,
  freed when it's destroyed. Android's game kept light 0 for its main light and the rest took the next free slot.

**The car's specular light** (#4625, `rwmbr_custompipes.cpp`): PC sets `specularLight` as device light 1 for a
specular mesh and turns light 1 off after it (`RwD3D9EnableLight(1, FALSE)`). Now the RenderWare light with index 1
is turned off when the specular is set and stays off until the next atomic's lights are set, as on PC. The specular
light's own diffuse is times the material's diffuse, its ambient times the material ambient (the vertex colour when
that's the source). The material is PC's (above), so `SetSurfacePropertiesWithSpecular`'s and RWMBR's no longer
differ; `RestoreSurfaceProperties` only resets D3D9's material cache, which the port doesn't have.

**The default render callback's mesh** (`openglpipe.cpp`'s `_rxOpenGLRenderMeshPC`, used by the default callback and
by PC's custom pipelines through `PortPipeDrawMesh`): `D3D9pipe.c`'s rules. Unlit and prelit with a non-white
material colour under `rxGEOMETRY_MODULATE`, the colour modulates the mesh (`D3DTA_TFACTOR`, new
`SHADERFLAG_PCMATERIALCOLOR`); the custom pipelines' `D3D9RenderPreLit` has no TFACTOR, so they pass `FALSE`. Unlit
and not prelit: black with the texture's alpha and vertex alpha off. A material alpha of 0 is drawn (Android's
skipped the mesh; D3D9's alpha test takes it away). `emu_EnableAlphaModulate` is no longer used there: the alpha is
the material's diffuse alpha when lit.

**Render states** (#4580, `barstate.cpp`, `baintogl.cpp`):

- Blending from the texture is on when the raster has alpha as D3D9 keeps it (`rasExt->alpha`: the TXD's flag; a
  created raster's format, 8888, 1555 or 4444), not "any format but 888". `_rwOpenGLRasterCreate` now sets it
  (Android's left it unset outside the texture readers).
- The alpha test is on while blending is (vertex alpha or a texture's) and `rwRENDERSTATEALPHATESTFUNCTION` isn't
  `ALWAYS`, at `rwRENDERSTATEALPHATESTFUNCTIONREF` (a threshold half a step above the reference for GREATER, below it
  for GREATEREQUAL: the only two PC's game sets), with depth writes on or off. Android's was on for textures with
  alpha only, at a fixed 0.2 (0.5/0.8 for its camera normals and enhanced detail), off without depth writes, and
  ignored both states (shader item 5). Their getters answer too (`RwRenderStateGet` returned FALSE).
- Fog: D3D9's linear table fog over the depth (`gl_Position.w`, W-based), from the camera's fog plane to its far
  plane, taken when `rwRENDERSTATEFOGTYPE` is set (Android's driver refused that state) as
  `rwD3D9RenderStateFogType` does, and the fog colour applied when it's set. Android's took both when fog was
  switched on, which `RenderScene` does before setting the colour: the world's fog was the sky-bottom colour
  `DefinedState` had left. It measured the distance from the camera and clamped at 0.90 (shader item 7).
- `GetMobileEffectSetting` (0) now gates only the back light (off, as PC). `DirectionalLightColourFromDay` is read
  only with camera-based normals, which PC never sets (`rwRASTERCAMERANORMALS` is 0). The GL-extension caps
  (`RQES2Misc.cpp`, docs item 9) aren't changed here.

**Verified** on Xvfb (Mesa llvmpipe), windowed 800x600, `GTASA_PORT_PLAY=1`, sandboxed (`xvfb-check.py`'s bwrap, a
private `/tmp`), the intro's movies skipped by space through XTEST: the intro cutscene (the airport, the police stop
at Grove Street) and the first minutes of play, before and after in the same scenes (PNGs in lx22's scratch). See
the PR for the frames. Not checked against the Windows exe (#4464).

**Left** (sub-issues of #4427): matfx's mesh still Android's for material alpha 0 and unlit material colour (#4615);
no shader for point or spot lights (PC's game uses none on atomics); the side-by-side with the Windows exe (#4464).
