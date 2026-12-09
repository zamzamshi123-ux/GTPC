# 2026-12-01: Vulkan in the clang-built Windows exe, with SPIR-V compiled on the host (rv7, #4724)

Part of #4682 (renderer options, non-matching builds only), on rv5's OpenGL in the Windows exe (#4726, #4688) and
rv1's/rv4's Vulkan backend (#4687, #4716-#4718). The user's choice (2026-12-01, #4724): **the SPIR-V is compiled on the
build's host**, nothing of shaderc or glslang is built for Windows.

**Done:**

- **`rq/vulkan/RQVKGLSL.cpp`** (moved out of `RQVKShader.cpp`, no Vulkan in it): the builder's GLSL ES turned into
  Vulkan GLSL (unchanged), the swap's pass's two sources and `SPIRVKey` (the disk cache's hash of a source, its stage
  and the cache version). The Linux build is the same code in two files; its SPIR-V cache's file names are the same.
- **`tools/vkspirv.py`** (in "The build": modernrender.py imports it): builds `port/windows/tools/spirv-sources.cpp`
  with the host's C++ compiler together with `RQES2ShaderBuilder.cpp` and `RQVKGLSL.cpp`, so the sources are the ones
  the renderer makes; it writes each shader's two stages for every flag set of
  `port/windows/renderer/vulkan-shaders.txt` (widened, below), the post effects' four custom shaders and the swap's
  pass; the host's glslc compiles each source once (a cache by key and glslc's version in `build/vkspirv/spv/`), and
  the table, a C++ file of the SPIR-V sorted by key, goes into the Vulkan set. Any source that doesn't compile fails
  the build, naming its flags. In the devenv the host link needs lld (its unprefixed `ld`/`as` are mingw's binutils
  for the matching link): `host_compilers()` tries clang++ with `--ld-path` to lld's `ld.lld` and a static C++ runtime
  first.
- **Which flag sets.** About 26 of the 32 flag bits change the source, so every combination is out of the question,
  and the combinations EmuShader's state logic can reach aren't small either. The list is what the game asked for in
  recorded runs, `$GTASA_PORT_VULKAN_SHADER_LOG` (new: every Vulkan build appends each flag set it builds): the Linux
  port on lavapipe over side-by-side.py's six scenes (25 sets in the grove scenes, 38 with fog and the skyline), a
  seven-minute free run (the intro cutscene, then the world with the HUD, peds and traffic: 70) and the Windows exe's
  own misses under wine (36). 80 sets in all. `expand()` widens each along what changes with the scene rather than
  the mesh: with and without fog, with and without the alpha test, and a lit set under 0 to 7 directional lights
  (ReevaluateLightingFlags' count): **464 sets, 713 SPIR-V modules (the vertex and pixel stage of each, many shared),
  3,712 KiB** of SPIR-V, and the exe grows from 8.3 MB to 12.1 MB. glslc's `-O` would cut that by about a third; it's
  left unoptimized, as the Linux runtime's shaderc compiles it.
- **Completeness:** the build fails unless every listed set compiles; `vkspirv.py --check LOG` says whether a log's
  sets are all in the table; a set the exe meets that isn't gets no module (`CompileGLSL` returns none, the shader's
  draws are skipped, as a shaderc failure already was), said once per flag set in the renderer's log
  (`GTASA_PORT_LOG`) and kept in the cache folder's `vulkan\missing-shaders.txt`, which `vkspirv.py --merge` adds to
  the list.
- **The Vulkan set** (`tools/modernrender.py`): `rq/vulkan` and `RQBackendTable.cpp` compiled as a third set with the
  prefix `vk_`, a render queue backend inside RWMBR's set beside `gles2_` (`GTASA_RQ_BACKENDS` has both), with
  `GTASA_VULKAN_SPIRV_TABLE` (the table, no shaderc). `vk_win32.cpp` is written at each build from `vulkan_core.h`'s
  and `vulkan_win32.h`'s prototypes for exactly the Vulkan functions the objects call (stdcall: `_vkName@n`): each
  looks itself up in `vulkan-1.dll` on its first call (`PortVulkanProcAddress`), so nothing is imported and no import
  library is needed. `window_win32.cpp`: `VK_KHR_surface` + `VK_KHR_win32_surface` on PC's window, and
  `PortCacheDirectory` (`%LOCALAPPDATA%\gtasa-pc`, `$GTASA_USER_DIR\cache` when set) for the pipeline cache. osw.cpp's
  dialog needed nothing: rv5's list asks the dispatcher (`PortRenderSetLinked`), which now has `vulkan`.
- **VC7's C++ library** (the exe's): `rq/vulkan` used `std::function`, `std::unordered_map`, `vector::data()` and
  `std::to_string`, which it hasn't. Now a small `Deferred` holder for `Defer`'s lambdas, `std::map`, a `Data()` helper
  and `snprintf`; and VC7's printf has no `%zu` or `%llx` (the traces printed "zu"), so those are `%lu` and two
  `%08x`. The same code on Linux.

**Verified** (the clang exe under wine 11 wow64, a fresh prefix in the scratchpad, its own Xvfb from :200, ALSA null,
wine's Vulkan on the host's lavapipe through `VK_DRIVER_FILES`):

- D3D9 at the first start; in the dialog Tab Tab Down Down chose Vulkan, the game restarted on it (`Vulkan 1.4.354,
  llvmpipe`) into the menus, the intro cutscene and the world, CJ getting on the bike and riding into the street with
  traffic, with **no shader missing** (`no precompiled SPIR-V` never logged, `missing-shaders.txt` empty).
- The next start's dialog offered Vulkan again and ran it without a restart (the menus, the whole intro cutscene).
- From there Tab Tab Up chose OpenGL: the restart ran OpenGL into the menus, the cutscene and the world; Tab Tab Up
  again chose Direct3D 9: the menus and the cutscene's streets on D3D9.
- With no Vulkan driver (`VK_DRIVER_FILES` at nothing: "no Vulkan 1.3 instance") the saved Vulkan choice fell back:
  rv5's message ("The renderer chosen could not start. Direct3D 9 is chosen for the next start.").
- Without glslc the link says so and the exe has D3D9 and OpenGL, as before (683 objects; 694 with Vulkan).
- Before the table had the world's sets (a placeholder list), the same exe drew the menus on Vulkan and logged every
  missing set with its flags, skipping their draws: the failure path, and the log that went into the list.
- The Linux port still builds (nix-shell --pure, GL ES 2 + Vulkan); a free run on Vulkan with its runtime shaderc and
  the side-by-side scenes draw as before (the scenes' frames were taken with this backend), and 25 sets logged there
  are all in the table (`vkspirv.py --check`).
- The matching builds and cl 13's non-matching link are unchanged (gates in the PR).

**Not done / left:**

- Flag sets no recorded run reached (other weathers' and interiors' states, other vehicles' and effects' pipelines,
  the 3D markers...) get no shader until a log adds them: running more of the game with the shader log and merging is
  the way to grow the list.
- Real GPUs and the Windows-native build (only wine's Vulkan on lavapipe was run); `-O` SPIR-V to make the table
  smaller.
