# 2026-12-03: #4839 (ide7) VS2005's Normal on VC8, VS2010's on VC10 SP1, Matching from devenv

**Asked:** finish #4839: vs2005's Normal with VC8 (never built), vs2010's Normal with VC10 linked and run (it missed
`EncodePointer`/`DecodePointer`), Matching from Visual Studio 2026's own build path after #4888, x64 for vs2010 if
cheap, and ide/README.md's "What builds where" and "Tried" brought to today.

**vs2005 Normal Win32, VC8:** builds and plays. VC++ 2005 Express's admin-extracted files (lk13's) with
`vcbuild /useenv`: `VCInstallDir`/`VSInstallDir` from the environment stand for setup's registry entries, `LIB` adds
`deps\vc7\PLATFORMSDK\Lib` (the Express has only the SDK's `kernel32.lib`). What VC8 needed, all in vs2005's Normal
(`gen-ide.py`'s `vcproj`), no source touched:
- `<stdint.h>` (VC10 added it): `port/windows/vc8/stdint.h`, after VC8's include folders.
- `static_assert`, used by port/fix code in 9 files (save structure sizes, pool slots): `port/windows/vc8/vc8.h`,
  forced in ahead of `precompiled.h`, a typedef of a char array of -1 elements when false, for `_MSC_VER < 1600`.
- VCBuild 8 doesn't link a solution dependency's static library (devenv does): 331 unresolved RenderWare and
  `ov_*` names. gtasa's Normal link now names the solution's libraries from `$(OutDir)`.
- The extracted `mt.exe` crashed (0xC0000005); the exe has a static C runtime, so `GenerateManifest="false"`.
- VC8 RTM reads `_CRT_SECURE_NO_DEPRECATE`/`_CRT_NONSTDC_NO_DEPRECATE`, not the `_NO_WARNINGS` spellings: 1,667 C4996
  warnings went with them. Left: 26 warnings, the code's own (C4805 x16, C4291 x6, C4355, C4005).
From nothing 2 min 30 s with `/M4`; with the scene hook the exe reached Grove Street (97 fps, GTX 1050).

**vs2010 Normal Win32, VC10:** builds and plays. The Windows SDK 7.1 ISO (Microsoft's `GRMSDK_EN_DVD.iso`, sha256
27cb38f7...) has VS2010's compilers and the v100 MSBuild toolset (`vc_stdx86`, `vc_stdamd64`) besides the SDK
(`WinSDKBuild`, `WinSDKWin32Tools`, `WinSDKTools` for RC and MT); msiextract'ed on Linux, copied to the laptop's test
folder, nothing installed. .NET Framework 4's MSBuild ran the vs2010 solution with `VCTargetsPath`, `VCInstallDir`,
`VSInstallDir`, `WindowsSdkDir` and `FrameworkSdkDir` as global properties (setup's registry entries), the targets'
`UsingTask`s pointed at the CPPTasks dlls (setup puts them in the GAC), and `TrackFileAccess=false` (the tracker isn't
found without the SDK's registry entries). SDK 7.1's `kernel32.lib` has `EncodePointer`/`DecodePointer`: 0 errors,
26 warnings, 56 s from nothing.
- **VC10 RTM miscompiles RenderWare.** The SDK's own compiler (16.00.30319) hung the game on the first frame after the
  scene was applied, the main thread spinning in `_rwResHeapAlloc` (cdb, from the same ISO's Debugging Tools, attached
  non-invasively): its `do { firstFreeBlock = firstFreeBlock->next; } while (firstFreeBlock && used)` loop loads
  `firstFreeBlock` into ecx once and reads `[ecx+4]` forever. VC10 SP1 (`deps/vc10`'s 16.00.40219 under wine) reloads it
  each time, so the source is fine. With SP1 (Microsoft's `VC-Compiler-KB2519277.exe`, the SP1 compiler update for SDK
  7.1, sha256 46497a24..., overlaid; its `intrin.h` includes an `ammintrin.h` it leaves out, taken from `deps/vc10`)
  the exe reached Grove Street (100 fps, GTX 1050). README says VS2010 wants SP1.

**vs2010 Normal x64:** VC10 SP1's x64 compiler compiles all of it with 0 errors; the link stops at `ddraw.lib` (and
would at `dxguid.lib`): SDK 7.0A/7.1 have no x64 DirectDraw or DirectX GUID libraries. With those two from the laptop's
Windows 10 SDK (a diagnostic, given through `LibraryPath`) it links and plays (Grove Street, 110 fps, GTX 1050,
`D3DX9_43.dll` beside the exe). Listed in #4900 with vs2005's x64 (Express has no x64 compiler) and the old IDEs'
windows, never opened.

**Matching from Visual Studio 2026:** on main after #4888 and #4898, `devenv ide\vs2025\gtasa.sln /build
"Matching|Win32"` from an empty `build\` took 43 s, `GTASA_PYTHON` naming the laptop's venv with capstone:
`build\gta_sa.exe` is `23343eaa...`, "build\link7\gta_sa_compact.exe matches link\gta_sa.sha256".

Both Normal builds were redone on the tree rebased on that main (vs2005 0 errors 26 warnings, vs2010 0 errors). The
scene hook (`port/linux/tools/scene-hook.patch`) was applied to the laptop's copy only.

**Gates** (Linux, the final tree): build.py `matches`; both exes 23343eaae1b8ec10; try-func `--all` 0 failed;
`--nonmatching --link-only` built; check-relocation 0 bytes differ with no pointer to explain them;
`link7.py --check-response` exit 0; count-windows at least the csv's; `gen-ide.py --check` 0; check-build-tools 0
problems.

**Downloads** (Microsoft's, under the user's Visual Studio toolchains approval): the SDK 7.1 ISO and KB2519277, kept
in the scratchpad and on the laptop's `C:\gtasa-test\tools\vc10sdk71`; nothing added to the deps zip.
