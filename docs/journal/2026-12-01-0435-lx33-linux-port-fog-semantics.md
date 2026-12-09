# 2026-12-01: Linux port: PC's fog against D3D9 and wined3d, the FOGGY_SF difference (lx33, #4580)

**Done:**

- Settled the one renderer difference lx31's side-by-side found (#4464, PR #4710): in FOGGY_SF the port was 10-25
  levels lighter at middle distance than the Windows build under wine. **It isn't the fog state.** With
  `CClouds::MovingFogRender` switched off in both builds (a scratch-only toggle), the fog scene agrees like the
  clear ones: 8x8-block difference 2.4, region means within 0.5 levels (11.5 in lx31's run). The difference was
  the moving fog: 350 sprites of fog colour + 132 and alpha 8-20, placed at random within 58 units round the
  camera. The port and wine use the same rand (MSVC's), but each build calls it a different number of times before
  the scene, so each puts the sprites elsewhere. Two wine runs agree with each other (4.2) and two port runs don't
  (7.6). With the sprites placed from a private generator in both builds (scratch only), the frames' means agree
  within 1 level (141.5/147.1/137.1 against 140.6/145.7/136.1); what's left is the sprites' drift between the frame
  they were placed on and the capture.
- What PC asks for, from its own code: `d3d9rendst.c` sets linear `D3DRS_FOGTABLEMODE` with `D3DRS_FOGVERTEXMODE`
  none when the device has `D3DPRASTERCAPS_FOGTABLE` and `D3DPRASTERCAPS_WFOG` (vertex fog otherwise), never
  `D3DRS_RANGEFOGENABLE`, and `FOGSTART`/`FOGEND` from the camera's fog and far planes when the fog type is set.
  `d3d9device.c`'s perspective projection has `_34 = 1, _44 = 0`, so D3D9 uses eye-relative (w) depth for that
  table fog, per pixel (Microsoft's "Pixel Fog (Direct3D 9)": w-based with WFOG unless the projection's fourth column
  is (0, 0, 0, 1)). The game's pipelines are fixed-function. RW's generated vertex shaders (skin, matfx) write
  `oFog` from the same planes, which table fog ignores.
- The port (lx22's #4656) already used w (`gl_Position.w`, eye depth from `glFrustum`) and the same planes, but
  clamped the factor in the vertex shader. Table fog is per pixel, so `RQES2ShaderBuilder.cpp` now hands on the
  unclamped ratio, which is linear in eye z and so exact when interpolated, and clamps it in the pixel shader
  (`PC:` marked, port-only file). Before, a triangle reaching nearer than the fog plane got fog across its whole
  width.
- wined3d 11.0 does what D3D9 says here (dlls/wined3d/glsl_shader.c, utils.c, shader.c): table fog with a
  perspective projection makes `WINED3D_FFP_VS_FOG_DEPTH` with `ffp_varying_fogcoord = abs(ec_pos.z)`
  (`gl_Position.w` for a vertex shader, `VS_FOG_W`), and `(end - fogcoord) * scale` is clamped per fragment. So
  wine is a fair reference for this fog.

**Numbers** (side-by-side's 8x8-block difference against the Windows build, 800x600; "seeded" = the moving fog
placed alike):

| scene | before (lx22's fog) | after |
|---|---|---|
| grove-fog, moving fog off | 2.4 | 2.9 (the port's two runs differ by 1.1) |
| grove-fog, seeded | 7.1 | 7.8 (sprite drift; means within 1 level either way) |
| grove-noon (SUNNY_LA, fog plane 100) | 2.8 | 2.9 (before/after 0.3 apart) |
| underwater (Santa Maria Beach, -4 m: UNDERWATER's fog plane 5) | 1.5 | 0.8 |

**Learned:**

- Underwater uses the same table fog (the timecycle's underwater colours, far clip and fog plane through
  `RenderScene`'s states), and it matches. The clamp fix shows most there: big sea-floor triangles cross the near
  fog plane. Other weathers differ only in their planes: fog planes of -111 to 111 against far clips of 150-1500.
- The scene hook needs the moving fog fixed before any FOGGY_SF frame can be compared region by region. The scratch
  toggles used here (`GTASA_NO_MOVINGFOG`, and `GTASA_MOVINGFOG_SEED` placing all 350 sprites from an LCG of its
  own once the camera is the scene's) belong in #4710's `scene-hook.patch` if it's wanted. They aren't in this PR, so
  it doesn't stack on #4710.

**Next:** none for the fog. A real D3D9 driver would still be the final word, but D3D9's definition and wined3d agree
here.
