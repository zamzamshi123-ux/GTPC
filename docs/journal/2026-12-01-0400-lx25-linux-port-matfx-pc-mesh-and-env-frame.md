# 2026-12-01: Linux port: matfx's mesh and environment map in PC's D3D9 forms (lx25, #4615)

Part of #4615. Port code only (`plugin/matfx/mbr/effectPipesMBR.cpp`, `PC D3D9:`), nothing in `src/`.

**Done**, each from PC's `src/RenderWare/plugin/matfx/d3d9/effectPipesD3D9.c`:

- **The mesh** (`_rwD3D9AtomicMatFXRenderCallback`): a material alpha of 0 is drawn (vertex alpha on, as for any alpha
  under 255; Android's skipped the mesh), and matfx takes no material colour unlit (its stages have no TFACTOR; the
  colour lx22's default render callback left set is cleared). Unlit and not prelit, every mesh is drawn black and
  opaque with no texture and no effect (`_rpMatFXD3D9AtomicMatFXRenderBlack` after TFACTOR 0xff000000).
- **The environment map's frame** (`ApplyEnvMapTextureMatrix`): with `envMapData->frame` the texture transform is the
  inverse of the frame's LTM times the camera's, `right` negated, position cleared, then the half-scale-and-offset
  matrix; without it, that matrix alone. The map goes through the emulator's texture stage 1 of PC's custom pipelines
  (`emu_PCSetEnvMap`, `SHADERFLAG_PCENVMAP`): D3D9's camera-space normal, the transform's columns as the rows, added
  times the shinyness (`D3DTOP_MULTIPLYADD` with TFACTOR; `D3DTOP_ADD` at 255 is the same sum). Android's put the frame
  in a GL_TEXTURE matrix that the ES 2 shaders never read, and its `SHADERFLAG_ENVMAP` normal was 0 on an unlit mesh.
- **`rpMATFXEFFECTDUALUVTRANSFORM`**: the dual pass with the third pass's dual data over the base texture through the
  second pass's UV transform, as `_rpMatFXD3D9AtomicMatFXDualPassRender` reads them; Android's switch fell to the
  default render.

**Left (#4615):** the bump map's perturbed coordinates (`CalculatePerturbedUVs`: Android's draws the bump texture
twice with the base coordinates), the dual pass's one-pass stage forms (the port keeps the second blended pass), the
env map's blended second pass (PC's for a mesh with vertex alpha, a material alpha under 255 or a base texture with
alpha: the map over what's drawn at SRCALPHA/ONE, unlit, black fog; here it's always the one-pass sum) and its pixel
shader for a map with alpha.

**Checked:** builds, and a `GTASA_PORT_PLAY=1` run to play draws as before (offscreen on the RX 5700 XT, sandboxed).
No matfx effect was reached: a counter in the render callback (not committed) saw fewer than 200 matfx meshes in a
minute and a half at Grove Street, none with an effect, even with an M4 or a Desert Eagle given to CJ. So none of the
above has been seen in a frame; a scene with a non-car env-mapped object is still needed, against the Windows exe
(#4464).
