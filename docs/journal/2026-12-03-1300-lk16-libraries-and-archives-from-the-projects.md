# 2026-12-03: the libraries and archives come from the projects; archives.csv and libraries.csv's flags go (#4817)

**Done** (lk16, step (b) of "projects as the source", after step (a)'s game and RenderWare units):

- `ide/vs2025/zlib.vcxproj`, `libpng.vcxproj` and `libjpeg.vcxproj` have a Matching configuration as gtasa's and
  renderware's do. Each has its `MatchingToolchain` (zlib and libpng `vc6`, libjpeg `vc7`) and switches
  (`AdditionalOptions`; libpng's `PNG_*` options as `PreprocessorDefinitions` and zlib's folder as an include). Their
  Matching units are the files compiled: libpng's prepared copy is Matching-only and its upstream files Normal-only,
  as before.
- `tools/libsource.py` compiles each library's members from its project (`libsource.matching`): the toolchain, flags,
  include folders and folder, and it fails if link/'s response files name a member the project has no unit for.
  `config/libraries.csv` loses its `toolchain` and `flags` columns. Its rows and `config/libraries/` stay, as each
  library function's address, size and fill (check-relocation.py, report.py, the response check read them), which
  is cfg1's part of emptying config/.
- **`config/archives.csv` is gone.** `link/lib/*.rsp`, which LIB already ran on, are the archives' source.
  `archives.read()` reads them back into the same rows: the archives in link/gta_sa.rsp's order, members first first,
  libraries taken whole by their row of config/libraries.csv or deps/ path. It gives exactly what archives.csv had.
  `link7.py --check-response` writes them back and compares (their form). Its new `archive_problems` holds their
  members to the projects: every Matching unit of renderware, zlib and libpng is in exactly one archive, and every
  member is such a unit.
- `tools/gen-ide.py` takes the libraries' switches from their projects (libjpeg's VS.NET 2002 settings, the targets'
  library commands, vs2010's libpng defines) and the other IDEs' file lists from the canonical projects' items
  (`normal_files`, `files`) instead of git's lists of thirdparty/ and libsource's. modernlink.py's clang flags for
  the libraries come from the projects too. The derived files don't change.

**Kept, on purpose.** ide/matching.targets stays derived (gen-ide.py writes it from the projects, `--check` holds it)
rather than a hand-kept generic file. A new unit needs `link7.py --write-response` anyway before the matching link
has it, so a derived targets file costs nothing more, and MSBuild 4.0 (vs2010) can't share one generic file without
a per-unit project instance for parallel compiles. (`config/link.txt`, gen-asm.py's old list of the original's functions, went with cfg1's #4887.)

**Checked.** The libraries' 61 objects are the same as main's section for section and symbol for symbol, the
compact exe is 23343eaa..., and every gate passes. VS 2026's MSBuild builds the solution's Matching on the Windows
laptop.
