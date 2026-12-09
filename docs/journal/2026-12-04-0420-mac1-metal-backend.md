# 2026-12-04: the macOS port's Metal renderer (#4680)

**Done.** `rq/metal`, a Metal backend for RWMBR's render queue beside `rq/es2` and `rq/vulkan`, written after the
Vulkan one (Objective-C++, ARC): device and frames, shaders, state, buffers, textures and targets. Shaders go the
Vulkan backend's way to SPIR-V (its GLSL translator, shaderc) and on to MSL with SPIRV-Cross, which Metal compiles at
run time. macOS links Metal's set alone (`RQ_SINGLE_BACKEND`: no dispatchers, no symbol renaming, so no objcopy for
Mach-O); the selection window lists Metal only; SDL2's window gets a Metal view (`PortWindowUseMetal`,
`PortWindowMetalLayer`). The driver's other units compile against `thirdparty/khronos` with no GL library
(`DXTTextureSwizzler.cpp`'s GL upload left out under `GTASA_PORT_NO_GL`). The CI workflow installs shaderc and
spirv-cross. docs/macos-port.md#metal has the design and what Metal lacks (fans, clears in a pass, scaling blits,
24-bit depth, GL's packed formats, swizzled render targets).

On the user's Mac (M4 Pro): the legal screen, the movies (scaled, upright), the main menu, a new game's intro
cutscene, and 12 scene-hook scenes, compared with the Linux port's Vulkan frames on lavapipe: 8x8-mean differences
0.2-1.5 except copcar-envmap (5.4: the car settled further at 120 fps than at lavapipe's 40) and fx-night (2.5, the
night vision's noise). 120 fps in every scene (the display's refresh).

**Learned.** Metal refuses a swizzled texture with render-target usage (a validation abort on the 565 target): the
target is sampled through a swizzled view. ARC needs `__strong` on references to map entries. Homebrew's SPIRV-Cross
is static and its C library needs every backend's library (MSL, HLSL, C++, reflect, GLSL, core). A new shader costs
50-60 ms the first time; Metal's system cache makes them nearly free on the next start.

**Next.** #4663 (sound, movies, input on the Mac), then #4673 and #4664.
