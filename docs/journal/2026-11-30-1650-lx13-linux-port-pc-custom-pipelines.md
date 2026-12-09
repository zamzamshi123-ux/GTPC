# 2026-11-30: Linux port: PC's building, day/night building and car pipelines on RWMBR's (lx13, #4451)

**Done:**

- `port/linux/renderer/pipes/`: PC's `CustomBuildingPipeline.cpp`, `CustomBuildingDNPipeline.cpp` and
  `CustomCarEnvMapPipeline.cpp` (src/Game/Pipes/MBR's, built with the game's flags in the GL ES 2 build), with what was
  D3D9's going through `renderer/glue/custompipes.h` and each such place marked `PC D3D9:`. The rest is PC's code as it
  is: the plugins (night colours, env map material and atomic data, specular data) and their stream reads, the
  materials' pass masks, `nvc`'s CPU blend of the day and night colours into the prelit ones, the second env map's
  movement, `CClouds::RenderHorizon`'s specular light. `render_null.cpp` keeps its stand-ins only for the null
  renderer. CustomPipelinesCommon.cpp has no counterpart: its four helpers are D3D9 calls only.
- `renderer/glue/rwmbr_custompipes.cpp`: the pipelines on RWMBR's atomic all-in-one node (as Android's own
  CustomBuildingPipeline.cpp and CustomCarEnvMapPipeline.cpp build theirs), the default render callback's mesh draw,
  and an instance callback that writes the whole vertex on a reinstance. RWMBR's default one writes only the locked
  parts into a new, uninitialised buffer; Android never locks its buildings' colours (its shader mixes two tables), but
  PC's `nvc` locks the prelit colours of every day/night building whose balance moved. The car pipeline's vertices also
  give the shader their second texture coordinates (`VAT_TexCoord1`).
- D3D9's texture stage 1 and the car pipeline's light 1 as emulator terms (`gl2toes2/ImplPCPipes.cpp`, three new
  `SHADERFLAG_PC*` bits and seven uniforms in `RQES2ShaderBuilder.cpp`/`RQES2Shader.cpp`):
  - the env map at D3D9's camera-space normal (`D3DTSS_TCI_CAMERASPACENORMAL`: RWMBR's view space with z the other
    way, as `_rwD3D9CameraBeginUpdate`'s view matrix has it) or at the second texture coordinates, through the texture
    transform's rows, divided by the third for the car's first env map (`D3DTTFF_COUNT3 | D3DTTFF_PROJECTED`);
  - combined as PC's stages do: added times TFACTOR's shininess (`D3DTOP_MULTIPLYADD`; the day/night pipeline's stage
    reads `D3DTA_DIFFUSE`, so its map is scaled by the vertex colour, a PC quirk kept), or blended by TFACTOR's alpha
    (`D3DTOP_BLENDFACTORALPHA`, the car's second env map, `xvehicleenv128`);
  - D3D9's specular for one directional light with no local viewer (the material's specular times the light's 0.65,
    `N·H` to the material's power, added after the stages), plus that light's 0.75 ambient and 0.25 diffuse.

**Verified** on Xvfb (Mesa llvmpipe), windowed 800x600, `GTASA_PORT_PLAY=1`, frames 1200-2400 of eight runs: the intro
(Liberty City, then Grove Street at dusk) draws as before with the day/night buildings' prelit colours blended on the
CPU (balance 0.49-0.5 logged in a debug run, reinstanced each time without damage), and the cars through PC's pipeline.
Every car in these frames takes the second env map (`xvehicleenv128`, the moving one) and the specular light; no
material with PC's first env map (camera-space normal) or a building env map was in view, so those two forms are
unchecked in frames. Side by side with the same build's effects switched off (a debug switch, not committed), the
police car's panels and roof show the sheen and the specular highlight. Rebased on #4618 (skin2 and matfx), a last run draws the peds whole with the cars and buildings as above. #4601's crash still ends runs past ~2,400
frames. The `-DGTASA_PORT_RENDERER=null` build still builds and links. Nothing in `src/` changed; matching gates: see
the PR.

**Left** (sub-issues of #4427): the first env map and the buildings' env maps checked in frames against the Windows exe
(a scene with them, #4624); `RwD3D9SetLight(1, ...)` replaced RenderWare's light in slot 1 on PC, where the shader adds the
specular light next to the three directionals; PC's `SetSurfacePropertiesWithSpecular` material (emissive from the
prelit colour under `rxGEOMETRY_MODULATE`) against RWMBR's `_rwOpenGLLightsSetMaterialProperties` (#4602's lit
materials, #4625); the rest of #4451 (d3d9raster, d3d9texdic, TexturePool, RwCam, StencilShadows, Main.cpp).
