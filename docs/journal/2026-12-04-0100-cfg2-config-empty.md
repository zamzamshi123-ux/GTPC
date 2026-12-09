# 2026-12-04: config/ is empty (cfg2, #4886)

**Done.** The user's goal for #4886 ("ideally we should end up with a config/ folder empty"): what was left in config/
goes beside the tools that read it, unchanged.

- `config/functions.csv` → `tools/report/functions.csv`: report.py's list of the original's functions (sizes and
  units, for decompilati.onl's figures), also read by build.py's mismatch report, export-symbols.py's names for what
  isn't src/'s and find-rewritten.py. `build/report.json` (objdiff, native) and `--summary` are byte for byte as
  before.
- `config/libraries.csv` and `config/libraries/` → `tools/libraries/` (`libraries.csv` and a csv of each library's
  functions and data): libraries.py's, which archives.py, libsource.py, gen-ide.py, check-relocation.py,
  export-symbols.py and vendor-thirdparty.py read through it. export-symbols' and linksymbols' outputs are byte for byte
  as before.
- header-pool.py read every csv of config/ for the names PC defines: now tools/report/, tools/libraries/ and the
  matching link's map.
- post-report.py's clean-tree check looks at asm/ and tools/; the toolchain action's cache key hashes tools/** where it
  hashed config/** and tools/*.py.
