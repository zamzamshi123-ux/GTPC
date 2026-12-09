# 2026-12-01: the Vulkan backend's memory, caches on disk, render check, window screenshots and CI (rv4, #4716, #4717, #4718)

Part of the renderer options (#4682), rv1's #4687 follow-ups. Port code only (rq/vulkan, the platform layer's cache
folder and render check, render-check.sh, linux-port.yml): nothing in `src/`, the matching builds unchanged.

**#4716, memory and uploads** (`rq/vulkan/RQVKMemory.cpp`, `RQVKDevice.cpp`):

- A sub-allocator of our own (no VMA): 64 MiB blocks (or an eighth of a smaller heap) per memory type, buffers and
  images in separate pools (so `bufferImageGranularity` never matters), a first-fit free list joined on free, a block
  of its own for half a block or more, persistently mapped where host-visible; an empty block is freed when its pool
  has another empty one.
- Static vertex and index buffers are device-local, copied from the frame's ring by an upload command buffer submitted
  before the frame's own (each update makes a new buffer, so draws recorded earlier still read the old one, as on GL).
  Where the device's memory is the host's (integrated GPU, CPU: lavapipe) they're written in place;
  `$GTASA_PORT_VULKAN_STAGING=1/0` forces either. Texture mips go through the upload commands too unless the frame's
  commands already used the image (then in place, as before), so streaming no longer ends the dynamic rendering for
  every mip.
- Barriers: no `ALL_COMMANDS`/`MEMORY_*` barrier is left. Layout changes take their scopes from the old and new
  layouts; target drawn then sampled, clear then draw, back buffer before the swap's pass, the camera's blit and the
  read-backs each have their own; drawing to a target that was sampled waits for those reads (an execution
  dependency rv1's version lacked); read-backs get the transfer-to-host barrier.

**#4717, caches** (`rq/vulkan/RQVKCache.cpp`, `platform/paths.cpp`'s new `PortCacheDirectory`):
`$XDG_CACHE_HOME/gtasa-pc` (else `~/.cache/gtasa-pc`, macOS `~/Library/Caches/gtasa-pc`; `$GTASA_USER_DIR/cache` when
that's set, so test runs stay apart), `vulkan/spirv/<fnv64>.spv` keyed by the GLSL source, stage and a version string,
and `vulkan/pipelines-<vendor>-<device>-<pipelineCacheUUID>.bin` (header checked against the device before use, saved
at most every 300 frames while pipelines are being made). Files written to a temporary name and renamed.
`$GTASA_PORT_VULKAN_CACHE=0` turns both off.

**#4718, test tools and CI**: `$GTASA_PORT_RENDER_CHECK` with `$GTASA_RENDERER=vulkan` runs
`platform/render_check_vulkan.cpp` (instance on the window's extensions, the device the backend would pick, a FIFO
swapchain, one frame cleared by a dynamic rendering and presented); on SDL's offscreen driver (sdl2-compat on SDL3 in
the nix shell) it gets a headless surface, so no Xvfb is needed. `$GTASA_PORT_SCREENSHOT_WINDOW` copies the presented
swapchain image out before the present. linux-port.yml: the i386 and x86-64 nix jobs configure with
`-DGTASA_PORT_VULKAN=on` (a missing loader/shaderc now fails the configure) and run the render check a second time on
lavapipe. Not a required check; no secrets, public zip only, as before.

**Measured** (lavapipe, LLVM 21, i386, grove-noon with the scene hook, 800x600 on a private Xvfb in the sandbox;
`$GTASA_PORT_VULKAN_STATS`, new: a line a frame with the render thread's frame time and the counters; frame 0 is the
first swap after the hook's "applied", which is `CStreaming::LoadScene`'s 0.2-2.6 s frame):

| run | Mesa cache | ours | frames 0-299: total, median, p95, >100 ms | 300-599: mean, p95 | shaderc compiles (ms) | pipelines (ms) | VkDeviceMemory live / calls |
|---|---|---|---|---|---|---|---|
| rv1, cold (base1) | cold | - | 15.0 s, 39.5, 47.3, 6 | 40.2, 46.6 | 46 (179) | 39 (44) | 2,796 / 2,887 |
| rv1, cold (base4) | cold | - | 15.0 s, 39.3, 47.2, 6 | 40.1, 46.8 | 48 (238) | 39 (44) | 2,735 / 2,827 |
| rv1, Mesa warm (base3) | warm | - | 12.4 s, 39.3, 46.7, 4 | 40.1, 46.8 | 48 (164) | 40 (42) | 2,736 / 2,827 |
| rv1, Mesa warm (base5) | warm | - | 12.3 s, 39.7, 47.1, 2 | 40.1, 47.3 | 48 (169) | 39 (40) | 2,732 / 2,823 |
| allocator only (mem1) | cold | - | 15.7 s, 41.2, 52.1, 6 | 40.2, 46.9 | 48 (172) | 40 (43) | **2 / 2** |
| allocator, staging forced (stage1) | cold | - | 14.9 s, 39.2, 47.1, 5 | 40.1, 46.6 | 48 (169) | 39 (42) | 2 / 2 |
| all, cold (all1) | cold | cold | 14.9 s, 39.6, 47.2, 4 | 40.1, 46.6 | 48 (168) | 39 (40) | 2 / 2 |
| all, warm (all3) | warm | warm | 12.2 s, 40.2, 46.8, 2 | 40.1, 46.4 | **0** (48 loaded) | 41 (46) | 2 / 2 |
| all, warm (all4) | warm | warm | 12.2 s, 39.6, 46.8, 2 | 40.0, 47.3 | **0** (48 loaded) | 40 (44) | 2 / 2 |

The compiles and pipelines columns are for the whole run (start, menus, intro and the scene). The cold runs' 15 s
against the warm runs' 12.2 s for the scene's first 300 frames is LoadScene's frame (2.5 s cold, 0.2 s warm: the
streaming reads, in the page cache the second time) more than anything of ours. A fourth "all, warm" run (all2) had
62 frames over 100 ms in frames 42-117 from load elsewhere on the machine; it was run again (all3, all4).

