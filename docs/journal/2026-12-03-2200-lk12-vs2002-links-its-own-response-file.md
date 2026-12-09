# 2026-12-03: #4821 (lk12) VS.NET 2002's Matching links link/gta_sa.rsp with its own LINK 7.0, no link7.py

**Asked:** make ide/vs2002's Matching as close as possible to the original's IDE building the game: LINK 7.0 linking
the checked-in `link/gta_sa.rsp`, LIB making RenderWare's archives from `link/lib/*.rsp`, the postlink project's
patcher and `securom.py --apply` as the only Python step; no link7.py and no build.py.

**Done** (`tools/gen-ide.py`'s `vs2002`, now driven by `matching_steps`, the same steps `ide/matching.targets` runs):
- **game** (static library, VS.NET 2002's own cl 13 through the compiler tool, as before): each file's Object File is
  where the response file names it, `..\..\build\src\<stem>.obj` (event.cpp's too, the `/Yc` unit), and a pre-build
  event makes `build\src`. The precompiled headers stay in the project's intermediate folder. `gta_sa.rc` and the icon
  moved to gtasa.
- **libjpeg** (new, static library, VS.NET 2002's cl 13): the 36 members of `ide\jpeg-6b` the game links, with
  `config/libraries.csv`'s flags as compiler settings (`/TP` as Compile As C++), objects into `build\link7\libjpeg\`.
  gen-ide.py stops if a libjpeg flag has no setting (`VS2002_CL_SETTINGS`).
- **renderware** (Utility): VC6 custom build steps for its linked `.c` files into `build\src\` (not the intermediate
  folder any more), ML steps for its three `.asm` files into `build\link7\asm\`, and new VC6 steps for libpng's 14 and
  zlib's 11 members (rtpng.lib's) into `build\link7\libpng\` and `zlib\`, with `/X` and deps' include folders as the
  targets' `INCLUDE`. The project's custom build step runs `LIB.EXE @link\lib\<archive>.rsp` in `build\link7` for the
  14 archives (deleting each first, as the targets do), with every response file and input as its dependencies and
  the archives as its outputs.
- **gtasa** (Utility): ML steps for asm/'s two files into `build\obj\`, an RC step for `gta_sa.rc` (deps' `INCLUDE`
  set in the step) into `build\rsrc\gta_sa.res`; the project's custom build step `LINK.EXE @link\gta_sa.rsp` in
  `build\link7` with deps' `LIB`, its dependencies the response file and its 430 inputs (it no longer reruns at every
  build); the post-build event: copy the normal exe, `build\ide\vs2002\Matching\postlink.exe` over LINK's exe, then
  `securom.py --apply ... --objects build\src` (Python as ide.cmd finds it), copy the compact exe to
  `build\gta_sa.exe`. Every command line stops at the first failing command (`if errorlevel 1 exit 1`).
- The tools are deps/'s by path: VC6's cl, and VS.NET 2002's own ML, RC, LIB and LINK from `deps\vc7\BIN`.
- Multi-line custom build steps: `attr()` writes a CRLF in a value as `&#x0D;&#x0A;`, as VS.NET 2002 does (no other
  project had one, so nothing else changed).
- **Retired, as only vs2002 used them:** `link7.py --matching --compiled DIR`, `--only-link`, `--only-passes` and
  `--nonmatching --compiled` (it says what replaced them if given), `check_matching`'s `folders` and `patcher`;
  `ide.py link|postlink Matching --compiled DIR`, `CLEANED_COMPILED`, `COMPILED_STEPS` and error GTASA0005.
  `link_response(compiled_folder)` stays: securom.py's trial uses it.
- Stale docstrings: modern.py (the IDEs' Modern and ModernOpt configurations, gone since #4839), link7.py
  (NormalX32's link), linksymbols.py (LINK's NormalX32).
- ide/README.md's VS.NET 2002 section rewritten; ROADMAP, tools/README.md.

**Verified (Linux, wine; VS.NET 2002 isn't installed anywhere):** the Windows laptop has Visual Studio 2015
(`Microsoft Visual Studio 14.0`) and 2022 (`C:\gtasa-test\tools\vs`), no VS.NET 2002 devenv, so the solution was
played: scratchpad `lk12/play2002.py` reads gtasa.sln and the five projects and runs what devenv runs, from an empty
`build\` (build.py's moved away):
- game: 396 compiles (the 23 `/Yc` units first), 0 failed, by deps/vc7's CL.EXE from `ide\vs2002` with VS.NET 2002's
  switches (`/O2 /I... /X /FD /EHsc /MT /J /Gy /Yu"Game/precompiled.h" /Fp... /Fo"..\..\build\src\<stem>.obj"
  /Fd.../vc70.pdb /nologo /c /FI"Game/precompiled.h"`), one at a time (see Learned); LIB of game.lib.
- libjpeg: 36 compiles (`... /TP`), 0 failed; renderware: its 124 file steps (96 VC6 units, 3 ML, 25 libpng/zlib) and
  the 14 LIBs; postlink: cl and LINK of postlink.exe.
- gtasa: ML of asm/'s two files, RC, then `LINK.EXE @link\gta_sa.rsp`; the post-build event's patcher, then
  `securom.py --apply` ("rewrote 204 of 204 functions", "matches config/gta_sa.sha256"), then the copies.
- **`build\gta_sa.exe`: sha256 23343eaae1b8ec1091477333cd21c0f59ffcb25fc0e617403c89406379362419, the compact exe.**
  `build\gta_sa_normal.exe` differs from build.py's normal exe in 21 bytes, all LINK's stamps of the link (the PE
  header's and the debug directory's TimeDateStamp, the CodeView GUID and age).
- The script is backed up in ~/.cache/gtasa-maintainer/lk12/play2002.py.

**Learned:**
- cl's `/FD` (which VS.NET 2002 always passes) has every compile of a project write one `vc70.idb`: compiles of one
  project at once fail with C1033, so VS.NET 2002 compiling one file at a time matters (the targets don't pass /FD).
- Wine can't start a Linux program from `cmd` (no output, exit 0), so a post-build event's Python under wine needs a
  Windows Python.

**Left:** trying it in VS.NET 2002 itself (ide/README.md lists what); VS2005's Matching still runs build.py through
ide.cmd (VCBuild could run the same custom build steps as vs2002).
