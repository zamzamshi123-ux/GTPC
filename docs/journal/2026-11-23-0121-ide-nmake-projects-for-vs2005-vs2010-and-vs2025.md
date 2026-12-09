# 2026-11-23: #3740 (ide) NMake projects for VS2005, VS2010 and VS2025, Matching and NonMatching

**Done:**
- **Layout** ([ide/README.md](../../ide/README.md)): `ide/vs2005/gtasa.sln` + `gtasa.vcproj` (solution 9.00, project
  8.00, `ConfigurationType="0"` with a `VCNMakeTool`), `ide/vs2010/gtasa.sln` + `gtasa.vcxproj` + `.filters` (11.00,
  ToolsVersion 4.0) and `ide/vs2025/` (12.00, no ToolsVersion, `PlatformToolset` `$(DefaultPlatformToolset)` so any
  Visual Studio from 2012 loads it without retargeting). One project each, configurations `Matching|Win32` and
  `NonMatching|Win32`, all 872 tracked files of `src/` listed in filters by folder (ClCompile, ClInclude, None), and
  IntelliSense given `src\`, `deps\`'s SDK headers (also as `IncludePath`, so it doesn't read the installed VC's) and
  `src\Game\precompiled.h` forced (it's `#ifdef __cplusplus`, so the C files are unaffected).
- **`tools/gen-ide.py`** writes them all and `ide/ide.cmd` from `git ls-files src` (or a walk of `src/` without git),
  CRLF, GUIDs from `uuid5` of fixed names; `--check` exits 1 if `ide/` is stale. `.gitattributes` has `ide/** -text`.
- **`ide/ide.cmd`** (what Build/Rebuild/Clean `call`): runs `tools\ide.py` with `GTASA_PYTHON`, else `py -3`, else
  `python`, with `call` so a `.bat` Python (pyenv-win's) returns, and `exit /b %ERRORLEVEL%`.
- **`tools/ide.py build|rebuild|clean Matching|NonMatching`**: Matching runs `build.py`; NonMatching runs
  `build.py --nonmatching` then `link7.py --nonmatching` (output `build\link7\gta_sa_nonmatching.exe`). It checks the
  prerequisites first (deps/, ld, capstone for Matching, and for NonMatching the matching build's map), puts MSYS2's
  `C:\msys64\opt\bin` and `usr\bin` at the end of the PATH if ld isn't on it, passes output through and writes the
  build's own failures in the error-list form: `GTASA0001` an exe that doesn't match, `GTASA0002` each differing
  function on its source file (from config/matched/, once for both exes), `GTASA0003` ld, `GTASA0004` any other exit.
  Clean removes the configuration's outputs and objects, not the content-keyed `build/compiled`.
- **`build.py`/`link7.py`: `GTASA_FULL_OUTPUT`** (`build.tail`): cl's, ML's, ld's and LINK's output was printed from its
  last 2,000 (1,500, 3,000) characters, which can cut a file's first errors; `ide.py` sets it to print all of it.
  Unset, nothing changes.
- README, ROADMAP (Phase 3) and workflow.md (`gen-ide.py --check` among the checks) point at it.

**Verified here (Linux):**
- `ide.py build Matching` ends in `matches` (2.5 min, cache warm); `ide.py rebuild Matching` (Clean took `build/obj`,
  `build/src`) matches again; `ide.py build NonMatching` links `build/link7/gta_sa_nonmatching.exe`.
- A compile error (`iElementSizeX` in AnimBlendAssocGroup.cpp) comes out as cl's three `file(141) : error C2065...`
  lines, exit 1. A one-byte change (`==` to `!=` at line 139) comes out as `GTASA0001` for each exe and one
  `<abs path>\AnimBlendAssocGroup.cpp : error GTASA0002: 4ce3b0 ...CreateAssociations...: 1 bytes differ`. Both
  reverted.
- `ide.cmd` under wine's `cmd.exe`, called from a batch shaped like the one VS writes (`call ...`, `if errorlevel 1
  goto VCReportError`), with stub `py.cmd`/`python.cmd`/`GTASA_PYTHON`: each branch is taken, the arguments arrive
  quoted, a nonzero exit reaches the caller, from a path with spaces and brackets too. Without `call` in front of
  `py`, a batch-file Python's exit code was lost, hence the `call`.
- All five XML files parse; the generator's output is byte-identical with and without git, and `--check` passes.
- MSBuild's own XSD (dotnet/msbuild's `Microsoft.Build.xsd`) can't validate any `.vcxproj` strictly: with Xerces it
  rejects `Include` on every `ClCompile` and `ProjectConfiguration`, which every Visual Studio project has. There's
  no published 8.00 `.vcproj` schema; VS.NET 2002's makefile wizard (`VC7/VCWIZARDS/MAKEFILEAPPWIZ/SCRIPTS/1033/
  DEFAULT.JS` in the installer) confirms `ConfigurationType` typeUnknown (0) and `VCNMakeTool`'s `BuildCommandLine`,
  `ReBuildCommandLine`, `CleanCommandLine` and `Output`; the IntelliSense attributes are 8.00's documented ones.

**Needs trying on Windows (maintainer):** opening each solution in VS2005, VS2010 and a current Visual Studio;
Build/Rebuild/Clean in both configurations; errors landing in the error list and double-clicking to the file (cl's
paths are absolute, `C:\...\src/Game/x.cpp`, mixed slashes); the debugger starting the exe with `deps\game` as its
working directory; the MSYS2 PATH fallback; `$(DefaultPlatformToolset)` in VS2022/2026.

**Learned:**
- The prerequisites aren't only Python and deps/ yet: both configurations need GNU ld (MSYS2's
  `mingw-w64-cross-mingw32-binutils`), Matching needs `capstone`, and `link7.py --nonmatching` takes its object
  order from the matching link's map, so NonMatching needs a Matching build first and, with modded sources, the
  map of the last one that linked. LINK 7.0 linking on its own (Phase 2) removes all three.
- `src/Game/Renderer/Occlusion.h` and `occlusion.h` differ only in case: a Windows checkout has one of them (#3863).

**Next:** the maintainer tries it on Windows. #3739 (VS.NET 2002) can reuse the generator's file list, filters and
GUIDs, the vcproj writer (7.00 is 8.00 without `ToolFiles` and the IntelliSense attributes) and `ide.py`'s
error translation for its post-build step.