What this shows: on lavapipe the frame time is the CPU rasteriser's, so the allocator and staging change nothing
measurable (steady state 40.1 ms in every run); the gain is the allocation count, which is what real GPUs cap. The
first-use stalls on lavapipe are not in `vkCreateGraphicsPipelines` (33 pipelines in 36-40 ms in all) but in
llvmpipe's JIT at the first draw of each state (frames of 80-130 ms around frames 18-30 of a cold run), which Mesa's
own disk cache (`$XDG_CACHE_HOME/mesa_shader_cache`) already removes on a second run; ours removes shaderc's compiles
(48 modules, about 170 ms per start) and `VkPipelineCache` holds nothing on lavapipe (its data is a bare header). On a
desktop GPU, where pipeline creation is the cost, the pipeline cache is what matters: not measured here (#4719).

Correctness: the grove frame against rv1's build is |A-B| 0.3-0.8 (peds walk elsewhere each run, as rv1 found), with
staging forced 0.3; the window screenshot against rv1's back buffer through PC's ramp 0.6. On main with rv3's start-up
choice, `side-by-side.py renderers` (new: the port once per backend, `GTASA_RENDERER` and `GTASA_PORT_SELECT=skip`,
then compare) gives GL against Vulkan for grove-noon |A-B| 1.1, >24 levels 1%, PSNR 31.3 (rv1's table: 0.9, 1%, 33.0).
`side-by-side.py`'s Linux runs now skip the selection window, which #4686 opens on every start.

**Left**: real-GPU runs (#4719: allocation count, staging and the pipeline cache's effect); a pipeline warm list (the
pipelines seen, made at start through the cache) once a real GPU shows creation stalls; `VK_EXT_vertex_input_dynamic_state`
to cut vertex-layout variants.
