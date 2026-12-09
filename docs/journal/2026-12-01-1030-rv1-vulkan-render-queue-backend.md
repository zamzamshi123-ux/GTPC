# 2026-12-01: a Vulkan backend for RWMBR's render queue, rq/vulkan (rv1, #4687)

**Done:**

- `port/linux/renderer/RWMBR/SDK/rq/vulkan/` (about 2,000 lines, the port's own): every command of
  `rq/RQCommands.inl` on Vulkan 1.3 (dynamic rendering, extended dynamic state) with `VK_KHR_push_descriptor`, on
  SDL2's Vulkan surface. Built with `-DGTASA_PORT_RENDERER=vulkan` in place of `rq/es2` (keeping its shader builder);
  the default build is unchanged. docs/linux-port.md#vulkan has the design: images keep GL's row order (nothing
  flipped while drawing, depth mapped to 0..w, GL's CCW is Vulkan's CW), the swap's pass turns the back buffer up
  through PC's gamma table, shaders are `RQES2ShaderBuilder.cpp`'s GLSL ES turned into GLSL 4.50 and compiled with
  shaderc (once per source, so per flag set), pipelines cached by shader, vertex layout, topology, blend and depth.
- The glue is split along the backends (as rv3's #4685 plan wants): `glue/rwmbr_os.cpp` keeps the OS layer, the
  start-up and what both share (the back buffer's size, the screenshot frames and writer, the gamma table, vsync);
  GL's context, back buffer and swap moved unchanged into `glue/rwmbr_gl.cpp`; `PortRendererCreateContext` and
  `PortRendererMakeCurrent` are each backend's. `RQCaps` and `RQMaxBones` moved from `RQES2Misc.cpp` to
  `rq/RenderQueue.cpp`. The window is made with `SDL_WINDOW_VULKAN` in a Vulkan build (`GTASA_PORT_VULKAN` on
  `window_sdl2.cpp`, with `PortWindowCreateVulkanSurface`).
- nix/linux-port-shell.nix: vulkan-loader, vulkan-headers and shaderc (the user's OK in #4683), and `VK_DRIVER_FILES`
  set to Mesa's lavapipe. No validation layers.

**GL against Vulkan** (lavapipe, LLVM 21, 256 bits; both builds with the scene hook, each run with
`side-by-side.py linux`, then `compare GL VK`; 800x600 back buffers):

| scene | mean A (GL) | mean B (Vulkan) | mean abs diff | >24 levels | PSNR |
|---|---|---|---|---|---|
| front end (Game menu, frame 2000) | 18.4 12.2 2.5 | 18.4 12.2 2.5 | 0.0 | 0% | 72.2 |
| grove-noon | 90.4 122.8 100.6 | 90.4 122.9 100.7 | 0.9 | 1% | 33.0 |
| grove-night | 65.0 56.1 30.8 | 65.0 56.1 31.0 | 0.4 | 0% | 41.8 |
| grove-fog | 135.5 141.3 131.2 | 139.5 145.2 135.2 | 13.7 | 17% | 22.7 |
| car-close | 109.5 128.7 108.3 | 109.5 128.8 108.4 | 0.6 | 1% | 38.1 |
| skyline | 114.2 182.3 168.5 | 114.3 182.3 168.5 | 0.5 | 0% | 37.9 |

What differs: the peds (the scene hook keeps some walking; they're elsewhere in each run), single texels at the edges
of the alpha-tested foliage, and in grove-fog the moving fog's 350 sprites, which lx33 showed are placed by the
game's rand at a different place in every run (two GL runs of it differ by 7.6 too); the scene under them is the
same. The front end frames 2500 also agree (|A-B| 0.0 by region); the frames in the movies and the intro cutscene
differ in timing only.

**Left** (sub-issues of #4682): #4716 memory sub-allocation and device-local buffers (one allocation per resource
today), #4717 on-disk SPIR-V and pipeline caches (first-use stalls on lavapipe), #4718 the render check, window
screenshots and CI, #4719 x86-64/aarch64/macOS (MoltenVK has no triangle fans) and real GPUs. The runtime choice
between the backends is #4685 (rv3).
