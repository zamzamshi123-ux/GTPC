# 2026-12-03: #4821 (lk14) VS.NET 2002's LIB and LINK are custom build steps on the response files

**Asked:** lk13 found (#4880) that VCBuild 8 never runs a Utility configuration's project-level custom build step,
and put vs2005's LIB and LINK as file steps on `link\lib\*.rsp` and `link\gta_sa.rsp`. vs2002 (lk12, #4879) had them
as the renderware and gtasa projects' own custom build steps, in Utility configurations, which VS.NET 2002's engine,
VCBuild's ancestor, most likely skips the same way. Give vs2002 vs2005's shape, sharing the helpers.

**Done** (`tools/gen-ide.py`):
- `response_steps(steps)`, shared by vs2002 and vs2005_matching: a LIB step per `link\lib\*.rsp` (its objects the
  dependencies, its archive the output) and a LINK step on `link\gta_sa.rsp` (its objects and archives the
  dependencies; the exe, map and PDB the outputs, read from the response file's `/OUT`, `/MAP` and `/PDB`), each run
  in `build\link7` with deps' `LIB`. It replaces `archive_step` and `link_step`. vs2005's LINK step gains the PDB as
  an output; nothing else in vs2005 changes.
- vs2002's renderware: the project's `VCCustomBuildTool` is empty; the 14 response files are its files, in a
  `link\lib` filter after libpng and zlib, each with its LIB step. gtasa: the same for `link\gta_sa.rsp` (a `link`
  filter after asm and src). The post-build event is unchanged. Format 7.00 as before (`<FileConfiguration>`,
  `<Tool Name="VCCustomBuildTool" .../>`).
- ide/README.md: the renderware and gtasa rows, the open points rewritten with lk13's finding as the reason and
  what the installer's samples say about each (below).

**The .vcproj 7.00 schema, from the installer's 442 sample and wizard projects** (`7zz x` of
`deps/vsnet2002/en_vs.net_pro_full.exe '-ir!*.VCPROJ'`):
- File steps in a `ConfigurationType="10"` configuration on files of any kind, with `Outputs`, are the samples' own
  pattern (LOCALIZEDHELLOWORLD's `RESOURCES.VCPROJ` and `SATELLITEASSEMBLIES.VCPROJ`); `AdditionalDependencies` on a
  file step is in 7 samples (MASM's `PRIMESSTEP4.VCPROJ`).
- The two Utility samples with a project-level step (`RUNCREATEWORDASSEMBLY.VCPROJ`,
  `REGISTERCSHARPSERVERANDEXPORTTLB.VCPROJ`, Debug) repeat its commands in a pre- or post-build event, while
  REGISTERCSHARPSERVER's Release (an exe) has the project step alone: a hint that VS.NET 2002 doesn't run it in a
  Utility configuration either.
- The samples write multi-line steps with raw line breaks in the attribute, not `&#x0D;&#x0A;` (lk12's README said
  VS.NET 2002 writes the references). Kept the references, XML's form of the same characters, which a conforming
  parser keeps; listed as untried.
- Step order: unknown whether VS.NET 2002 orders file steps by outputs and dependencies as VCBuild 8 does, so the
  response files come last in their project's files, right in either case.

**Verified (Linux, wine; VS.NET 2002 isn't installed):** lk12's `play2002.py`, adapted to run each project's file
steps in waves by their outputs and dependencies (a step waits for any step whose output it names), from an empty
`build\`, 6 min 8 s: game 396 compiles (23 `/Yc`) and libjpeg 36, 0 failed; renderware's 124 VC6/ML steps, then
its 14 LIB steps in a second wave; postlink; gtasa's ML and RC steps, then the LINK step (exe, map and PDB in
`build\link7`); the post-build event's patcher and SecuROM pass ("rewrote 204 of 204 functions", "matches
config/gta_sa.sha256"). **`build\gta_sa.exe` is 23343eaae1b8ec1091477333cd21c0f59ffcb25fc0e617403c89406379362419,
the compact exe.** (A first run whose script compared `$(ProjectDir)..\..\build\...` and `..\..\build\...` as
different paths ran LINK beside RC and failed on the missing `.res`: the order of the steps matters, and the response
files being last in their project's files is what keeps a files'-order engine right.) The adapted script is backed up
in ~/.cache/gtasa-maintainer/lk14/play2002.py. `gen-ide.py --check`, and the gates of docs/workflow.md.

**Left:** trying it in VS.NET 2002 itself (ide/README.md's list).
