# 2026-12-03: the SecuROM pass in C, with capstone 5.0.9's C library built by cl 13 (sec1, #4822)

**Asked** (the user's option 2 of 2026-12-03): port the Compact build's last Python step, `securom.py --apply`, to C,
linking capstone's C library built from its original source release with cl 13, x86 only, C89 fixes as patches beside
the pristine source; wire it into build.py, matching.targets, vs2005, vs2002 and CI so the Compact build runs no
Python; keep it on Windows XP-era tools.

**Done:**
- **`tools/securom/securom.c`**: securom.py's `apply()` in plain C (C89, cl 13's CRT, `_spawnv` for ML, nothing newer):
  `securom.exe <exe> <map> <root> [--objects DIR]... [--ml ML.EXE] [--work DIR] [--compact EXE] [--dump-ml FILE]`.
  It reads what securom.py reads (tools/securom/securom.csv, tools/securom/rewritten.csv, config/functions.csv for the slots'
  sizes, asm/securom/ in securom_bytes.py's grammar, link/gta_sa.sha256), finds each function in LINK's map by its
  address (publics first, then statics, the first whose object in the --objects folders defines it) and sizes its
  code from that COMDAT (coff.code_size), plans the moved functions' items (padding a short jmp skips as nops,
  sequences spliced or laid out near), collects the patched ones' touched instructions, writes one ML batch with the
  same text as securom.py, retries without a function ML refuses, resolves the X labels, puts back the tails, nops and
  patched ranges, and holds the result to link/gta_sa.sha256 (its own sha256). `--compact` compares each slot with the
  compact exe's. The one difference from securom.py: it takes functions by address, not config/matched/'s names, so
  it doesn't read config/matched/ (cfg2 is retiring it); check-relocation.py's moved link keeps securom.py's pass.
- **capstone 5.0.9**, the release securom.py's Python capstone is (nix's python3.14-capstone-5.0.9), from its GitHub
  release `capstone-5.0.9.tar.xz` (sha256 1b703518..., the release's own .sha256): `thirdparty/capstone-5.0.9/`, the
  79 files the x86-only build compiles and includes (`gcc -MM` with the build's definitions), byte for byte
  (`vendor-thirdparty.py` knows the release, now reading .tar.xz too). cl 13's C needed: `__int64` for `long long` and
  `I64` for printf's `ll` (platform.h), 64-bit constants without `ULL`/`LL` (x86.h's 79 EFLAGS bits, four sites in
  the x86 sources), 15 C99 declarations moved to the top of their block (cs.c, MCInst.c, Mapping.c, utils.c), and a
  `<stdint.h>` of ours that includes platform.h; `inline=__inline` and `vsnprintf=_vsnprintf` are definitions on the
  command line. Nine diffs and the header in `thirdparty/patches/capstone-5.0.9/`; `libsource.py` writes the prepared
  copy (`thirdparty/prepared/capstone-5.0.9/`, .c and .h only, folders kept; a new TOOL_LIBRARIES list), and the .inc
  tables come from the vendored folder by the include path. 11 MB vendored (10 MB of .inc tables), 0.76 MB prepared.
- **The build**: `postlink.py` has the recipe (`securom_commands`: cl of capstone's 13 files, LIB of capstone.lib, cl of
  securom.c, LINK; `build_securom` into build/securom/, keyed by every input's sha256) and `run()` runs the C pass after
  the patcher (`run_securom`). gen-ide.py writes the same commands as matching.targets' `GtasaSecurom` target
  (inputs: securom.c and capstone's files), vs2005's step on securom.c, and VS.NET 2002's new `capstone` (static
  library) and `securom` (console application) projects built by its own cl 13; the three post-build steps run
  `securom.exe build\link7\gta_sa_compact.exe build\link7\gta_sa.map . --objects build\src`. `GtasaPython` and the
  `GTASA_PY` lines are gone.
- **securom.py**: `--apply` is gone; `--check-tool` runs the C pass and securom.py's own over the patcher's output of
  the last link and compares the exes and the ML text (a CI step and a workflow.md check). capstone is imported only
  when it disassembles, so build.py runs without the capstone module.

**Why not capstone 4.0.2**, which builds with fewer changes (no C99 declarations, only the `long long` ones): its ML
text for today's 204 functions is securom.py's, but a linear sweep of the compact exe's whole code (0x401000 to
0x856c9a, 1,532,439 instructions, each one's size, padding test, operands and `masm()` text) differs from Python's
5.0.9 in 249 places, some real code: `rep stosw` printed `rep stosd`, `fnstsw dword ptr`, `comiss ... xmmword ptr`,
`punpckldq ... qword ptr`, `xchg` operand order, 3DNow! decoding. A future dual function with any of them would come
out wrong. capstone 5.0.9 built by cl 13 gives **0 differences** over the same sweep.

**Verified:**
- `securom.py --check-tool`: the C pass is securom.py's byte for byte, 204 of 204 functions, the 32,819 lines of the
  ML batch identical.
- Linux, cl 13 under wine, `rm -rf build` then `tools/build.py`: `matches` (about 1 min 40 s, before and after rebasing onto #4890's tools/securom/ paths); `build/gta_sa.exe` and
  `build/gta_sa_original.exe` 23343eaae1b8ec10...
- The laptop (Windows 11, Visual Studio 2026's MSBuild 18.12), vs2025's `gtasa.sln` Matching|Win32 with `/m`, from
  an empty `build\` and with `PATH` cut to `C:\Windows\System32;C:\Windows` (no Python anywhere on it): exit 0 in
  46 s, `build\gta_sa.exe` 23343eaae1b8ec10..., "the SecuROM pass rewrote 204 of 204 functions", and no capstone
  warning in the log (capstone at `/W1 /wd4616`; at `/W3` its C4244 and C4616 filled the error list). VCBuild 8
  (VC++ 2005 Express's) on vs2005's `gtasa.sln` Matching|Win32, the same way: exit 0 in 2 min, the securom.c step
  ran, the compact exe.
- VS.NET 2002 (not installed anywhere): lk14's replay script, given the linker's AdditionalDependencies, played
  ide/vs2002 from an empty `build\` under wine: game, libjpeg, renderware, postlink, then capstone (13 files by
  VS.NET 2002's cl, LIB) and securom (cl, LINK with capstone.lib), then gtasa's link and post-build event: "the SecuROM
  pass rewrote 204 of 204 functions", `build\gta_sa.exe` 23343eaae1b8ec10.... (The script passed a define as one
  argument `/D "x"`, which cl 13 doesn't split as VS.NET 2002's response file would: changed to `/Dx`, the capstone
  project replayed again.) The adapted script is in ~/.cache/gtasa-maintainer/sec1/play2002.py.
- The gates of docs/workflow.md.

**What Python is left:** none in the Compact build's post-build steps or in any IDE's Matching. `tools/build.py` itself
is Python (with no capstone or pefile now), and so are the tools that write or check the data the C pass reads
(securom.py writes tools/securom/securom.csv and asm/securom/; `--check-tool`), postlink.py's `--regenerate`/`--check`, and
the checking tools (try-func.py, check-relocation.py with securom.py's pass for its moved link, report.py).
