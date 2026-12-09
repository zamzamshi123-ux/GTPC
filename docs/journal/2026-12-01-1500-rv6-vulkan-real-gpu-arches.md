# 2026-12-01: the Vulkan backend on a real GPU, x86-64 and aarch64 (rv6, #4719)

Part of the renderer options (#4682), after rv1's backend (#4687) and rv4's memory, caches and CI (#4716-#4718). Port
code, the nix shell and linux-port.yml only: nothing in `src/`, the matching builds unchanged.

**Set-up.** AMD RX 5700 XT on Mesa's RADV (`AMD Radeon RX 5700 XT (RADV NAVI10)`, Vulkan 1.4.354), the nix shell's
Mesa: `VK_DRIVER_FILES` pointed at its `radeon_icd.<arch>.json` instead of lavapipe's. Every run in bwrap with
`--unshare-net`, its own `/dev` with only `/dev/dri` bound, a tmpfs `/run/udev` and `/tmp`, SDL's offscreen driver (no
window), `ALSOFT_DRIVERS=null`, a user folder and `MESA_SHADER_CACHE_DIR` of its own. Screens from the test pad's
`screenshot` (the back buffer); the scenes from `tools/scene-hook.patch` in a build folder of their own (the patch
applied for that build only).

**Found and fixed**

