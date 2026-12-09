# 2026-12-03: Matching's targets in parallel, for vs2010 too, with the cl-built patcher (#4821)

**Done** (lk9). Three follow-ups to lk7's `matching.targets` (#4868) and lk8's patcher (#4870), in `tools/gen-ide.py`:

- **The patcher as a target.** `GtasaPatcher` builds `tools\postlink\postlink.c` with cl 13 and LINK 7.0 from `deps\`
  (postlink.py's `PATCHER_CL_FLAGS` and `PATCHER_LINK_FLAGS`) into `build\postlink\postlink.exe`, with inputs and
  outputs. `GtasaCompact` runs it over LINK's exe, then `securom.py --apply EXE MAP --objects build\src`, a new mode
  of securom.py: `postlink.securom_pass` in place, then the sha256 check postlink.py's main did. So securom.py is
  the only Python at build time.
- **vs2010.** The file moved to `ide\matching.targets` and both `gtasa.vcxproj` import it (`..\matching.targets`) in
  Matching; vs2010's NMake command lines through `ide.cmd` are gone. It uses nothing MSBuild 4.0 lacks: property
  functions, `[MSBuild]::Modulo`, `$(MSBuildNodeCount)`, Exec's `EnvironmentVariables`, item groups in targets.
  vs2005's `.vcproj` (VCBuild) can't import targets and stays on `ide.cmd`, as does vs2002's link step.
- **Parallel compiles.** cl 13 has no `/MP`. `GtasaCompiles` runs the MSBuild task with `BuildInParallel` on the
  targets file itself, once per job (`AdditionalProperties` `GtasaJob=N`). Each job compiles every `GtasaJobs`-th
  item by its `Index` metadata, with the same per-item inputs and outputs as before. It runs in two waves, each one
  MSBuild task: first the precompiled headers, asm/ and the library members, then the units. No `/Yu` can start
  before its `.pch` is written. `GtasaJobs` defaults to `$(MSBuildNodeCount)`, capped at 64: `-m`, or VS's parallel
  project builds setting. libjpeg/libpng/zlib are now compiled one file per item, so they're parallel and
  incremental per file.

**Verified** on the user's laptop (8 threads, VS 2026's MSBuild 18.12). Every run ended with `build\gta_sa.exe`
`23343eaa…`:
- From nothing: 122.5 s with one job (`-m:1`). With 8 jobs: 45.8 s (`ide\matching.targets -m`), 39.2 s
  (`vs2025\gtasa.vcxproj`), 40.8 s with `GtasaJobs=16`. `devenv vs2010\gtasa.sln /build "Matching|Win32"` took
  45.6 s, and .NET Framework 4's MSBuild (VS2010's engine) with `/m` took 42.5 s.
- Incremental: nothing changed takes 2.3 to 4.7 s. One touched `.cpp` takes 6.0 s and recompiles only that unit, then
  relinks and reruns the patcher and SecuROM. One touched header takes 37.2 s (every unit). A `#error` stops the build
  with cl's message, and the next build recovers.
- Objects: all 470 units, asm/'s 2, RenderWare's 3 `.asm` and the 61 library objects equal native `build.py`'s on the
  same machine. The comparison masks the COFF time stamp, `.debug$S` and `.file`. Relocation targets and
  weak-external defaults are compared by name. `build.py` itself took 78 s.
- On Linux, the wine-run patcher followed by `securom.py --apply` on build.py's LINK output gives `23343eaa…`.
- VS2010 itself isn't installed: the vs2010 project was built by VS 2026's MSBuild and devenv, and the targets by
  Framework 4's MSBuild.

**Learned.**
- The MSBuild task with `Properties="...%(Item.Identity)"` batches the task itself, so the jobs run one after the
  other. The jobs have to be one task's `Projects` items, each with its own `AdditionalProperties`.
- `$([MSBuild]::Modulo(%(Index), $(GtasaJobs)))` works in a target's item condition (metadata expands first).
- More jobs than threads gains nothing here. The compiles are cl-bound, and round-robin by index balances them well.

**Next.**
- vs2005 and vs2002 still use `ide.cmd` (VCBuild; VS.NET 2002's native link step).
- Nobody has opened the vs2010 project in VS2010 itself.
