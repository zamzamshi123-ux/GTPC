# 2026-12-02: the clang exe built and played on real Windows with LLVM's installer (win2, #4713)

Follows #4796 (rv17) and #4815 (rv18), which wrote and checked on Linux what `ide/README.md`'s "On Windows, with
LLVM's installer" says. This tried it on the user's Windows 11 laptop (Spanish locale, GTX 1050 + HD 630, no Visual
Studio, no Windows SDK, no MSYS2), over ssh, with the downloads the user approved. Only build tools and documentation
change: nothing the matching builds or the Linux port compile (the gates are unchanged, the Linux `modern.py --link`
still links with clang 21).

**Installed** (each download checked: LLVM's against GitHub's sha256 and its GPG signature by the release key in
llvm.org's `release-keys.asc`; the Vulkan SDK against LunarG's published sha256 and its Authenticode signature):
- LLVM 23.1.7, `LLVM-23.1.7-win64.msi` (LLVM's installer is an `.msi` from 23; `.exe` up to 22), `msiexec /i ... /qn
  INSTALL_ROOT=C:\gtasa-test\tools\llvm\`: no `PATH` change, no `HKLM\SOFTWARE\LLVM\LLVM` key, only its entry in the
  installed programs (`InstallLocation`).
- Vulkan SDK 1.4.363.1, `--root C:\gtasa-test\tools\vulkan --accept-licenses --default-answer --confirm-command
  install`. It insists on: its `Bin` first on the system `PATH` (taken off again here), `VULKAN_SDK` and `VK_SDK_PATH`
  (system), its layers under `HKLM\SOFTWARE\Khronos\Vulkan\ExplicitLayers`, `HKLM\SOFTWARE\LunarG\VulkanSDK`, and
  `VulkanRT` (the loader in `System32`).
- Python: the laptop's own 3.10, so none was installed. `capstone` isn't installed in it, and `build.py` checks for it
  before anything else: the matching build (the map and resources `modern.py --link` needs) was made on Linux from the
  same commit and copied, with `deps\` (as the prepared zip has it, without VC10).

**Found and fixed** (none of them reached on Linux):
- `vc7.llvm_folders` looked for the `.exe` installer's registry key and `%ProgramFiles%\LLVM\bin` only, so the `.msi`
  in a folder of its own wasn't found ("clang isn't there"). It now also takes the `InstallLocation` of an installed
  program named "LLVM" (`HKLM`'s 64- and 32-bit views, and `HKCU`).
- clang 23 makes C's incompatible pointer types an error: `d3d9device.c` (a `RwUInt32 *` given as a `DWORD *`) and
  `effectPipesD3D9.c` (`DWORD` tables as `RwUInt32 *`) didn't compile. `modern.py`'s `C_FLAGS` has
  `-Wno-error=incompatible-pointer-types`, as `-Wno-error=c++11-narrowing` for C++.
- lld-link stopped at "Type server does not have TPI stream": VC7's `LIBCMT.LIB` and `LIBCPMT.LIB` refer to their
  `/Zi` PDB (`f:\vs70builds\...\libcmt.pdb`), and lld-link also looks beside the library, where Windows, matching
  names without case, finds `deps\vc7\LIB\LIBCMT.PDB`, a VS.NET 2002 PDB it can't read. On Linux the case keeps it
  from being found. `modernlink.py` links such a library from a copy in the output's `lib\`, with no PDB beside it.
  (The prepared zip leaves `.pdb` files out; `deps\` from the original downloads or an install has them.)
- clang 23 makes a class's vector deleting destructor (`??_E`) a weak external whose default is the scalar one
  (`??_G`); `modernrender.py` renamed each backend set's (`vk_`, `gles2_`) definitions but read no weak externals, so
  the two sets' `??_E`, each defaulting to its own set's `??_G`, were duplicate symbols (`RQShader`, `RQTexture`,
  `std::logic_error`...). Weak externals now count as a set's own, as COMDAT copies do.

**Built** on the laptop with no `GTASA_*` variable and nothing of LLVM or the SDK on the `PATH`: `modern.py --link` and
`--link --opt` from `C:\gtasa-test\repo` and from `C:\gtasa-test\with space (win2)\repo`, and `ide\ide.cmd build
ModernOpt` from the latter: D3D9, OpenGL (`thirdparty\khronos`) and Vulkan (`thirdparty\vulkan-headers-1.4.357`, the
SDK's glslc found in `%VULKAN_SDK%\Bin`), 2857 SPIR-V modules; `build\vkspirv\spirv-sources.exe` ran natively.
`gta_sa.symbols.txt` has no third column: neither installer has `llvm-undname`, and `llvm-cxxfilt` reads no MSVC
names.

**Played:** the `-O2` exe built in the path with spaces, with `port/linux/tools/scene-hook.patch` applied there (its
own user folder, no intro, the dialog's OK, `GTASA_SCENE_MENU` or the grove-noon scene), as `game-clang\gta_sa.exe`
(NVIDIA's profile: the GTX 1050) and `game\gta_sa_win2.exe` (the HD 630), started in the user's session by a one-off
`/it` scheduled task, each renderer chosen by the registry's `Renderer` value (the key was absent before each run and
removed after). All 12 runs reached their marker on the first try, under 90 s each, with `RendererNote` empty:

| | GTX 1050 | HD 630 |
|---|---|---|
| D3D9 | menu; world, 106.7 fps | menu; world, 98.4 fps |
| OpenGL | menu; world, 83.1 fps | menu; world, 92.8 fps |
| Vulkan | menu; world, 94.2 fps (Vulkan 1.4.312) | menu; world, 92.8 fps (Vulkan 1.3.215) |

The GPU engine counters put the HD 630 runs on the Intel adapter only and the GTX 1050 runs on NVIDIA's (with
`nvidia-smi` listing the process). Vulkan keeps its pipeline cache in `%LOCALAPPDATA%\gtasa-pc\vulkan`, outside the
user folder the hook redirects.

**Not tried:** `build.py` on Windows (capstone, and GNU ld or `--link7`); Visual Studio (not installed: the IDE's
Modern configurations, the error list, the debugger with lld-link's PDB); LLVM 22's or older `.exe` installer.