- **Mode changes in play drew a ghost on Vulkan and a band on both backends.** Changing to 640x480 from 800x600 showed
  the frame with a second copy blended over it, 1.25 times as large (Vulkan only); changing to 1024x768 left the
  columns right of 800 darker (GL and Vulkan). Both come from the camera's GPU copy into the post effects' front
  buffer (`basprigl.cpp`'s `OpenGLCopyCameraToTexture`, #4645): it took the columns from the camera raster's stride,
  which the game's `CameraSize` doesn't change (it writes the width and height alone; the CPU lock path sets the
  stride, #4637), so the copy stayed 800 wide. Growing, the band past 800 kept an old frame. Shrinking, the rectangles
  were 800 wide over a 640-wide back buffer: GL's `glBlitFramebuffer` clips both rectangles together, but
  `rqTextureFromBackBuffer` on Vulkan clamped each alone, a 640-wide source into an 800-wide destination, so the
  copy was stretched. Now the columns come from the camera's width, and the Vulkan blit clips the two rectangles as
  GL does (`ClipBlit`: a cut from one takes the matching length from the other). Checked after the fix: 640x480,
  1024x768 and back to 800x600 in play are clean on both.
- **The aarch64 cross build no longer linked** since #4685: `tools/prefix-backend.py`'s relocatable link of each
  render queue backend ran the compiler without `--target` (so the build machine's `ld.bfd`), and `nm`/`objcopy` were
  the build machine's x86-only binutils. CMake now passes the compiler's target and the toolchain's `-fuse-ld` to that
  link, `cmake/aarch64-linux-gnu.cmake` takes `llvm-nm`/`llvm-objcopy` (else a distribution's
  `aarch64-linux-gnu-*`), and the arm64 shell has LLVM's tools. linux-port.yml gets a `build (aarch64)` job (built,
  its machine checked, not started), so this shows in CI from now on.

**Added**

- The arm64 shell has the Vulkan loader, headers and shaderc in their aarch64 builds, so the backend is linked there.
- A test pad line `mode <n>`: the menu's resolution change (`CSettings__SetCurrentVideoMode`, then
  `DoScreenModeDependentInitializations`) in play, for tests of mode changes without the menu.
- With `GTASA_PORT_TRACE`, the backend says which static buffer path it took (device-local through the upload
  commands, or in place).

**Measured on RADV** (i386 unless said; frame rate with `GTASA_PORT_FRAMELIMITER=0`, 60 s of the scene after the
hook's "ready", the means of `GTASA_PORT_RATE`'s seconds):

| | grove-noon | skyline |
|---|---|---|
| Vulkan | 112.2 fps (104.5-120.6) | 119.6 fps (111.0-128.2) |
| Vulkan, static buffers in place (`GTASA_PORT_VULKAN_STAGING=0`) | 111.3 fps | |
| GL ES 2 (radeonsi) | 113.8 fps (106.9-118.7) | 120.5 fps (114.4-129.0) |

- Both renderers are held by PC's `Idle` timing, not the GPU: about 50 frames a second of 14 ms or longer in each
  (the wait in `Idle` docs/linux-port.md describes), the rest 2-14 ms. Not the 130-150 of the empty-world
  measurement: the scene's own work is longer. The render queue's thread draws 2.1 ms a frame on Vulkan against 1.2 on
  GL, and the main thread waits about 0.75 ms a frame for it at the swap (0.08 on GL), with no effect on the rate.
- Staging: RADV is discrete, so the device-local path is taken; in place is no faster or slower (111.3 against 112.2).
- Allocations: 2 `VkDeviceMemory` blocks through the menus, 3 in the world, 5 after three mode changes.
- Caches (grove-noon from a cold start, ended 15 s after ready; each with its own user folder and Mesa cache folder):

| run | ours | Mesa's | shaderc compiles | pipelines made | the world's first frame |
|---|---|---|---|---|---|
| cold | cold | cold | 50 (161 ms) | 41 (143 ms) | 153 ms (33 compiles 36 ms, 27 pipelines 101 ms) |
| warm | warm | warm | 0 (48 loaded) | 37 (1.1 ms) | 15.6 ms |
| ours only | warm | off | 0 (50 loaded) | 40 (1.1 ms) | no frame of 50 ms or more |
| Mesa's only | off | warm | 50 (164 ms) | 42 (2.6 ms) | no frame of 50 ms or more |
| neither | off | off | 50 (160 ms) | 40 (148 ms) | 151 ms |

  On RADV making a pipeline costs about 3.5 ms cold, and nearly all of a start's are made in the world's first
  frame; the `VkPipelineCache` takes them to 0.03 ms each. A warm list of pipelines made at start isn't needed here.
- Correctness, GL against Vulkan on the same GPU: grove-noon |A-B| 4.2, 4% over 24 levels, PSNR 27.4, 8x8 means 1.3
  (the peds walk differently, and the alpha-tested fences' dots fall elsewhere: a sampling difference between the two
  drivers; the textures, fog and colours match); skyline |A-B| 1.2, 1%, PSNR 34.5.
- The front end (the menus, the Load Game list), the movies, the selection window's auto-pick
  (`GTASA_PORT_SELECT=ok`, `GTASA_RENDERER=vulkan`: the window drawn with Vulkan chosen, settings.ini saved with
  `Renderer=vulkan`, the game started on RADV), play from a new game and mode changes all draw.
- Long play: a new game from the menu with the test pad walking CJ (W, then a turn, every 10 s), a change to 640x480
  and back half-way, screenshots every two minutes: i386 Vulkan 638 s in play (the intro's cutscenes, then the
  game to 13:16 on its clock), 103.7 fps mean, no error, 5 frames of 100 ms or more (streaming reads, and one on the render queue: new pipelines or the mode change); the same on GL gives
  the same pictures at the same game times (CJ in the same corner) and 104.7 fps (run beside the x86-64 one).
- x86-64 (`--arg x64 true`, `-DGTASA_PORT_VULKAN=on`): builds; on RADV (`radeon_icd.x86_64.json`) the same long
  play: 604 s in play, 101.8 fps mean (beside the GL run), the device-local path, 5 allocations, no error; CJ walks
  out into Grove Street there (the x86-64 game takes another path than i386's from the same keys), the mode change
  draws clean.
- aarch64 (the arm64 shell, cross): builds with the Vulkan backend. Under qemu-aarch64 on aarch64 Mesa's lavapipe
  (in the sandbox, no GPU): the render check passes, and a new game plays both movies, loads and draws the intro's
  cutscene at 1.8 fps for 15 minutes, no crash.

**Left**: NVIDIA and Intel GPUs (none here); MoltenVK (on hold): the portability subset has no triangle fans, and
`RQVKBuffer.cpp` draws `RDM_TriFan` and `RDM_Quads` as fans, so they must be turned into lists there; the queue
thread's longer frame on Vulkan (2.1 against 1.2 ms), not yet a cost at PC's rate.
