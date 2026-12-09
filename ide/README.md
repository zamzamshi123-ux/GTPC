# IDE projects

Visual Studio solutions for building the game from the IDE (ROADMAP.md, Phase 3; #3740, #3739, #4839). Each has two
configurations (the user's, 2026-12-02):

- **Matching** (Win32 only: there's no 64-bit original): the original's tools from `deps\` (cl 13 for the game, VC6
  SP5 for RenderWare, ML 7 and VS.NET 2002's LINK 7.0) make the compact and normal exes the repository is held to.
  In vs2025 and vs2010 MSBuild runs those tools itself, in parallel
  ([below](#vs2025-and-vs2010-msbuild-runs-the-original-tools-4821)), with no Python: the post-link patcher and
  the SecuROM pass are C programs it builds with the same tools; in vs2005
  VCBuild runs the same steps as custom build steps ([below](#vs2005-vcbuild-runs-the-same-steps-as-custom-build-steps-4821)),
  and VS.NET 2002 runs the same commands as custom build steps too, deps' cl 13 for the game and libjpeg
  ([below](#vsnet-2002-vs2002-3739)).
- **Normal** (**Win32** and **x64**; vs2005 **Win32 only**): the game built by the IDE's own compiler, as any Visual
  Studio project is: the source files, include folders, defines and libraries are in the project files, and Visual
  Studio compiles and links them itself. No Python, no build events, no custom build steps, nothing generated at build
  time. Build, get `gta_sa.exe`, debug it with its PDB.

**vs2005 has no x64** (the user's decision, 2026-12-03, #4900): Visual C++ 2005 Express, the edition that can still be
had, has no x64 compiler, and the editions that have one (Standard and up) aren't available, so an x64 configuration
there could never be built or tested. vs2005's solution and projects have Win32's two configurations alone.

| Folder | Open | For | Matching | Normal |
|---|---|---|---|---|
| `vs2025/` | `gtasa.sln` (`.vcxproj` projects) | Visual Studio 2012 and later: 2017, 2019, 2022, 2026 | MSBuild targets running deps\'s tools (`ide\matching.targets`) | the installed Visual Studio's own toolset and newest Windows 10/11 SDK |
| `vs2010/` | `gtasa.sln` (`.vcxproj`, ToolsVersion 4.0) | Visual Studio 2010 | the same `ide\matching.targets` | VC10 (`v100`) |
| `vs2005/` | `gtasa.sln` (`.vcproj` 8.00) | Visual Studio 2005 (and 2008, which converts it) | custom build steps running deps\'s tools, the same commands as `ide\matching.targets` | VC8, Win32 only ([no x64](#ide-projects)) |
| `vs2002/` | `gtasa.sln` (`.vcproj` 7.00) | VS.NET 2002 | native: custom build steps running deps\'s tools (cl 13, VC6, ML, RC, LIB, LINK 7.0), the same commands as `ide\matching.targets` ([below](#vsnet-2002-vs2002-3739)) | none ([why](#vsnet-2002-vs2002-3739)) |

**`vs2025/`'s projects are the source** (#4817, the user's decision of 2026-12-03): they're kept by hand, in Visual
Studio or a text editor, and say what's compiled and how, for every build: tools/build.py and every IDE's Matching read
the units, compilers, flags and precompiled headers from them, and `tools/gen-ide.py` writes the other folders'
projects and `matching.targets` from them ([keeping them current](#keeping-them-current)).

The clang build of `tools/modern.py` (with its OpenGL and Vulkan renderers) is a command-line tool, not an IDE
configuration: [A modern compiler](#a-modern-compiler-3741).

## Matching

### vs2025 and vs2010: MSBuild runs the original tools (#4821)

vs2025's and vs2010's Matching (Win32) is MSBuild's own build of the original tools, no NMake and no build.py: both
`gtasa.vcxproj` import `ide\matching.targets` in Matching only, after the C++ targets, so its `Build`, `Rebuild` and
`Clean` take the place of the Makefile project's. It's one file for both, as it uses nothing MSBuild 4.0 (VS2010's)
doesn't have (property functions, `[MSBuild]::Modulo`, `$(MSBuildNodeCount)`, Exec's `EnvironmentVariables`, item
groups in targets), and it builds on its own too: `msbuild -m ide\matching.targets`. `tools/gen-ide.py` writes it, from the checked-in response files
(`link\gta_sa.rsp`, #4816, and `link\lib\*.rsp`, #4817) and the canonical projects' Matching settings (`vs2025\`'s
units, compilers, flags and precompiled headers, #4817), so they can't disagree (`gen-ide.py --check` fails when it's
stale, as when a response file or a unit's precompiled header changes). Each step is a target with inputs and outputs, so a build redoes only what's out of date:

| Target | Runs | Into |
|---|---|---|
| `GtasaPchJob` (`GtasaPch` items) | cl 13 `/Yc` of each precompiled header's unit: `src\Game\win\event.cpp` for `precompiled.h` (its object too), `ide\pch\precompiled_*.cpp` for C's and for the other headers | `build\pch\gtasa*.pch` |
| `GtasaPlainJob` (`GtasaPlain` items) | ML 7 (`/c /coff /Cp`) of asm\'s two files (HASP4's code and data) and RenderWare's three `.asm`; libjpeg (cl 13, from `thirdparty\prepared\jpeg-6b`), libpng and zlib (VC6, from `thirdparty\prepared\libpng-1.0.12` and `thirdparty\zlib-1.1.3`) a file at a time with their projects' Matching flags, as `tools/libsource.py` compiles them | `build\obj\`, `build\link7\asm\`, `build\link7\libjpeg\` ... |
| `GtasaUnitJob` (`GtasaUnit` items) | every unit of the response files with build.py's command: cl 13 with `/O2 /Gy /GX /MT /J` and its precompiled header (`/FI` and `/Yu` of `precompiled.h` or of the header its `PrecompiledHeaderFile` names, none where it's `NotUsing`), VC6 with `/O2 /Gy /GX /MT /G5 /Ob2` for RenderWare | `build\src\<stem>.obj`, build.py's names |
| `GtasaResources` | RC of `src\Game\win\gta_sa.rc` | `build\rsrc\gta_sa.res` |
| `GtasaArchives` | LIB of each `link\lib\*.rsp`, in `build\link7` | RenderWare's 14 archives |
| `GtasaLink` | LINK 7.0 of `link\gta_sa.rsp`, in `build\link7`; copied as `build\gta_sa_normal.exe`, the normal exe (LINK's own, #4822) | `build\link7\gta_sa.exe` and its map |
| `GtasaPatcher` | cl 13 and LINK 7.0 of `tools\postlink\postlink.c` (#4822) with `tools/postlink.py`'s flags (`PATCHER_CL_FLAGS`, `PATCHER_LINK_FLAGS`) | `build\postlink\postlink.exe` |
| `GtasaSecurom` | the SecuROM pass (the user's option 2 of 2026-12-03): cl 13 of capstone's x86 disassembler from `thirdparty\prepared\capstone-5.0.9` (capstone 5.0.9 with its C89 patches) and LIB of `capstone.lib`, then cl 13 and LINK 7.0 of `tools\securom\securom.c` with it, with `tools/postlink.py`'s flags (`CAPSTONE_CL_FLAGS`, `SECUROM_CL_FLAGS`, `securom_commands`) | `build\securom\securom.exe` |
| `GtasaCompact` | the patcher over LINK's exe (the dump's IAT, the delay-load names' padding, the debug records, the game's headers, the file's end, from `tools\postlink\`'s data files), then the SecuROM pass over its output (`securom.exe <exe> <map> . --objects build\src`: capstone's text of cl's code assembled again by deps' ML, with `tools\securom\securom.csv`'s sequences and `asm\securom\`'s bytes), which sizes cl's code from `build\src`'s objects | `build\gta_sa.exe`, held to `link\gta_sa.sha256` |

**Parallel compiles.** cl 13 has no `/MP`, and one `Exec` waits for its command, so the three compile targets run as
jobs: `GtasaCompiles` builds `ide\matching.targets` again with MSBuild's task, `BuildInParallel`, once per job (a
project instance each, its job number a global property), and each job compiles every `GtasaJobs`-th item by the
item's `Index`, each item with its own inputs and outputs as before. There are two waves, each one MSBuild task: the
precompiled headers, asm/ and the libraries first, then the units, so no unit starts before the header it uses
(`/Yu` of a `.pch` that's being written fails). `GtasaJobs` is MSBuild's node count, `$(MSBuildNodeCount)`, at most
64: `msbuild -m` (or `-m:N`) on the command line, and in Visual Studio its "maximum number of parallel project
builds" (Tools > Options > Projects and Solutions > Build And Run), the processor count by default; without `-m` it's
1 and the build runs as one job, as before. `/p:GtasaJobs=N` sets it outright (16 on the 8-thread laptop below was no
faster than 8).
The system headers and libraries are `deps\`'s (`INCLUDE` and `LIB` as `tools/vc7.py` sets them), never the installed
Visual Studio's. Every header of `src\` is an input of every compile, as nothing says which unit includes which: a
header change recompiles the game (37 s at 8 jobs on the laptop below), a source change only its unit, the archive
it's in, the link and the passes (6 s), and a build with nothing changed takes 2 to 4 s. MSBuild's own CL task isn't used:
it gives cl options cl 13 doesn't have (`/FS`, `/Zc:inline`, `/diagnostics`, `/errorReport`) in a UTF-16 response
file. Clean removes `build\src`, `build\pch`, `build\rsrc`, `build\postlink`, `build\securom`, `build\link7`, asm/'s
two objects and the two exes. cl's, ML's, LIB's and LINK's messages reach the error list as MSBuild errors and
warnings; a compact exe that isn't `link\gta_sa.sha256`'s fails the build with the SecuROM pass's message.

`thirdparty\prepared\libpng-1.0.12\` is libpng as RenderWare compiles it (`thirdparty\libpng-1.0.12` with
`thirdparty\patches\libpng-1.0.12` applied, `libsource.prepared`), written by libsource.py (through gen-ide.py) as
`thirdparty\prepared\jpeg-6b\` is, and compiled from there by `tools\build.py` too (#4817): its `.c` files have to be
next to the changed `png.h`, as cl looks in a file's own folder first.

Tried (lk7, 2026-12-03) with Visual Studio 2026's MSBuild (18.12) on the user's Windows 11 laptop:
`MSBuild ide\vs2025\gtasa.vcxproj /p:Configuration=Matching /p:Platform=Win32` from nothing built in 2 min 6 s, 0
errors, and `build\gta_sa.exe` is `23343eaa...`, the compact exe. Every object (470 units, asm\'s 2, RenderWare's 3
`.asm`, libjpeg's 36, libpng's 14, zlib's 11) and RenderWare's 14 archives are the same as `tools\build.py`'s on
the same machine but for what cl writes about the compile (the time stamp, the object's and source's paths in
`.debug$S`, RenderWare's `#pragma comment(user)` dates, the `.file` record); the normal exe differs from build.py's
only in LINK's time stamps and PDB GUID (18 bytes). The same command lines run under wine on Linux by a prototype
NMake makefile gave the same objects and the compact exe too.

Tried in parallel (lk9, 2026-12-03, same laptop, i7 with 8 threads, Visual Studio 2026's MSBuild 18.12), every run
ending in `build\gta_sa.exe` `23343eaa...`:

| Run | Time |
|---|---|
| from nothing, one job (`msbuild ide\matching.targets -m:1`) | 122.5 s |
| from nothing, 8 jobs (`-m`): `ide\matching.targets`, `vs2025\gtasa.vcxproj`, `/p:GtasaJobs=16` | 45.8 s, 39.2 s, 40.8 s |
| from nothing, `devenv ide\vs2010\gtasa.sln /build "Matching\|Win32"` (the IDE's own parallel builds) | 45.6 s |
| from nothing, .NET Framework 4's MSBuild (`C:\Windows\Microsoft.NET\Framework\v4.0.30319`, VS2010's engine) `/m` | 42.5 s |
| nothing changed (`-m`; vs2025, vs2010 projects; Framework MSBuild) | 2.3 s; 4.2 s, 4.2 s; 4.7 s |
| one `.cpp` touched (`Timer.cpp`): its unit, `GtasaArchives`' check, the link, the patcher, the SecuROM pass | 6.0 s |
| one header touched (`Timer.h`): every unit again | 37.2 s |

About 2.7 times faster from nothing; the objects of the parallel build (470 units, asm\'s 2, RenderWare's 3 `.asm`,
libjpeg's 36, libpng's 14, zlib's 11) are `tools\build.py`'s on the same machine but for the time stamp, `.debug$S`
and the `.file` record (and so the symbol indexes in relocations and weak externals), and a compile error stops the
build with cl's message, as one job did. `tools\build.py` itself took 78 s there.
### vs2005: VCBuild runs the same steps as custom build steps (#4821)

VS2005's projects are VCBuild's `.vcproj`, which can't import MSBuild targets, and VS2005 has no cl 13 of its own, so
its Matching (Win32) is `matching.targets`' steps written as **custom build steps**: every command is the one the
targets run (`tools/gen-ide.py`'s `matching_steps`, `vs2005_matching`), run from the repository's root with `deps\`'s
`INCLUDE` (and `LIB` for LIB and LINK) set in the step, the tools by their path in `deps\`. No build.py, no link7.py.
Each project that has files of the build has a Matching configuration of type Utility (`ConfigurationType="10"`), and
the solution's Matching builds five of them (`libogg` and `libvorbis` aren't in it), `gtasa` after the other four:

| Project | Its files' custom build steps in Matching |
|---|---|
| `renderware` | VC6 (`/O2 /Gy /GX /MT /G5 /Ob2`) of each `.c` of `src\RenderWare\` the archives have, into `build\src\`; ML (`/c /coff /Cp`) of its three `.asm` files, into `build\link7\asm\` |
| `libpng` | VC6 of the 14 members of `thirdparty\prepared\libpng-1.0.12\` (Matching's own files, added to the project and left out of Normal) with its project's Matching flags, into `build\link7\libpng\` |
| `zlib` | VC6 of its 11 members, into `build\link7\zlib\` |
| `libjpeg` | cl 13 (`/O2 /Gy /GX /MT /J /TP`) of the 36 members of `thirdparty\prepared\jpeg-6b\`, into `build\link7\libjpeg\` |
| `gtasa` | cl 13 of the precompiled headers' units (`src\Game\win\event.cpp` and `ide\pch\precompiled_*.cpp`, `/Yc`, into `build\pch\`) and of every game unit with its header (`/FI` and `/Yu`, or none where vs2025's project says `NotUsing`), into `build\src\`; ML of asm/'s two files into `build\obj\`; RC of `gta_sa.rc` into `build\rsrc\`; cl 13 and LINK 7.0 of `tools\postlink\postlink.c`, the patcher, into `build\postlink\`; cl 13, LIB and LINK 7.0 of capstone's library and `tools\securom\securom.c`, the SecuROM pass, into `build\securom\` (a step on `securom.c` with capstone's files as its dependencies); **LIB** of each `link\lib\*.rsp` (a step on the response file, in `build\link7`, the archive deleted first); **LINK 7.0** of `link\gta_sa.rsp` (a step on it, in `build\link7`). Then the **post-build event**: LINK's exe copied as `build\gta_sa_normal.exe`, the patcher over it, the SecuROM pass (`build\securom\securom.exe`) over that, the result copied as `build\gta_sa.exe`, the compact exe |

Each project's pre-build event makes the folders its steps write to. Every unit's step has the `.pch` it uses as an
additional dependency, LIB's steps their response file's inputs and LINK's step all of `link\gta_sa.rsp`'s inputs.

How VCBuild 8 runs them (tried, below):
- **Order.** A project's file steps run in the order of their outputs and dependencies, not the files' order: each
  `/Yc` unit ran just before the first unit using its `.pch`, LIB after the objects it reads, LINK after the archives.
  Projects run in the solution's dependency order.
- **Not the project's custom build step.** VCBuild 8 doesn't run a Utility configuration's project-level custom
  build step at all (tried with three one-line projects: the post-build event runs, the project step never does), so
  LIB and LINK are file steps on the response files. vs2002's renderware and gtasa are the same shape for the same
  reason (#4821, lk14).
- **Parallel.** A project's file steps run one at a time; `vcbuild /M<n>` (and the IDE's parallel project builds)
  runs projects at once, here the four libraries, while `gtasa` waits for them. The commands have no `/FD` or `/Zi`,
  so no `vc70.idb` or `.pdb` is shared between them. From nothing: 2 min 58 s one project at a time, 1 min 55 s to
  2 min 9 s with `/M4` (three runs). One earlier `/M4` run left out one RenderWare step (`babinfrm.c`, reported as
  built) and LIB stopped at its missing object (`LNK1181`); it didn't happen again in three runs, nor ever without
  `/M`.
- **Out of date.** A step reruns when its file, one of its additional dependencies or its command changes: with
  nothing changed a build takes 4 s (the post-build event), after touching `Timer.cpp` 6 s (its unit, LINK, the
  passes), after touching RenderWare's `babinfrm.c` 7 s (its unit, LIB of `rwcore.rsp` and `rwcore-again.rsp`, LINK,
  the passes). A header
  isn't a dependency (VCBuild would need each of the 469 units' steps to list the 481 headers of `src\`): after changing a header, use
  **Rebuild**. The post-build event runs at every build of `gtasa` (the SecuROM pass, about 4 s).
- **Clean** removes the steps' outputs (objects, precompiled headers, archives, LINK's exe and map, the patcher),
  not the post-build event's (`build\gta_sa.exe`, `build\gta_sa_normal.exe`, `build\link7\gta_sa_compact.exe`) nor
  LINK's `.pdb`.

The debugger's command and working directory are in the `.user` file in VS2005: set `build\gta_sa.exe` and `deps\game`
in the project's Debugging properties.

### What builds where (2026-12-03, #4839)

Every solution builds both of its configurations from its own build engine, with no `build.py` or
`link7.py`. All on the user's Windows 11 laptop (i7, GTX 1050 and HD 630); "plays" is the scene hook's Grove Street
at noon (`port/linux/tools/scene-hook.patch`, applied to a scratch copy only), reached and held for its 200 frames.

| Solution, configuration | Built with | Result |
|---|---|---|
| vs2025, Normal Win32 | Visual Studio 2026 (18.12, MSVC 14.52, Windows SDK 10.0.26100) | **builds and plays** 0 errors, about 550 warnings (C4838 narrowing in braces, C5287 enums compared across types, ...); the exe, with the scene hook, reached the world (Grove Street at noon, 106 fps on the HD 630) |
| vs2025, Normal x64 | the same | **builds and plays** (#4835): 0 errors, no pointer truncation (C4311); the exe, with the scene hook, reached the main menu (through the intro's movies too, which ran their length as Win32's did) and Grove Street on the GTX 1050 (108 fps) and the HD 630 (103 fps), and its saves and the Win32 exe's load in each other: [x64](#x64-4835). Rebuilt without `ddraw.lib` (#4900, ide9): Grove Street again (110 fps, GTX 1050) |
| vs2010, Normal Win32 | VS2010's engine and compiler: .NET Framework 4's MSBuild with VC10 SP1 (16.00.40219) and Windows SDK 7.1, both from Microsoft's downloads, [extracted, not installed](#vc10-and-windows-sdk-71-extracted-4839) (ide7) | **builds and plays**: 0 errors, 26 warnings, 56 s from nothing; the exe reached Grove Street (100 fps on the GTX 1050). VC10 **RTM** (16.00.30319, the SDK's own compiler) miscompiles `resmem.c`'s `_rwResHeapAlloc` (the `firstFreeBlock` walk reads the first block's `next` forever) and the game hangs on the first frame of the world: use SP1, as VS2010 SP1 and `deps\vc10` are |
| vs2010, Normal x64 | the same, VC10 SP1's x64 compiler (KB2519277), and `dxguid.lib` from the [DirectX SDK (June 2010)](#the-directx-sdk-june-2010-for-x64-4900), extracted, not installed (ide9) | **builds and plays** (#4900): 0 errors, 26 warnings; the exe reached Grove Street (108 fps on the GTX 1050, `D3DX9_43.dll` next to the exe). It links no `ddraw.lib`: `DirectDrawCreateEx` is taken from `DDRAW.DLL` at run time |
| vs2005, Normal Win32 | VCBuild 8.00.50727 with VC++ 2005 Express's VC8 (cl 14.00.50727) and VS.NET 2002's Platform SDK from `deps\vc7` (Express has no Platform SDK), the Express's files [admin-extracted](#vc8-from-visual-c-2005-express-extracted-4839) (ide7): `vcbuild /useenv ide\vs2005\gtasa.sln "Normal\|Win32"` | **builds and plays**: 0 errors, 26 warnings, 2 min 30 s from nothing with `/M4`; the exe reached Grove Street (97 fps on the GTX 1050). What VC8 needed is [below](#vc8-from-visual-c-2005-express-extracted-4839) |
| vs2005, Normal x64 | **dropped** (the user, 2026-12-03, #4900): VC++ 2005 Express has no x64 compiler and the editions that have one aren't available, so vs2005 is Win32 only | |
| vs2025, Matching | `devenv ide\vs2025\gtasa.sln /build "Matching\|Win32"` (Visual Studio 2026 18.12, the IDE's own build, after #4888 made the vs2025 projects the source, ide7) | **matches**: from an empty `build\` in 43 s, `build\gta_sa.exe` `23343eaa...`; before it MSBuild on the project and on `matching.targets` (lk7, lk9, #4821), [above](#vs2025-and-vs2010-msbuild-runs-the-original-tools-4821) |
| vs2010, Matching | `devenv ide\vs2010\gtasa.sln /build` (Visual Studio 2026) and .NET Framework 4's MSBuild on `ide\matching.targets` (lk9, #4821) | **matches**, [above](#vs2025-and-vs2010-msbuild-runs-the-original-tools-4821); VS2010's IDE itself: the user built Normal and Matching there, and both work (2026-12-03) |
| vs2005, Matching | VCBuild 8.00.50727 (lk13, #4821): `vcbuild ide\vs2005\gtasa.sln "Matching\|Win32"` | **matches**, [above](#vs2005-vcbuild-runs-the-same-steps-as-custom-build-steps-4821); VS2005's IDE itself: the user built Normal and Matching there, and both work (2026-12-03) |
| vs2002, Matching | VS.NET 2002 on Windows XP (the user, 2026-12-03), before #4839's change | compiled and linked, but the patcher stopped at the import table: VS.NET 2002's compiler tool had compiled the game with options of its own, so the game and libjpeg are now custom build steps running deps' cl 13 (ide8). **Re-tested by the user in VS.NET 2002 on Windows XP after that change: it builds and works**, [below](#vsnet-2002-vs2002-3739) |

#### VC8 from Visual C++ 2005 Express, extracted (#4839)

The Express's files are an administrative install (`msiexec /a vcsetup.msi`, as for lk13's VCBuild), so nothing is
registered and `$(VCInstallDir)` is unknown to VCBuild: the build ran `vcbuild /useenv` with `VCInstallDir` and
`VSInstallDir` set to the extracted `Microsoft Visual Studio 8\Vc7\` and `\` (the admin install's folder names), `PATH`
to its `bin`, `Common7\IDE` and `vcpackages`, and `LIB` to its `lib` and `deps\vc7\PLATFORMSDK\Lib` (the Express has
only `kernel32.lib` of the SDK's). The headers are the project's own list (`/X`, `IgnoreStandardIncludePath`). An
installed VS2005 Standard or later has its Platform SDK under `$(VCInstallDir)PlatformSDK`, which the project names too.
What VC8 needed of the projects, all for vs2005's Normal only (`tools/gen-ide.py`'s `vcproj`), no source changed:

- **`<stdint.h>`**, which VC8 hasn't got (VC10 added it): `port\windows\vc8\stdint.h`, on the include path after VC8's
  own folders.
- **`static_assert`** (C++11), which the port and fix code uses at namespace and block scope: `port\windows\vc8\vc8.h`,
  forced in ahead of `precompiled.h`, defines it as a typedef of an array of -1 elements when false, for `_MSC_VER`
  below 1600 only.
- **The solution's libraries in the link**: VCBuild 8 doesn't link a solution dependency's library as the IDE does (the
  link missed every RenderWare and Vorbis name), so gtasa's link names them (`renderware.lib zlib.lib ...`) from
  `$(OutDir)`. LINK takes a library given twice once, so the IDE's own linking of them changes nothing.
- **No manifest** (`GenerateManifest="false"`): the C runtime is static (`/MT`), so there is no side-by-side assembly to
  name, and the extracted Express's `mt.exe` crashed (0xC0000005).
- **`_CRT_SECURE_NO_DEPRECATE` and `_CRT_NONSTDC_NO_DEPRECATE`**, VC8's spellings of the `_CRT_*_NO_WARNINGS` the
  other IDEs' Normal defines (only VS2005 SP1's headers and later read those): without them VC8 warned C4996 1,667
  times. The 26 warnings left are the code's own (C4805, C4291, C4355, C4005), the same as VC10's.

#### VC10 and Windows SDK 7.1, extracted (#4839)

VS2010 isn't available, so vs2010's Normal was built by its engine and toolset from Microsoft's own downloads,
extracted into a test folder, nothing installed: the Windows SDK 7.1 ISO (`GRMSDK_EN_DVD.iso`), whose
`Setup\vc_stdx86` and `vc_stdamd64` are VS2010's compilers and MSBuild's `Microsoft.Cpp\v4.0` targets (the v100
toolset) and `WinSDKBuild`, `WinSDKWin32Tools` and `WinSDKTools` the SDK's headers, libraries, RC and MT; and the
SP1 compiler update for it (`VC-Compiler-KB2519277.exe`), overlaid, with `ammintrin.h` (which the update's
`intrin.h` includes and leaves out, a known gap) from `deps\vc10`. Built with .NET Framework 4's MSBuild:

```bat
MSBuild ide\vs2010\gtasa.sln /m /p:Configuration=Normal /p:Platform=Win32 /p:TrackFileAccess=false ^
  /p:VCTargetsPath=<x>\MSBuild\Microsoft.Cpp\v4.0\ /p:VCInstallDir=<x>\vs10\VC\ /p:VSInstallDir=<x>\vs10\ ^
  /p:WindowsSdkDir=<x>\sdk\ /p:FrameworkSdkDir=<x>\sdk\
```

The properties stand for the registry entries VS2010's setup writes, and the targets' `UsingTask`s were pointed at
their assemblies' files (`Microsoft.Build.CPPTasks.*.dll`), which setup puts in the GAC; `TrackFileAccess=false`, as
the file tracker wasn't found without the SDK's registry entries, only turns off incremental builds. With VS2010 SP1
installed none of that is needed. The SDK 7.1 is what VS2010's 7.0A is plus Windows 7 SP1's additions; its
`kernel32.lib` has the `EncodePointer` and `DecodePointer` that VC10's LIBCMT imports.

#### The DirectX SDK (June 2010) for x64 (#4900)

Windows SDK 7.0A and 7.1 have no x64 `dxguid.lib` (nor `ddraw.lib`). vs2010's Normal x64 takes `dxguid.lib` from the
DirectX SDK (June 2010)'s `Lib\x64`: its `LibraryPath` is VC10's own followed by `$(DXSDK_DIR)Lib\x64`, so that only
what the Windows SDK hasn't got comes from it. `DXSDK_DIR` is the environment variable the DirectX SDK's setup sets
(its folder, with a final backslash); without it the project uses setup's default folder,
`$(ProgramFiles)\Microsoft DirectX SDK (June 2010)\` (`C:\Program Files (x86)\...` on 64-bit Windows, where VS2010's
MSBuild is a 32-bit process). For an extracted copy, pass it to MSBuild, e.g. `/p:DXSDK_DIR=<x>\dxsdk-jun10\` (the
folder holding `Lib\x64`). Tried with Microsoft's `DXSDK_Jun10.exe` (599,455,936 bytes, sha256
`705271dc83bfee54d9b94e028426e288d5f070784b7446d164f48ecfbb2a02cb`, Authenticode-signed by Microsoft, re-signed in
2021) unpacked by 7-Zip, only its `Include` and `Lib` folders copied, nothing installed or run. The DirectX SDK has no
`ddraw.lib` for any platform (DirectDraw's import library left it for the Windows SDK, whose x64 one starts with
Windows 8's), so x64 links none: under `GTA_PORT` and `_WIN64`, `osw.cpp`'s `ddrawGetAvailableVidMem` gets
`DirectDrawCreateEx` from `DDRAW.DLL` with `GetProcAddress`, as `GetDirectXVersion` does, in every IDE's x64.

### x64 (#4835)

Normal x64 builds and plays (Visual Studio 2026, the user's laptop, 2026-12-02, with #4834 merged); clang and
`lld-link` build the same configuration with the renderer choice, [`modern.py --link --x64`](#the-64-bit-exe---link---x64-4835). What it takes in
place of the 32-bit libraries:

- **D3DX9**: RenderWare's D3D9 driver calls `D3DXAssembleShader` (its vertex shaders are assembled from text at run
  time) and six of D3DX's matrix and vector functions. x64 links `d3dx9.lib` from Microsoft's `Microsoft.DXSDK.D3DX`
  package (`deps\dxsdk-d3dx`, fetched from nuget.org by `tools/fetch-deps.py`), the import library of
  `d3dx9_43.dll`. The game's files include DirectX 9.0b's D3DX headers by their path, and what they call is declared
  the same in both, but one flag isn't: 9.0b's `D3DXSHADER_SKIPVALIDATION` is `1 << 2`, which is
  `D3DXSHADER_SKIPOPTIMIZATION` to `d3dx9_43.dll`, and its assembler refuses it. `d3d9vertexshader.c` passes the DLL's
  `1 << 1` on `_WIN64` (x64c): until then no vertex shader assembled, and the peds and CJ weren't drawn. `d3dx9_43.dll` isn't part of Windows: vs2025 copies it next to `gta_sa.exe`; for vs2010, or to run the exe from the game's folder, copy `deps\dxsdk-d3dx\build\native\release\bin\x64\D3DX9_43.dll`
  there.
- **Ogg Vorbis**: `libogg` 1.3.6 and `libvorbis` 1.3.7 from Xiph's releases, projects of the solution, static, for
  both platforms (Win32 too, which no longer needs `vorbisFile.dll`).
- **EAX** (vs2010; vs2025's is OpenAL Soft's, [below](#eax-and-quicktime-on-openal-soft-and-ffmpeg-vs2025-4835)):
  Creative's `EAX.DLL` has no 64-bit build. With `GTASA_PORT_NO_EAX` (`AEAudioHardwarePC.cpp`) the device
  is DirectSound's own (`DirectSoundCreate8`), as on a sound card without EAX: `InitialiseEAX`'s property sets fail
  and the game plays without its reverb, as PC does there (on Windows Vista and later, without Creative's ALchemy,
  that's every card).
- **QuickTime** (vs2010; vs2025's is FFmpeg's): no 64-bit library either. With `GTASA_PORT_NO_QUICKTIME` (`AudioFileQT.cpp`) `loadQuickTime` is
  false, as on a PC without QuickTime: the user track player plays `.mp3` and `.wma` through Windows Media
  (`wmvcore.dll`, which 64-bit Windows has) and `.ogg` and `.wav` with its own decoders; `.aac`, `.m4a` and `.mov`
  aren't played. The movies are DirectShow's (`osw.cpp`), which 64-bit Windows has, so they play.
- **DirectDraw's import library**: x64 links no `ddraw.lib` (#4900; VS2010's SDKs and the DirectX SDK have no x64
  one): `ddrawGetAvailableVidMem` (`osw.cpp`) gets `DirectDrawCreateEx` from `DDRAW.DLL` at run time under `GTA_PORT`
  and `_WIN64`, and `ddraw.dll` isn't delay-loaded there.
- **Direct3D 8's DLL**: `GetDirectXVersion` (`osw.cpp`) tests for DirectX 8 by loading `D3D8.DLL`, which has no
  64-bit build on any Windows (64-bit Windows has it in `SysWOW64` only), so x64 would stop with "DirectX 9 is
  required": under `GTA_PORT` and `_WIN64` that test is left out and `D3D9.DLL`'s decides.
- **64-bit pointers**: the 13 truncations of a pointer to 32 bits that MSVC reports (C4311: `AEStreamingChannel.cpp`'s
  buffer offsets, `CustomBuildingDNPipeline.cpp`'s atomic spread, RenderWare's `d3d9rendst.c` render-state value,
  `skind3d9.c`'s constant count, `stdkey.c`'s frame offset and `world\pipe\p2\mbr\native.c`'s material indices) go
  through `uintptr_t` under `GTA_PORT`, as the Linux port's x86-64 fixes do; x64 reports none now. The 64 widenings
  of a 32-bit value to a pointer left (C4312) are values passed through a `void *` (render states, callbacks' data)
  and RenderWare's `0xffffffff` sentinels, which are fine. The car env map plugin's DFF data
  (`CustomCarEnvMapPipeline.cpp`) is PC's 24 bytes with a 32-bit pointer in them: under `GTA_PORT` and `_WIN64` it's
  read with the pointer left NULL and written with PC's size, as the Linux port's x86-64 build does (#4668); without
  that, the first car crashed in `RwD3D9SetTexture`.

### EAX and QuickTime on OpenAL Soft and FFmpeg (vs2025, #4835)

vs2025's Normal takes the Linux port's replacements for them (the user's choice, 2026-12-02), on prebuilt libraries
in `deps\` (`tools/fetch-deps.py` and `extract-deps.sh`, or the deps zip), linked dynamically: their DLLs are copied
next to `gta_sa.exe` by Copy file items (`CopyFileToFolders`), nothing run at build time. Only Visual Studio 2019 and
later read their headers (C99's and C++11's), so vs2010 and vs2005 keep what's above.

- **EAX**, Win32 and x64 (`GTASA_PORT_AUDIO_OPENAL`): `port\linux\audio\dsound_openal.cpp`, the DirectSound 8 the
  game's audio units call written on OpenAL Soft, is compiled into the game in place of DirectSound's `dsound.lib`
  and Creative's `eax.lib`: `AEAudioHardwarePC.cpp`'s `EAXDirectSoundCreate8` and `osw.cpp`'s `DirectSoundCreate8`
  are its. EAX 4.0's FXSlot0 reverb is an EFX EAX-reverb effect loaded with Creative's preset for each environment
  (OpenAL Soft's `efx-presets.h`), each source's Room its send to it, so `InitialiseEAX` succeeds and PC's zone and
  interior reverbs play, on any sound card (Creative's `EAX.DLL` gives none on Windows Vista and later without
  ALchemy) and on x64. On Windows the file is compiled against the SDK's `dsound.h`, as the game is, with the
  interfaces' methods PC never calls refused. OpenAL Soft 1.25.2's `soft_oal.dll` is copied as `OpenAL32.dll` (its
  readme's name for it), Win32's or Win64's. `GTASA_PORT_TRACE` (any value) prints the device and each EAX change to
  stderr, `GTASA_PORT_EAX=0` turns the reverb off, and OpenAL Soft's own settings apply (`%APPDATA%\alsoft.ini`,
  `ALSOFT_CONF`, `ALSOFT_DRIVERS`). The link warns that `EAXDirectSoundCreate8`, which `eax.h` declares
  `__declspec(dllimport)`, is defined in the exe (LNK4217): that's expected.
- **QuickTime**, x64 (`GTASA_PORT_USERTRACKS_FFMPEG`): `port\linux\audio\usertracks_ffmpeg.cpp`'s `CAudioFileQT`
  (FFmpeg 8.1.4's `avformat`, `avcodec`, `avutil` and `swresample`, BtbN's LGPL shared build) stands for
  `AudioFileQT.cpp`, which x64 leaves out: `.aac`, `.m4a`, `.mov` and `.mp3` user tracks are decoded to 16-bit stereo
  at 44100 Hz, as QuickTime's sound converter gave them. Windows Media stays `wmvcore.dll`'s (`AEWMADecoder.cpp`).
  Win32 keeps QuickTime 6's `qtmlClient.lib` (there's no official 32-bit LGPL FFmpeg build), so it plays those
  tracks where QuickTime for Windows is installed, as PC does.

Tried on the user's laptop (Visual Studio 2026, 2026-12-02, #4834 merged, the scene hook and a scratch switch that
scans the user tracks and retunes the player's car to the MP3 player): Win32 and x64 build with 0 errors; on the GTX
1050 and the HD 630 both open OpenAL Soft on the laptop's speakers with "EAX on EFX", and in CJ's house (area 3) the
reverb goes to EAX's living room at -1200 mB (environment 4) as PC's interiors do. x64 decoded `.m4a` and ADTS `.aac`
(AAC) tracks; OpenAL Soft's wave writer recorded each track's tone at -26 dB for its 12 s: on the GTX 1050 the two
in turn for the run's 40 s, on the HD 630 the first, after which the second was opened and stayed silent (one of the
MP3 player's stalls in PC's own code that the Linux port found, #4696 and #4697, fixed under `GTA_FIXES`, which
Normal didn't define then). With `GTA_FIXES` in Normal (ide4, the same day) the stall is gone: x64 played the `.m4a`
and the `.aac` in turn for the whole run on both GPUs (six tracks in 65 s), and Win32 a 48 kHz `.wma` and a 44.1 kHz
`.ogg` in turn on both GPUs (and the `.wma` with a 44.1 kHz `.wma` on the HD 630), where the build without
`GTA_FIXES` went silent after its first track on the HD 630. Win32's `.mp3` goes to Windows Media without QuickTime
(`AEUserRadioTrackManager.cpp`), and there it didn't play, with `GTA_FIXES` or without: the player skipped it or went
silent on it (a separate matter, not looked into). Win32 scanned the same tracks as QuickTime's, which the laptop doesn't have, so it didn't play them, as PC
doesn't there.

Licences: OpenAL Soft is LGPL-2.1-or-later and BtbN's FFmpeg build LGPL-3.0-or-later; both are used as DLLs, and
their licence files are in `deps\openal-soft\build` (`COPYING`, `LICENSE-pffft`) and `deps\ffmpeg-win64\build`
(`LICENSE.txt`), to ship with them.

## VS.NET 2002: `vs2002/` (#3739)

The native solution: VS.NET 2002 builds the matching exe itself, as the original's IDE did (#4821): custom build
steps run `deps\vc7`'s cl 13.00.9466 (VS.NET 2002's own version) on the game and libjpeg and VC6 on RenderWare, LINK
7.0 links `link\gta_sa.rsp` and LIB makes RenderWare's archives from `link\lib\*.rsp`; VS.NET 2002's own compiler
tool builds only the patcher and the SecuROM pass. No Python: nothing runs
`build.py`, `link7.py` or `securom.py`. It assumes VS.NET 2002 is installed. Open `vs2002\gtasa.sln`. It has
**Matching** only, in seven projects:

| Project | Type | Matching |
|---|---|---|
| `game` | Utility (`ConfigurationType="10"`) | Every game file of `src\Game\`, a custom build step per file running `deps\vc7\BIN\CL.EXE` from the root with build.py's command line (#4839): the canonical project's flags and include folders (`/nologo /c /O2 /Gy /GX /MT /J /Isrc ...`), the unit's precompiled header as vs2025's project says (`/FI` and `/Yc` of its header for a creator, `/FI` and `/Yu` for a user, nothing for the no-PCH exception's units, #3750), `/Fo` where `link\gta_sa.rsp` names the object (`build\src\<build.py's stem>.obj`), with `INCLUDE` set in the step to `deps\`'s system headers. The precompiled headers go to `build\pch\`, made by their creators: `src\Game\win\event.cpp` (C++'s `gtasa.pch`), `..\pch\precompiled_c.c` (C's) and `..\pch\precompiled_*.cpp` (the other headers'). The creators come first in the project's files (the `Precompiled header` filter, which holds `event.cpp` too), each a step whose outputs are its `.pch` and object, and every user has its `.pch` as an additional dependency, so either order VS.NET 2002 might take (the files' or the outputs'), makes them first. A pre-build event makes `build\src` and `build\pch` |
| `libjpeg` | Utility (`"10"`) | The game's libjpeg (`link\gta_sa.rsp` has its objects among the game's): the members of `thirdparty\prepared\jpeg-6b\` the game links, a custom build step each running `deps\vc7\BIN\CL.EXE` with its vs2025 project's flags (`/O2 /Gy /GX /MT /J /TP`) into `build\link7\libjpeg\` |
| `renderware` | Utility (`"10"`) | What VS.NET 2002 can't take as its own compiler, a custom build step per file: every `.c` of `src\RenderWare\` that the archives have, by VC6 SP5's cl from `deps\vc6` with build.py's flags (`/O2 /Gy /GX /MT /G5 /Ob2`) into `build\src\`; its three `.asm` files by ML (`/c /coff /Cp`) into `build\link7\asm\`; libpng's and zlib's members (`rtpng.lib`'s) by VC6 with their vs2025 projects' flags into `build\link7\libpng\` and `zlib\`. Then **LIB**, a custom build step on each of the 14 `link\lib\*.rsp` (in the project's `link\lib` filter, last): `LIB.EXE @link\lib\<archive>.rsp` in `build\link7`, its objects the step's dependencies and its archive the output (`build\link7\archives\`, `rwcore.lib` a second time in `again\`), redone when the response file or an object is newer |
| `postlink` | Application (`"1"`) | `tools\postlink\postlink.c`, the compact exe's patcher (#4822), compiled by VS.NET 2002's cl 13 (`/O2 /W4 /ML`, deps' headers) and linked as a console program into `build\ide\vs2002\Matching\postlink.exe` |
| `capstone` | Static library (`"4"`) | capstone's C library, its x86 disassembler's 13 files of `thirdparty\prepared\capstone-5.0.9\`, compiled by VS.NET 2002's cl 13 with capstone's configuration (`CAPSTONE_HAS_X86`, `CAPSTONE_USE_SYS_DYN_MEM`, `CAPSTONE_X86_ATT_DISABLE`, and `inline=__inline`, `vsnprintf=_vsnprintf` for cl 13's C; `/O2 /W1 /wd4616 /ML`) into `build\ide\vs2002\Matching\capstone.lib` |
| `securom` | Application (`"1"`) | `tools\securom\securom.c`, the SecuROM pass, compiled by VS.NET 2002's cl 13 (`/O2 /W4 /ML`) and linked with `capstone.lib` as a console program into `build\ide\vs2002\Matching\securom.exe` (the solution builds it after `capstone`) |
| `gtasa` | Utility (`"10"`) | The exe. Its files' custom build steps: asm/'s two files (HASP4's code and the data at c9e000) by ML into `build\obj\`, and `src\Game\win\gta_sa.rc` by RC into `build\rsrc\gta_sa.res`. **The link**, a custom build step on `link\gta_sa.rsp` (in the `link` filter, last): `LINK.EXE @link\gta_sa.rsp` in `build\link7`, with deps' `LIB` folders, its inputs (the objects and archives) the step's dependencies, `build\link7\gta_sa.exe`, its map and its PDB the outputs, redone when the response file or any input is newer. **The post-build event**: LINK's exe copied as `build\gta_sa_normal.exe` (the normal exe, unchecked), the `postlink` project's patcher over it into `build\link7\gta_sa_compact.exe`, then the `securom` project's SecuROM pass over that, copied as `build\gta_sa.exe`, the compact exe ([below](#the-post-build-step)) |

The solution builds `gtasa` after the other six. Every command a step runs is the one `ide\matching.targets` runs for
vs2010 and vs2025, from the same `matching_steps` of `tools/gen-ide.py`, so the two write the same files to the same
places (vs2005's file steps are the same commands too). The tools the steps run are `deps\`'s (`deps\vc6\BIN\CL.EXE`,
and `deps\vc7\BIN`'s CL, ML, RC, LIB and LINK, VS.NET 2002's own versions), by their path, so the installed Visual
Studio's directories and compiler tool settings don't decide anything; LINK's `LIB` and cl's and RC's `INCLUDE` are
set in the step to `deps\`'s folders.

**Why the game isn't VS.NET 2002's compiler tool any more** (#4839). Until then `game` and `libjpeg` were static
libraries VS.NET 2002 compiled itself, each file's settings build.py's. The user's VS.NET 2002 on Windows XP built
the whole solution and LINK linked, but the patcher stopped: "the IAT's +2c is 0x4a41c8, not the dump's
VirtualProtect ... the link's IAT isn't the dump's imports in its order: 43 slots". The compiler tool runs the
installed cl with the command line it makes from the settings (`/FD`, `/Fd`, `/EHsc` for `/GX`, the order of its
property pages, anything the IDE adds), which a replay could only guess, and some objects differed, which moved the
order of the imports. A custom build step is a command line the project spells out, so the game and libjpeg now run
build.py's own command, as the renderware project runs VC6.

**The tool projects keep VS.NET 2002's compiler tool.** `postlink`, `capstone` and `securom` are built by the
installed VS.NET 2002's own cl and linker with the settings above: their bytes never reach the exe (they're programs
the post-build event runs), so the IDE's own choices there don't matter.

**Why the link isn't VS.NET 2002's own linker tool (a `VCLinkerTool`).** VS.NET 2002 gives LINK its options in a
response file it writes (`link.exe @RSP...`), and LINK 7.0 doesn't read a response file named inside another
(`@gta_sa.rsp` there is `LNK1181: cannot open input file '@...'`, tried under wine); and `link\gta_sa.rsp`'s paths are
from `build\link7`, not the project's folder. A custom build step that runs `LINK.EXE @link\gta_sa.rsp` from
`build\link7` is the response file as it's checked in, with nothing derived from it. LIB's archives are the same.

**Tried in VS.NET 2002 by the user, and replayed under wine.** The user built the solution in VS.NET 2002 on Windows
XP (2026-12-03): every project built and LINK linked, and the patcher stopped at the import table because the
compiler tool's objects weren't build.py's (above). With the game and libjpeg as custom build steps (#4839, journal
2026-12-03, ide8) a scratch script replayed what devenv runs, from an empty `build\`: each project's pre-build event,
every custom build step and build event as a batch file run by wine's `cmd` from the project's folder (the file
steps in the order of their outputs and dependencies), and the compiler, librarian and linker tools of `postlink`,
`capstone` and `securom` as VS.NET 2002's cl, LIB and LINK command lines. The patcher and the SecuROM pass passed and
`build\gta_sa.exe` came out as the compact exe (sha256 `23343eaae1b8ec10...`). In the files' order as well, every
step's dependencies are made by a step before it. The game's cl command lines are build.py's: the same switches and
values for a `/Yc` creator (`event.cpp`), a `/Yu` user (`AnimManager.cpp`, of `precompiled_anim.h`) and a no-PCH unit
(`AnimBlendAssocGroup.cpp`); only the paths are spelled otherwise (build.py compiles in a folder of its own, from
`build\pch\`'s byte-identical copy of the header, into a `.pch` named by its flags' digest), and build.py puts the
precompiled header's switches before the `/I` folders. **The user's re-test in VS.NET 2002 on Windows XP (2026-12-03, after #4911) works.**
(The earlier replay, lk12's, ran the compiler tool's settings as guessed command lines; it matched, VS.NET 2002 didn't.)

What's left for the maintainer on Windows with VS.NET 2002, with what the installer's 442 sample and wizard
`.vcproj` files (7-Zip reads them from `deps\vsnet2002`) say about each:
- **Loading the solution and the seven projects**: done (the user's run): the Utility projects (`"10"`), the static
  library (`"4"`) and the applications load and build.
- **No project-level custom build step.** LIB and LINK are custom build steps on the response files themselves
  (renderware's 14 `link\lib\*.rsp`, gtasa's `link\gta_sa.rsp`), not the projects' own step, since VCBuild 8, VS.NET
  2002's engine's successor, never runs a Utility configuration's project-level custom build step (lk13, three
  one-line projects, [vs2005](#vs2005-vcbuild-runs-the-same-steps-as-custom-build-steps-4821)). The samples hint that
  VS.NET 2002 is the same: the two Utility samples with a project-level step (`RUNCREATEWORDASSEMBLY.VCPROJ`,
  `REGISTERCSHARPSERVERANDEXPORTTLB.VCPROJ`, both in Debug) repeat its commands in a build event, while the latter's
  Release, an exe, has the project step alone.
  File steps in a Utility configuration, a file of any kind with `Outputs` (and `AdditionalDependencies`, as
  `PRIMESSTEP4.VCPROJ`'s ML steps have), are the samples' own pattern (`RESOURCES.VCPROJ`'s resgen and
  `SATELLITEASSEMBLIES.VCPROJ`'s al steps).
- **Step order.** LIB's steps need the project's VC6, ML and libpng/zlib steps first, LINK's the ML and RC steps,
  and the game's `/Yu` units their header's creator. VCBuild 8 orders file steps by their outputs and dependencies
  (lk13, lk14); VS.NET 2002's order isn't confirmed, so the steps are in the right order in the files too: the
  response files last in their project (a `link` filter after the others), the precompiled headers' creators first
  in `game`. The user's run built renderware's archives after its compiles, so one of the two holds there.
- **Multi-line steps.** The samples write a step's lines with raw line breaks in the attribute; gen-ide.py writes
  `&#x0D;&#x0A;`, XML's character references for the same characters (as VS2005 writes them). The user's run read
  them (renderware's and gtasa's steps ran).
- **Out-of-date checks**: a custom build step on a file reruns when the file or its dependencies change, not when a
  header it includes does: Rebuild after changing a header of RenderWare's.

**No Normal in VS.NET 2002.** Normal needs no tool but the IDE's compiler and linker, and VS.NET 2002's cl 13 can't
compile `GTA_PORT`'s forms (`portcpu.h`'s intrinsics are `<intrin.h>`'s, which VC8 added); without `GTA_PORT`,
RenderWare's three `.asm` files need ML as a custom build step, as VS.NET 2002 has no MASM rule of its own. The
command-line non-matching build with VS.NET 2002's tools is `tools/link7.py --nonmatching`.

## The post-build step

What no linker gives the game's exe is two C programs that cl 13 and LINK 7.0 build from `deps\` (#4822), so the
compact exe's post-build steps run no Python: **the patcher**, `tools/postlink/postlink.c` (`build\postlink\postlink.exe`,
which `tools/postlink.py` builds when it's missing or its source changed; VS.NET 2002's `postlink` project builds it with
its own cl 13, matching.targets with deps' cl 13), and **the SecuROM pass**, `tools/securom/securom.c`
(`build\securom\securom.exe`, the user's option 2 of 2026-12-03), linked with capstone's C library built from
capstone 5.0.9's source (`thirdparty\capstone-5.0.9`, its prepared copy with `thirdparty\patches\capstone-5.0.9\`'s
C89 changes; VS.NET 2002's `capstone` and `securom` projects). The SecuROM pass is `tools/securom.py`'s in C, byte for
byte: `securom.py --check-tool` runs both on the last build's link and compares the exes and the text they give ML.
`tools/postlink.py` runs the two in turn on LINK 7.0's linked exe and its map: `build.py` on each of its links,
`link7.py --matching` on LINK's. The IDEs' Matching runs the two programs without postlink.py: matching.targets'
`GtasaCompact` target and VS2005's and VS.NET 2002's gtasa post-build event, with the programs their own build made.
By hand, from the root, that's:

```bat
build\postlink\postlink.exe build\link7\gta_sa.exe build\link7\gta_sa_compact.exe tools\postlink
build\securom\securom.exe build\link7\gta_sa_compact.exe build\link7\gta_sa.map . --objects build\src
copy build\link7\gta_sa.exe build\gta_sa_normal.exe
```

The SecuROM pass reads `tools\securom\securom.csv` (each function's slot size, kind and patched ranges with what
securom.py found; `rewritten.csv` and `config\functions.csv` had the first until #4886), `asm\securom\` and `link\gta_sa.sha256` from the root it's given, runs `deps\vc7\BIN\ML.EXE` (`--ml` names another)
on its batch in the exe's folder (`--work` another), and `--compact <the compact exe>` names a slot that differs.

One link gives both exes. The first is the compact exe, held to `link/gta_sa.sha256`, and exits 1 if it isn't
that, so the IDE reports a failed build; the second is the normal one, LINK's link as it is, with no pass and no check
(the user's ruling of 2026-12-02, #4822). In order:

| Pass | Program | What it does | From |
|---|---|---|---|
| iat | patcher | writes the dump's IAT over the linker's, after checking that each slot that isn't the dump's value is what the linker writes for the import the dump has there | `tools/postlink/iat.txt` |
| delay names | patcher | writes the delay-load hint/name table's two padding bytes the dump has over the linker's, the table found once in the link | `tools/postlink/delay-names.txt` |
| debug records | patcher | zeroes LINK 7.0's /DEBUG records, the debug directory and the CodeView record, as the original's are | the link's debug directory |
| header | patcher | the game's headers; it warns if the link's section layout is different | `tools/postlink/pe-header.bin` |
| truncate | patcher | ends the file where those headers say it ends | the game's headers |
| securom | `tools/securom/securom.c` | SecuROM's re-encoding of the dual and equivalent functions, for the compact exe only | each function's address from LINK's map, and the size of its code from its object, which is why it takes `--objects` |

`tools/postlink/`'s files are hand-kept, each saying how it was made: they were written once (#4822) from the dump's
IAT and delay-load names and the import libraries, and the generator (`postlink.py --regenerate`, imports.py,
`config/import-tables.csv`) and the patcher's Python twin (`postlink.py --check`, iat.py, fix-pe-header.py) went in
#4886: the compact exe's sha256 is the check. The patcher's `/noheader` (a fourth argument) leaves the link's own
headers, for a link with another layout compared by address (check-relocation.py's moved link).

A library member's object is found by its member name (`game:File.obj` is `File.obj` in the folder). Both of
build.py's naming (`src_Game_..._File.obj`) and an IDE's (`File.obj`) work.

## Modding: the symbols file

The command-line builds' links write a symbols file next to their exe, from that link's own output
(`tools/linksymbols.py`, #4750): Matching's `build/gta_sa.symbols.txt` and `build/gta_sa_normal.symbols.txt` (the IDEs' Matching builds, which run no linksymbols.py, write none: their exes
are the same, so build.py's files are theirs too),
`link7.py --nonmatching`'s `build/link7/gta_sa_nonmatching.symbols.txt` from LINK 7.0's map, and `modern.py --link`'s
`build/modern/gta_sa.symbols.txt` from lld-link's. Each is `address name` lines (a readable name after a tab where the
name is decorated) under a first comment line naming the exe, its base, whether it can move and its sha256:

```
# gta_sa_nonmatching.exe i386 PE, base 0x400000, fixed, sha256 33b67e5b...
0053bc80 ?Initialise@CGame@@SA_NPBD@Z	public: static bool __cdecl CGame::Initialise(char const *)
```

A mod made with a non-matching build reads its own exe's file, as the addresses move whenever code does: the matching
exes' and `link7.py --nonmatching`'s are `fixed` (loaded at 0x400000), the clang exe's `relocatable` (/DYNAMICBASE: at
run time `GetModuleHandleA(NULL) + (address - 0x400000)`). [README.md](../README.md#modding-the-symbols-file) has the
format, what's left out and an example of a mod resolving a name from it. If a link can't write its file, the build
says why and fails. Normal runs no tool after its link, so it has no symbols file: its PDB has every name, for the
debugger and for tools that read PDBs (`dumpbin`, DIA, `llvm-pdbutil`), and the linker writes a map with `/MAP` if one
is wanted (Linker, Debugging, Generate Map File).

## A modern compiler (#3741)

A command-line build (the IDE projects don't run it: their Normal is Visual Studio's own compiler). For debugging and modding, the game and RenderWare also compile with a modern compiler. It never matches; `--link`
makes a running exe of it ([below](#the-link---link-4684)). `tools/modern.py` compiles every `.cpp` and `.c` of
`src/` with clang as a Windows x86 compiler, against the same headers the matching build gives cl (`src\`,
RenderWare's SDK headers, VC7's, the Platform SDK's and DirectX 9.0b's in `deps\`), never an installed Visual Studio's
or Windows SDK's:

```sh
python3 tools/modern.py                      # every file: build/modern/obj/*.obj and build/modern/report.tsv
python3 tools/modern.py src/Game/Core/Timer.cpp --verbose
python3 tools/modern.py --show FILE          # the command line, for an IDE or a script of your own
```

It takes any recent clang (clang 21 was used): `clang` on the `PATH`, `--clang PATH` or `GTASA_CLANG`. On Windows
that's LLVM's installer's `clang.exe`. It needs only Python 3, clang and `deps\`. Each file is reported as compiles
(no warnings), warnings or errors, with its counts and first error, in `build\modern\report.tsv`, in the
`file(line,col): error: ...` form an IDE's error list reads.

All 467 files compile (2026-11-23, clang 21.1.8): 365 without warnings, 102 with warnings. Before #3741's fixes, 385
compiled. The warnings are cl 13's text that modern compilers frown on but take: a string literal given to a `char *`
(54 files), switches that leave out enumerators (24), unused values (9), comparisons that are always true or false (8),
narrowing in braces (3), and a few of other kinds. What `modern.py` gives clang, and why:

| Flags | Why |
|---|---|
| `--target=i686-pc-windows-msvc -fms-extensions -fms-compatibility -fms-compatibility-version=19.40` | Microsoft's ABI, name decoration and extensions (`__asm` blocks included), with Visual Studio 2022's language rules |
| `-std=c++14` | MSVC 2022's default |
| `-funsigned-char`, `-include src/Game/precompiled.h` (game files only) | build.py's `/J` and the precompiled header's text, as a forced include |
| `-DNONMATCHING` | every file's drafts, as the IDE projects' Normal does |
| `-DNOASM` | RenderWare's headers' own switch for `RwFastRealToUInt32Inline`, whose `__asm FLD DWord Ptr[x]` clang can't read: its C form instead |
| `-nostdlibinc`, then `-I src`, then `-isystem` for the rest in cl's order | deps/'s headers, not a Visual Studio clang would look for; deps/'s warnings aren't counted |
| `-fno-threadsafe-statics -fno-sized-deallocation -fno-exceptions` | so the objects need nothing VC7's LIBCMT lacks: `_Init_thread_header`, sized `operator delete`, `__CxxFrameHandler3`. The game throws and catches nothing, and VC7's STL leaves out its `try` blocks without `_CPPUNWIND` |
| `-fno-rtti` | cl 13's default, as build.py gives no `/GR`: no `??_R` type descriptors |
| `-Wno-error=c++11-narrowing` | narrowing in braces (skeleton.cpp's key tables of bytes, clouds.cpp's `RwRGBA`, garages.cpp's `case -2`) is a warning, as it is to MSVC 2022 (C4838, C4305): that text is what cl 13 compiles |
| `-fno-strict-return` (C++) | cl returns what's in `eax` from a non-void function that ends without a `return` (AEVorbisDecoder.cpp's `vorbisCloseCB`); clang would take the end as unreachable and trap there (`ud2`). The Linux port's switch too |
| `-fno-strict-aliasing` | the game reads one type through a pointer to another all over, which cl never took advantage of. The Linux port's switch too |
| `-ivfsoverlay build/modern/headers.yaml` (not on Windows) | header names matched without case, as on Windows: VC7's headers are `ASSERT.H` and the code says `<assert.h>`, its folders too (`<sys/types.h>` is `SYS\TYPES.H`) |
| `-g -gcodeview` (`--link` only) | CodeView debug information, for the PDB lld-link writes |
| `-O2 -fno-builtin-exp2` (`--link --opt` only, #4714) | the optimised exe; the optimiser would make `pow(2, x)` a call of C99's `exp2`, which VC7's LIBCMT hasn't got |

Two of deps/'s headers need a fix for clang: VC7's `XSTRING` casts to a dependent type with no `typename` in
`npos`'s initialiser, which modern compilers refuse; and VC7's x86 `va_start` in `STDARG.H` is the address of the last
named parameter plus its size, which clang's optimiser breaks once it inlines a variadic function (at `-O2` the
renderers' `port_snprintf` read the caller's stack as its arguments and faulted on OpenGL's and Vulkan's first shader,
#4714): the copy has clang's `__builtin_va_start`, `__builtin_va_arg` and `__builtin_va_end` (a `va_list` is a `char *`
to both). `modern.py` writes the fixed copies into `build\modern\include\`, ahead of VC7's, at each run
(`HEADER_FIXES`); deps/ itself is never changed.

**What was fixed in `src/`** (#3741), none of it changing a byte of the matching build (its gates are each PR's):
declarations modern C++ doesn't find (a function declared only as a `friend`, `nvc` in Entity.cpp and
`RpAnimBlendClumpGetAssociation` in TaskAnims.cpp and PedFight.cpp, which now include RpAnimBlend.h), C calls with no
prototype (clang 16 and later refuse an implicit declaration: `<string.h>` in batextur.c and baworld.c, baworobj.h in
baworld.c, `_rwD3D9RenderStateVertexAlphaEnable` in three RenderWare files), a definition whose type differs from the
SDK header's (`RwImageStreamGetSize`, `RwInt32` as rwcore.h and Android have it), and an include whose case differs from
the file's (ModelInfo.cpp's `2DEffect.h`). One `__asm` needed a guard: osw.cpp's `CheckCodeSum` takes `offset
startLabel`, which clang leaves an undefined `__MSASMLABEL_` symbol, so under `#if defined(__clang__)` it's `lea eax,
startLabel`, the same address; cl 13 compiles the `#else`, its text unchanged. The other `__asm` blocks of `src/`
compile as they are.

### With clang-cl or MSVC 2022 on Windows

`modern.py` runs clang's own driver. For an IDE's own compile, the same thing with `clang-cl` is, from the
repository's root (all 467 files compile with it, tried on Linux with clang 21's clang-cl and the overlay added):

```bat
clang-cl --target=i686-pc-windows-msvc /c /nologo /std:c++14 /J /FIsrc\Game\precompiled.h /DNONMATCHING /DNOASM ^
  /X /GR- /Zc:threadSafeInit- /Zc:sizedDealloc- -Wno-nonportable-include-path -Wno-error=c++11-narrowing ^
  /Isrc /external:Ideps\rw36\RW36\Graphics\rwsdk\include\d3d9 /external:Ibuild\modern\include ^
  /external:Ideps\vc7\INCLUDE /external:Ideps\vc7\PLATFORMSDK\Include /external:Ideps\dx90bsdk\sdk\Include ^
  /FoFile.obj src\Game\...\File.cpp
```

The game's `.c` files without `/FI` and `/std:c++14`, RenderWare's without `/J` either. Run `modern.py` once first,
for `build\modern\include\`. `/external:I`, not `/imsvc`: deps/'s headers have to come ahead of clang's own
`stddef.h` and the others, as they do for cl (with `/imsvc`, MemoryMgr.cpp and Vehicle.cpp lose VC7's `uintptr_t`).
clang-cl's exceptions are off unless `/EHsc` is given, which is what's wanted here. MSVC 2022's `cl` takes the same
switches without the two `-W` ones (`/external:I` is its own); that hasn't been tried (no MSVC here), and VC7's
headers may need more of `HEADER_FIXES` for it.

### The link: `--link` (#4684)

`python3 tools/modern.py --link` compiles every file and links them with LLVM's `lld-link` into
`build\modern\gta_sa.exe`: a non-matching game for 32-bit Windows, built by clang, that runs with PC's own D3D9
renderer, DirectSound and DirectInput (tried under wine into a game, 2026-12-01). `--link --fixes` defines `GTA_FIXES`
too, into `build\modern-fixes\`. `--link --opt` compiles at clang's `-O2` (the default is `-O0`, for a debugger) into
`build\modern-opt\` (`build\modern-opt-fixes\` with `--fixes`; #4714: played into the world on D3D9, OpenGL and Vulkan). It
needs `tools/build.py` run once first (its `rc.exe` gives the resources, `build\rsrc-nonmatching\gta_sa.res` with NONMATCHING defined: the device selection
dialog with the renderer's list, #4686; the objects' order is `link/gta_sa.rsp`'s). `lld-link` is the devenv's,
or LLVM's Windows installer's `lld-link.exe`, or `--lld-link PATH` / `GTASA_LLD_LINK`. `tools/modernlink.py` has the
details:

- **Objects.** link7.py --nonmatching's list in its order, with clang's objects of `src/` in cl's place. ML still
  assembles `src/`'s three `.asm` files (RenderWare's x86 maths) and what's left in `asm/` (HASP4), as clang can't
  read MASM. libjpeg 6b, libpng 1.0.12 and zlib 1.1.3 are compiled by clang from `thirdparty/` (their original
  releases, #2745, with `thirdparty/patches/` applied: `thirdparty/prepared/`'s copies), the members the reference link
  linked.
- **The C runtime is VC7's** `LIBCMT.LIB` and `LIBCPMT.LIB` (with `OLDNAMES.LIB`), as in the cl 13 link: everything
  clang's objects take from a runtime is there, given `modern.py`'s C++ flags (no thread-safe statics, no sized
  delete, no exceptions or RTTI), and `src/` is written against VC7's headers. A modern CRT (the UCRT and MSVC's STL)
  would need every file compiled against its headers instead, which only the x64 build tries (#4473, #4559), and a
  download this build doesn't need. `wincrt0.obj` is taken out of LIBCMT and given first, as lld-link would otherwise
  take `crt0.obj` for `__amsg_exit` before it looks for the entry point.
- **Libraries.** The Platform SDK's, DirectX 9's, Ogg Vorbis's and EAX's import libraries of `imports.LIBRARIES`,
  `d3dx9.lib`, `dinput8.lib`, QuickTime's, the GUID libraries, and VC7's `DELAYIMP.LIB` for `/DELAYLOAD` of d3d9,
  DINPUT8, DSOUND and DDRAW, all from `deps\`. lld-link writes the import tables itself, as LINK does.
- **Names.** Every name an object asks for is defined in `src/`, as for LINK's links: one nothing defines is an error
  (`/ALTERNATENAME`s from `config/aliases/` joined the last nine until they were defined; the folder went with #4873).
- **Flags.** link7.py's, without the original's layout: no `/FIXED` or `/FILEALIGN`, so the image can be relocated;
  `/DEBUG` with `build\modern\gta_sa.pdb` from clang's CodeView (`-g -gcodeview`), for a native debugger;
  `/SAFESEH:NO`, as ML's and VC7's objects have no safe-handler tables. The code is clang's `-O0`.

lld-link's `link.log` has about 1,900 warnings, all about the old CodeView in VC7's and VC6's objects (`unrecognized
magic`, `empty symbols subsection`, LIBCMT's PDB missing): their debug information is left out of the PDB.

#### The renderers: D3D9, OpenGL and Vulkan (#4688, #4724)

The exe has three renderers, chosen in the device selection dialog's "Renderer" list on every start: PC's Direct3D 9
(RenderWare's D3D9 driver), **OpenGL**, the Linux port's RWMBR driver (`port/linux/renderer`) with its GL ES 2
render queue on a desktop GL context, and **Vulkan**, the same driver with its Vulkan render queue (`rq/vulkan`).
`tools/modernrender.py` builds the other two and has the details:

- RWMBR's units are compiled by clang as the Linux port compiles them, with `port/windows/renderer`'s Win32 layer: the
  WGL context on the game's own window (no SDL), Win32 threads for the render queue, D3D9's list of video modes (made
  as RenderWare's D3D9 driver makes it, so that `gta_sa.set`'s index of the resolution is the same mode for every
  renderer and exe, #4767), with full-screen ones as D3D9 has them (#4725, #4768: the display's mode is changed, at
  `GetRefreshRate`'s rate, and the desktop's comes back when the game loses the focus and at its end; the desktop's own
  size, a failed change or `GTASA_PORT_BORDERLESS=1` is a window without borders over the monitor), and an
  `IDirect3DDevice9` with the gamma ramp and caps `osw.cpp` asks for. `psGrabScreen` (the gallery's photos,
  `RwGrabScreen`) takes the camera raster's pixels, which RWMBR's camera lock reads back from the last frame drawn
  (#4769). Windows has no GL ES: the context is OpenGL 4.1 or later, which reads the GL ES 2
  shaders (`#version 100`); `gl_win32.cpp`, written from `GLES2/gl2.h` at each build, looks every GL ES function up
  in the context, so nothing of `opengl32.dll` is imported and a D3D9 start never loads it.
- Both drivers define the same names (`_rwDeviceGetHandle`, the D3D9 entry points the game calls, the plugins'
  pipelines, the game's custom pipelines...). Each set's copies are renamed by `llvm-objcopy` (`d3d9_`, `mbr_`), and
  the shared names (146 functions) jump through a table the selection fills (`build\modern\render\render_sets.s`).
  `osw.cpp` (NONMATCHING) selects the saved renderer before RenderWare starts, as a driver registers its plugins in
  `RwEngineInit`; choosing another one in the dialog saves it and starts the game again with it, in the mode chosen.
- It needs the GL ES headers (`GLES2/gl2.h`, `EGL/egl.h`, `KHR/khrplatform.h`), the Khronos registry's committed in
  `thirdparty/khronos` (`GTASA_RENDER_INCLUDE` names others ahead of them, then the devenv's profile or pkg-config's
  `glesv2` are looked in), and `llvm-objcopy`. `GTASA_PORT_LOG=<file>` writes the
  renderers' traces there (`GTASA_PORT_TRACE=1` for more), as a Windows program's stderr goes nowhere.
- Vulkan is a second render queue backend in RWMBR's set (prefixed `vk_`), on a `VK_KHR_win32_surface` surface on the
  game's window. Nothing of `vulkan-1.dll` is imported (`vk_win32.cpp`, written at each build, looks each function up
  in the loader), so a machine without Vulkan only loses that choice: it falls back to D3D9 with a message. Windows has
  no shaderc: `tools/vkspirv.py` compiles the shaders' SPIR-V on the build's host with glslc (shaderc's: the devenv
  and `nix-shell nix/linux-port-shell.nix` have it, or `GTASA_GLSLC`) for every shader flag set
  `port/windows/renderer/vulkan-shaders.txt` lists (sets recorded from the Linux port, widened over the fog, the alpha
  test and the number of lights), into a table the backend looks its shaders up in. A set that isn't there is said in
  the log (`GTASA_PORT_LOG`) and its draws are skipped; `vkspirv.py --merge` adds the cache folder's
  `vulkan\missing-shaders.txt` to the list. It needs the Vulkan headers (`vulkan/vulkan.h`: Vulkan-Headers 1.4.357's,
  committed in `thirdparty/vulkan-headers-1.4.357`, or `GTASA_RENDER_INCLUDE`'s), glslc (or a table made elsewhere,
  `GTASA_VULKAN_SPIRV_TABLE`) and a C++ compiler for the host; without them the exe has D3D9 and OpenGL only.

#### On Windows, with LLVM's installer (#4713)

`modern.py --link` (and `--opt`) runs on Windows with no Visual Studio and no Windows SDK: the headers and libraries
are `deps\`'s (VC7's, its Platform SDK's, DirectX 9's), the C runtime is VC7's LIBCMT, and `deps\`'s ML and RC run
natively. Windows matches header names without case itself, so there's no VFS overlay. It needs:

- **Python for Windows** and **`deps\`**, as the other configurations do, and **a matching build once** (`py -3
  tools\build.py`, or the IDE projects' Matching), whose map gives the objects' order and whose `build\rsrc\gta_sa.res`
  the resources. That build needs `capstone` (`py -3 -m pip install capstone`), which it checks for before it starts;
  no GNU ld since #4478.
- **LLVM**, from llvm.org's Windows installer (any recent version; clang 21 is what's used on Linux, 23.1.7 was tried
  on Windows): `LLVM-<version>-win64.exe` up to LLVM 22, `LLVM-<version>-win64.msi` from LLVM 23. It has
  `clang.exe`, `lld-link.exe` and `llvm-objcopy.exe`. They're taken from the `PATH`, else from the installer's
  folder: the one the `.exe`'s registry key `HKLM\SOFTWARE\LLVM\LLVM` names, the `.msi`'s install location (it
  writes no key of its own: its entry in Windows' installed programs, which an install into a folder of your own,
  `msiexec /i LLVM-23.1.7-win64.msi INSTALL_ROOT=D:\llvm\`, keeps), or `%ProgramFiles%\LLVM\bin`, both installers'
  default. So the `.exe`'s "add LLVM to the PATH" isn't needed (the `.msi` doesn't offer it). `GTASA_CLANG`,
  `GTASA_LLD_LINK` and `GTASA_LLVM_OBJCOPY` name others. Neither installer has `llvm-undname`, so the exe's
  `gta_sa.symbols.txt` has no readable third column on Windows (`llvm-cxxfilt` reads no MSVC names).
- **For OpenGL**, nothing more: the Khronos headers it compiles against (`GLES2\gl2.h`, `gl2platform.h` and
  `gl2ext.h`, `EGL\egl.h` and `eglplatform.h`, `KHR\khrplatform.h`), which neither LLVM nor the Vulkan SDK has, are
  the Khronos registries' committed in `thirdparty\khronos` (pinned commits in its `VENDOR.md`).
  `GTASA_RENDER_INCLUDE` (folders separated by `;`) names other headers to take ahead of them.
- **For Vulkan**, its headers are Vulkan-Headers 1.4.357's, committed in `thirdparty\vulkan-headers-1.4.357`; the
  shaders' SPIR-V wants glslc, LunarG's Vulkan SDK's: its installer sets `VULKAN_SDK`, whose `Bin` has `glslc.exe`
  (found there when it isn't on the `PATH`). `vkspirv.py`'s host program, which writes the
  shaders' sources for glslc, is built as the exe's own code is, by clang against VC7's headers and LIBCMT and linked
  by lld-link, so it needs nothing more. The SDK's installer also puts its `Bin` first on the system `PATH`, sets
  `VK_SDK_PATH`, registers its layers under `HKLM\SOFTWARE\Khronos\Vulkan\ExplicitLayers` and updates the Vulkan
  loader in `System32` (`VulkanRT`); of those the build only uses `VULKAN_SDK`, so taking its `Bin` off the `PATH`
  again changes nothing here. Without glslc, `GTASA_VULKAN_SPIRV_TABLE` can name a table made on another
  machine from the same commit (`python3 tools/vkspirv.py --out vk_spirv_table.cpp` there): it's taken once every
  shader of this tree is in it, and refused as another revision's otherwise, so a machine without the SDK
  still gets Vulkan that way. Without glslc or a table the exe has D3D9 and OpenGL only.

```bat
py -3 tools\build.py
py -3 tools\modern.py --link             & rem build\modern\gta_sa.exe, -O0, and its PDB
py -3 tools\modern.py --link --opt       & rem build\modern-opt\gta_sa.exe, -O2
```

Visual Studio's own debugger reads lld-link's PDB: open the exe as a project of its own (File, Open, Project/Solution,
`build\modern\gta_sa.exe`), set its working directory to `deps\game` and start it (#4713's win4 debugged it that way
through the IDE projects' former Modern configuration). The first lines `modern.py` prints say which renderers the exe
got and why one is missing.

### For x86-64: `--x64` (#4421)

`python3 tools/modern.py --x64` compiles the same files for 64-bit Windows (`--target=x86_64-pc-windows-msvc`) into
`build\modern-x64\`, as a port build: it defines `GTA_PORT`, the switch `src/` uses for what the ports change and no
matching build defines. It turns on clang's 64-bit warnings (a pointer cast to or from a narrower integer, a 64-bit
value stored in a 32-bit one) and writes every file's diagnostics to `build\modern-x64\diagnostics.txt`, which is
the x64 port's inventory of what isn't 64-bit clean (#4421 has it by class and unit).

It compiles against a modern C runtime's headers (#4473). VC7's `LIBCMT.LIB` has no x64 build, so a 64-bit link takes
a modern CRT, and VC7's headers fall short for x64 anyway: they know `_WIN64`, but `SETJMP.H` has no x64 `jmp_buf`,
which rtpng.c's `png_struct` starts with. The CRT's include folders come ahead of VC7's:

```sh
python3 tools/modern.py --x64                    # wine's msvcrt headers, next to the wine on the PATH (the devenv's)
python3 tools/modern.py --x64 --crt none         # VC7's only: rtpng.c doesn't compile
```

```bat
rem Visual Studio 2022's: its include folder (the C++ library and vcruntime) and the Windows SDK's ucrt
python tools\modern.py --x64 --crt "%VCToolsInstallDir%include" --crt "%UniversalCRTSdkDir%Include\%UCRTVersion%\ucrt"
```

`GTASA_CRT` gives the same folders as `--crt`, separated by `;` on Windows and `:` elsewhere. Without either, `modern.py`
takes wine's: `include/wine/msvcrt` beside the `wine` on the `PATH` (the devenv has it), a UCRT-style CRT of C headers,
with `include/wine/windows` after deps/'s headers for the `<sal.h>` they include. A CRT with no C++ library in its
folders (no `<new>`, as wine's) is given to the `.c` files only: VC7's C++ library is written for VC7's CRT headers
(its `<cwchar>` and `<cmath>` want `fwide`, `mbsinit` and the `long double` functions, which wine's don't declare), so
the `.cpp` files keep VC7's. With Visual Studio 2022's folders (its include has the C++ library) every file gets them.
The first line `modern.py` prints says which it took. Only wine's has been tried (no Visual Studio here): with it every
file compiles, rtpng.c included, and the other files' diagnostics are the same as with VC7's headers.

With VC7's C++ headers (the default for the `.cpp` files) every file compiles too since #4835: the one that didn't,
`CustomCarEnvMapPipeline.cpp`'s 64-bit `static_assert(offsetof(...))`, takes clang's `__builtin_offsetof` under
`__clang__` (VC7's `offsetof` is a `reinterpret_cast`, which clang won't take as a constant), so cl 13's input is
unchanged. These objects are an inventory, not linked: the 64-bit exe is `--link --x64`'s, below, which compiles
against MSVC's own headers.

A port build has no assembly (#4472): x64 takes no `__asm`, and nothing assembles MASM. Under `GTA_PORT`, cpuext.c's
and osw.cpp's cpuid and rdtsc, and d3d9device.c's MXCSR, are compiler intrinsics
(`src/RenderWare/driver/common/portcpu.h`: MSVC's `<intrin.h>`, or gcc's and clang's `<cpuid.h>` and builtins);
d3d9device.c gives RenderWare its own C matrix and vector multiplies (bamatrix.c, bavector.c) in place of the three
`.asm` files and ssematml.c, skin2's D3D9 node blends with skind3d9generic.c's C in place of ssematbl.c, and the x87
precision control and osw.cpp's code-range check are left out. ssematml.c, ssematbl.c and x86matbl.c's
`_rpSkinIntelx86MatrixBlend` compile to nothing there. `--x64` also defines `RWINT32FROMFLOAT`, the SDK's switch for
rwplcore.h's `int32fromreal` (an x87 `fistp`): its C cast instead.

#### The 64-bit exe: `--link --x64` (#4835)

`python3 tools/modern.py --link --x64` builds `build\modern-x64-link\gta_sa.exe`, the game for 64-bit Windows built by
clang and linked by `lld-link`, with the three renderers of the 32-bit clang exe (D3D9, OpenGL, Vulkan) in the same
selection dialog. It's the IDE's [Normal x64](#x64-4835) built with LLVM instead of MSVC's compiler: `tools/modernx64.py`
reads `ide\vs2025`'s `Normal|x64` with `tools/project.py` and compiles each of its units (the game, RenderWare, zlib,
libpng, libjpeg, libogg, libvorbis, and the Linux port's OpenAL Soft DirectSound and FFmpeg user tracks) with that
project's defines, include folders, forced include and `/J`, against the configuration's `IncludePath`: clang's own
headers (its intrinsics'), MSVC's include folder, the Windows SDK's `ucrt`, `um` and `shared`, then `deps\`'s DirectX
9.0b and Platform SDK headers, as MSBuild orders them. C++ is C++14 with exceptions and RTTI, MSVC's defaults.
`--opt` compiles at `-O2` into `build\modern-x64-opt\`, `--fixes` keeps the project's `GTA_FIXES` (without it it's
left out, as for the 32-bit link) and adds `-fixes` to the folder.

- **Link.** MSVC's static x64 C runtime (`libcmt`, `libcpmt`, `libvcruntime`, the UCRT's `libucrt`: the project's
  `MultiThreaded`), the Windows SDK's x64 import libraries, and the project's own `AdditionalDependencies` from its
  `AdditionalLibraryDirectories`: `d3dx9.lib` from `Microsoft.DXSDK.D3DX`, OpenAL Soft's and FFmpeg's win64 import
  libraries (`deps\dxsdk-d3dx`, `deps\openal-soft`, `deps\ffmpeg-win64`), `d3d9`, `dinput8`, `dxguid`, `strmiids`,
  `winmm`, `ws2_32`, with `/DELAYLOAD` of `d3d9.dll` and `dinput8.dll`. No `ddraw.lib`: x64 takes `DirectDrawCreateEx`
  from `DDRAW.DLL` at run time (#4900). The resources are the 32-bit clang exe's `.res`. The DLLs the project copies
  next to its exe (`D3DX9_43.dll`, `OpenAL32.dll`, FFmpeg's four) are copied next to this one. The link warns that
  `EAXDirectSoundCreate8` is defined in the exe (LNK4217), as Normal's does; from a copy without MSVC's `.pdb` files
  it also warns of each library object's missing debug information (70 more).
- **The renderers.** `modernrender.py` builds RWMBR's set and the dispatcher for x86-64 too: C names without the
  underscore, 8-byte slots, and a `rip`-relative jump through them. The Linux port's pointer-width tests that only
  knew LP64 (`arch64define.h`'s `u_native`, the car env map plugin's 24-byte DFF data) take `_WIN64` as well.
- **MSVC and the SDK.** `--msvc` (or `GTASA_MSVC`) names MSVC's toolset folder, `VC\Tools\MSVC\<version>`, and
  `--winsdk` (or `GTASA_WINSDK`) the Windows SDK's, `Windows Kits\10` (its newest version with x64 libraries, or
  `--winsdk-version`). On Windows they're found when not given, from a Developer Command Prompt's
  `VCToolsInstallDir`, `WindowsSdkDir` and `WindowsSDKVersion`, else Visual Studio's `vswhere` and the SDK's registry
  key. Elsewhere they're given, as a copy of those two folders: only MSVC's `include` and `lib\x64` and the SDK's
  `Include\<version>\{ucrt,um,shared}` and `Lib\<version>\{ucrt,um}\x64` are read (about 400 MB). Headers are
  matched without case through `modern.py`'s VFS overlay, libraries through a folder of lower-case links.

```sh
python3 tools/modern.py --link --x64 --msvc ~/msvc/14.52.37025 --winsdk ~/winsdk     # a copy of the two folders
```

```bat
py -3 tools\modern.py --link --x64          & rem Visual Studio 2022 or later and a Windows 10/11 SDK, found by themselves
```

Built on Windows (the user's laptop, LLVM 23.1.7's installer, Python for Windows, no Developer Command Prompt): MSVC
14.52.37025 found by `vswhere` (Visual Studio 2026), SDK 10.0.26100.0 by its registry key, glslc from
`GTASA_GLSLC`; 555 files, all three renderers, linked with 1 warning. Played on the laptop (2026-12-03, the same
MSVC and SDK copied to Linux and linked there with clang and `lld-link` 21, the scene hook applied in a scratch copy
only): the main menu and Grove Street at noon on each renderer,
on the GTX 1050 (D3D9 98.5 fps, OpenGL 85.3, Vulkan 83.1: OpenGL 4.6 and Vulkan 1.4 on the NVIDIA driver) and on the
HD 630 (renamed, so that NVIDIA's profile leaves it there: D3D9 96.9 fps, OpenGL 81.0, Vulkan 85.3), with OpenAL Soft's "EAX on EFX". Saves load both ways with the 32-bit clang exe: a save of
the x64 exe loaded in the Win32 one, and the Win32 one's in the x64 one, each at the saved place, clock and money.

## What it needs

- **Normal**: Visual Studio (the C++ workload with its MSVC build tools, and a Windows 10 or 11 SDK for vs2025) and
  **`deps\`** for the SDKs' headers and Win32's libraries (RenderWare's SDK headers, DirectX 9.0b, VS.NET 2002's
  Platform SDK headers, EAX, Ogg Vorbis, QuickTime 6, the Windows Media Format 9 SDK's headers). Nothing else: no
  Python, no LLVM, no game files. VS2010 wants SP1 (VC10 RTM miscompiles RenderWare's resource heap, above) and its
  Windows SDK 7.0A (or 7.1), plus for x64 the DirectX SDK (June 2010) for its `dxguid.lib`, which that SDK hasn't got
  ([above](#the-directx-sdk-june-2010-for-x64-4900)). VS2005 wants a
  Platform SDK's libraries: Standard and later have one; with the Express, give LINK `deps\vc7\PLATFORMSDK\Lib`
  (Tools > Options > VC++ Directories, Library files).
- **Matching**: Visual Studio 2010 (vs2010) or 2017 or later (vs2025) with the C++ workload **with its MSVC build
  tools** (the workload's default): Matching compiles nothing with them, but a C++ project still loads the toolset's props,
  and with the workload's required components alone (no MSVC) it stops at `MSB4019: ...
  Microsoft.VCToolsVersion.VC.14.52.props` not found (win4, #4838); no Windows SDK is needed for it. **`deps\`**, one of the three ways in the README's [Getting started](../README.md#getting-started): the
  prepared zip unzipped in the repository's root, `tools\fetch-deps.py` and `tools/extract-deps.sh`, or your own
  copies (a piece that's missing is a `GTASA0006` error naming it). **No Python**: the post-link patcher and the
  SecuROM pass are C programs the build itself compiles with deps' cl 13 (capstone's C library from
  `thirdparty\capstone-5.0.9`, in the repository). No GNU ld, no MSYS2: LINK 7.0 is `deps\vc7\BIN`'s. No game files
  are needed to build.

Of `tools/`, Matching runs only the build's tools, the first group of [tools/README.md](../tools/README.md). Nothing
else: no compiler is installed, and the project files have no paths of anyone's machine in them.

## Keeping them current

**`vs2025\`'s projects are kept by hand and are the source** (#4817): `gtasa.vcxproj` (the game), `renderware.vcxproj`,
`zlib.vcxproj`, `libpng.vcxproj` and `libjpeg.vcxproj` (and Normal's `libogg` and `libvorbis`), with their `.filters`.
Their Matching configuration says, in Visual Studio's own settings, what every build compiles and how:

- a project's compiler is its `MatchingToolchain` property (`vc7`, VS.NET 2002's cl 13; `vc6`, VC6 SP5), and its
  switches and include folders are the Matching `ItemDefinitionGroup`'s `AdditionalOptions`,
  `PreprocessorDefinitions` and `AdditionalIncludeDirectories`;
- a game unit uses `Game/precompiled.h`'s precompiled header unless its own metadata says otherwise:
  `PrecompiledHeader` `NotUsing` (the no-PCH exception, #3750), or `PrecompiledHeaderFile` and `ForcedIncludeFiles`
  naming another header of `src\Game\` (#3751, #4475). Each such setting has its evidence in an XML comment next
  to it. `src\Game\win\event.cpp` and `ide\pch\`'s units are `Create` (`/Yc` through their `#pragma hdrstop`);
- `ExcludedFromBuild` leaves a file out of a configuration: the port's audio files out of Matching, asm's and
  RenderWare's `.asm` files (`MASM` items) out of Normal, libpng's upstream files out of Matching and its prepared
  copy out of Normal.

`tools/project.py` reads them without MSBuild, so tools/build.py, libsource.py and gen-ide.py read the same settings
on Linux and Windows. **To add a file**, add it to its project in Visual Studio 2022 or 2026 (Add > Existing Item, in
the folder's filter) or write its item into the `.vcxproj` and `.filters` by hand: it gets the project's definitions
(for a game `.cpp`, cl 13 with the game's switches and `/Yu` of `Game/precompiled.h`). Then run

```sh
python3 tools/gen-ide.py          # writes vs2010\, vs2005\, vs2002\ and matching.targets from vs2025\
python3 tools/gen-ide.py --check  # exits 1 if they're stale, or if vs2025\'s projects and src/ disagree
```

and commit what changed. `--check` fails when a file of `src/` isn't an item of gtasa's or renderware's project, or an
item names a file that isn't there. A file the matching link should have also needs its place in `link\gta_sa.rsp`
(by hand: `link7.py --write-response` went with config/matched/ in #4886), and a RenderWare, zlib or libpng unit its
archive's response file in `link\lib\` (`gen-ide.py --check` holds those to the projects). Changing a unit's precompiled
header changes the build: it needs the evidence the precompiled-header rulings ask for (the no-PCH exception, the
standing approval (2) of 2026-11-29), measured as those lists' entries were.

gen-ide.py also writes `thirdparty\prepared\jpeg-6b\` and `thirdparty\prepared\libpng-1.0.12\` (libsource.py's
copies, which every build compiles), from `thirdparty/` and `thirdparty/patches/`, so a change there is followed by
`gen-ide.py` too. Its output only depends on vs2025's projects, `link/`'s response files and `thirdparty/` (the GUIDs
come from fixed names), and it's CRLF, as Visual Studio writes it (`.gitattributes` keeps it as it is). Don't edit
`vs2010\`, `vs2005\`, `vs2002\` or `matching.targets` by hand: change vs2025's projects (or `tools/gen-ide.py`,
for what's those formats' own) instead.

## Tried, and not tried yet

Everything below ran on the user's Windows 11 laptop, with no MSYS2 and no wine; the results per solution are in
[What builds where](#what-builds-where-2026-12-03-4839).

- **Normal**, all three solutions with Normal: vs2025 in Visual Studio 2026 (`msbuild gtasa.sln /p:Configuration=Normal`,
  Win32 and x64, ide1 and ide2, #4839 and #4835), vs2010 with VC10 SP1 (Win32 and x64, x64's `dxguid.lib` from the DirectX
  SDK (June 2010), ide9) and vs2005 with VC8 (Win32), each by its own era's build engine (ide7). Each exe reached Grove Street with the
  scene hook. vs2010's projects also build in Visual Studio 2026 with `/p:PlatformToolset=v145` up to the link's
  `legacy_stdio_definitions.lib`, which VC10's C runtime doesn't need.
- **Matching**, all four solutions, none through `build.py`: vs2025 by `devenv /build "Matching|Win32"` and MSBuild,
  vs2010 by `devenv /build` and .NET Framework 4's MSBuild (`ide\matching.targets`), vs2005 by VCBuild 8, vs2002 by its
  steps replayed under wine on Linux; each `build\gta_sa.exe` is `link/gta_sa.sha256`'s.
- **The error list**: cl's `file(line): error C2065` (a deliberate error in a scratch copy) is an MSBuild error on the
  file and line in Visual Studio 2026 (win4, #4838), and so are matching.targets' `GTASA0006` errors for missing
  prerequisites.
- **Debugging**: F5 in a former configuration started a clang exe in `deps\game` and stopped at a breakpoint in
  `osw.cpp`'s WinMain ([On Windows](#on-windows-with-llvms-installer-4713) has how to do that without the projects).
  Normal's exe needs the game's folder as its working directory, which the projects set for Visual Studio 2010 and
  later (in VS2005 it's the `.user` file's: set it in the project's Debugging properties).

Tried in the IDEs themselves by the user (2026-12-03, #4900): VS.NET 2002 on Windows XP (Matching), VS2005 (Normal and
Matching) and VS2010 (Normal and Matching) all build and work. Not tried: Visual Studio 2026's Build menu (its
`devenv /build` is the same build). vs2005's Normal x64 isn't pending: it was dropped (no x64 compiler in VC++ 2005
Express, [above](#ide-projects)).
