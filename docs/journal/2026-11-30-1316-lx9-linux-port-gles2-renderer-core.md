# 2026-11-30: Linux port: RWMBR's GL ES 2 driver on PC's RenderWare 3.6, the front end draws (lx9, #4449)

**Done:**

- Android's RWMBR driver (`driver/mbr`, `rq`, `rq/es2`, `gl2toes2`, about 11k lines) copied into
  `port/linux/renderer/RWMBR/SDK` with Android's relative layout, plus the few `OSWrapper` headers it includes. Its
  includes of RWMBR's core headers land on one-line shims to `renderer/rwmbr_pc.h`: PC's d3d9 `rwcore.h`/`rpworld.h`
  and what RWMBR's core adds (ES 2 platform ids, raster private flags as 0, `RWERROR`). It compiled against PC's
  RenderWare 3.6 with a handful of `PC:` edits (listed in docs/linux-port.md#the-renderer-portlinuxrenderer). The
  device interface matched: `RwDevice`, the standard functions, the raster plugin, `RwRaster`'s and `RwCamera`'s fields
  are RenderWare 3's on both. RWMBR's core differences that showed: `RwRaster::dbEntry` (the texture database) and a
  16-bit `privateFlags`, the memory functions' hint, `_rwPalQuant*` (PC's are public `RwPalQuant*`).
- Public headers: the SDK's d3d9 ones stay. The 2D vertex is D3D9's, so Im2D swaps red and blue in a copy.
- `renderer/glue/rwmbr_os.cpp`: Android's `OS_*` on pthreads, the render queue's start (from `_rwOpenGLOpen`), the
  back buffer framebuffer at the mode's size, blitted with its aspect into the window at the swap, and
  `GTASA_PORT_SCREENSHOT`.
- The SDL2 window asks for GL ES 2.0, 24-bit depth, 8-bit stencil; `platform.h` gains the context calls.
- `render_null.cpp` keeps the video modes (now also sizing the back buffer) and the D3D9 entry points for both
  renderers; its null device is built only without GL ES 2.
- A heap overrun once the level loaded: `CCustomCarPlateMgr` writes its 64x16 `rwRASTERFORMAT888` plate at 4 bytes a
  pixel, D3D9's X8R8G8B8, where RWMBR's 888 is packed 24-bit. 32-bit 888 rasters are now 8888.
- Issues: #4578 (world/atomic pipelines, lights, Im3D), #4579 (D3D9 raster semantics still Android's), #4580
  (Android render-state behaviours: blend from the raster format, mobile effect gates).

**Verified** (port only, nothing in `src/` changed; gates: build `matches`, both exes 23343eaae1b8ec10, normal exe
equal to config/gta_sa_normal.sha256, try-func `0 failed`, non-matching `built`, check-relocation 0 bytes with no
pointer, link7 `--check` 0, count-windows `--shifts -2:2 --check` OK, gen-ide `--check` OK):

- Xvfb, Mesa llvmpipe (OpenGL ES 3.2 Mesa 26.3.0): the NVIDIA splash, the main menu (fonts, Vinewood backdrop) and the
  loading screen draw, in the right colours. Windowed 800x600, and full screen under openbox: 800x600 scaled to
  1280x960 in the 1280x1024 window, bars top and bottom. `GTASA_PORT_PLAY` runs into the game (state 9) and exits 0.
- The headless build and `-DGTASA_PORT_RENDERER=null` still build.
- pkg-config found a 64-bit libGLESv2 first when the calling shell's `PKG_CONFIG_PATH` held devenv's x86-64 entries:
  `env -u PKG_CONFIG_PATH nix-shell ...` (noted in docs/linux-port.md).

**Left:** 3D (#4578, #4450, #4451), shaders and post effects (#4453), raster semantics (#4579), render states
(#4580). The swap ignores `rwRASTERFLIPWAITVSYNC` (no swap interval set). A driver without GL ES 3.0's blit draws
unscaled. Not tried on a real GPU or display.
