# 2026-12-01: Linux port: matfx's bump map, dual and env map forms in PC's D3D9 ways (lx30, #4615)

Part of #4615, after lx25's #4694 (the mesh rules and the env map's frame). Port code only (`PC D3D9:`), nothing in
`src/`; the matching builds are unchanged.

**The emulator** (`gl2toes2/`): PC's custom pipelines' texture stage 1 (`SHADERFLAG_PCENVMAP`/`PCENVMAP2`) now
combines its map by an op, `emu_PCSetStageOp` (`EmuPCStageOp`): `PCEnvCombine` is a vec4 whose `w` picks a branch in
the shader. A uniform, not shader flags, because all 32 bits of `curShaderStateFlags` are taken. The ops are the D3D9
forms `effectPipesD3D9.c` uses: the old sum (custom pipelines, matfx's MULTIPLYADD/ADD), `dwEnvMapPixelShader`'s
(the map times its alpha times c0, added), the env map's blended pass (the map times the shinyness, its alpha),
MODULATE, MODULATE2X, alpha-replicated MODULATE, the three-stage BLENDTEXTUREALPHA (the base alone, blended, then
times the diffuse colour), a blended pass's texture times the diffuse colour, and `dwBumpMapPixelShader`
(`(t0 * (1 - t0.a) + t1 * t1.a) * v0`). `emu_ArraysStoredAttrib` adds an attribute to a stored array, with its stride.

**matfx** (`plugin/matfx/mbr/effectPipesMBR.cpp`):

- **Env map**: as `_rpMatFXD3D9AtomicMatFXEnvRender`. One pass where the frame buffer's alpha is used or the mesh is
  opaque (no vertex alpha, material alpha 255, no base texture or one without alpha). A map with alpha goes through
  the pixel shader's sum at the coefficient, a map without through the MULTIPLYADD at the shinyness. Otherwise the
  base pass, then the map blended over it: SRCALPHA/ONE, no base texture, no depth write, black fog.
- **Dual**: as `_rpMatFXD3D9AtomicMatFXDualPassRender` on a card with PC's caps (multitexture, MULTIPLYADD,
  MODULATE2X, more than three stages). On an atomic with a base texture, the single-pass blends are one pass, with the
  second texture in stage 1: DESTCOLOR/ZERO and ZERO/SRCCOLOR are MODULATE, SRCALPHA/INVSRCALPHA is BLENDTEXTUREALPHA,
  DESTCOLOR/SRCCOLOR is MODULATE2X, ONE/ONE is MULTIPLYADD with the diffuse colour, ZERO/SRCALPHA is alpha-replicated
  MODULATE. The texture is read at D3D9's TEXCOORDINDEX set: matfx's atomic instance callback wraps RWMBR's and adds
  `VAT_TexCoord1`, the second set or the first when there's only one. It goes through the dual transform
  (`ApplyAnimTextureMatrix`'s rows); the base transform stays the caller's. Without a base texture, a modulating
  blend is the dual texture alone in stage 0. Every other blend is PC's second pass: on an atomic the texture is at
  the second set and through the dual transform (the base transform is off for it, which Android's left on), with no
  alpha test for the modulating blends and PC's fog colours (black for an added destination, white for a multiplied
  one).
- **Bump map**: as `_rpMatFXD3D9AtomicMatFXBumpMapRender` with ps_1_1. Without a bump texture, a base texture with
  alpha is the bump map. `CalculatePerturbedUVs`'s coordinates come from the atomic's geometry: the light is the bump
  frame's (or the camera's) first light, a direction for a directional or spot light, else the frame's position, in
  object space. Each vertex's tangent comes from its first triangle (the triangle arm: RWMBR's instance has no
  tangents). The pass is one transient array (position, normal, colour, both sets) drawn with `dwBumpMapPixelShader`'s
  op, with no vertex alpha, blending or alpha test. A bump map's env map is a blended pass of its own after it, as PC
  draws it without `dwBumpEnvMapPixelShader` (that shader needs a third texture, which the emulator doesn't have).

**Bug found on the way**: the stage-1 branch lines must end in a space. `PXL` joins lines with nothing between them,
so `else` followed by `fcolor` became `elsefcolor` and every `PCENVMAP` shader failed to compile. Those meshes
(matfx's dual walls here, and the custom pipelines' env-mapped ones too) weren't drawn at all.

**Which surfaces reach matfx on PC** (a scan of gta3.img and gta_int.img DFFs, not committed): atomics with the
building pipeline's ID or night colours go to the building pipelines, and cars to the car pipeline. That leaves, with
an effect: `int_rest_main` (dual, ONE/ONE, interior 1, restaurant FDREST1), `triad_buddha01` (env, Four Dragons,
interior 10), `cj_sphere_tv` (env, a safehouse) and some UV-transform signs. The game's data has no matfx bump map
on PC's matfx pipeline: `tikitorch01_lvs`'s bump-env and `int_boxing07`/`range_main`'s duals have night colours.

**Checked**: offscreen on the RX 5700 XT, sandboxed (own `/dev` with `/dev/dri`, empty `/run/udev`, private
`/tmp`, `--unshare-net`, null sound). A debug switch, not committed, teleported CJ into the interior after the intro
(a test pad FIFO pressing Return through it). In the restaurant (`int_rest_main`, its walls drawn by the dual pass),
the one-pass form and PC's second pass give the same frame to 0.16% of pixels beyond 3% (fog and saturation). Before
the shader fix the walls were missing. In the Four Dragons, matfx env meshes are drawn (about 35 a second), with no
shader errors. **Not checked in a frame**: the bump map (no surface in the data), the env map's pixel shader and
blended pass on a specific mesh, and a side-by-side with the Windows exe.
