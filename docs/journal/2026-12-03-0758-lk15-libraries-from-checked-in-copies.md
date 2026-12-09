# 2026-12-03: libjpeg and libpng compiled from checked-in copies, no patching at build time (#4817)

**Done** (lk15). The last part of #4817: build.py's compiles of libjpeg, libpng and zlib no longer apply
`thirdparty/patches/` in memory. lk3's question, (A) committed patched files or (B) a Python preparation step, had been
settled in practice by the IDE work: gen-ide.py already wrote whole prepared copies (`ide/jpeg-6b/`,
`ide/libpng-1.0.12/`) that every IDE's Matching compiles with no Python. Those copies move to one place both builds
share, `thirdparty/prepared/<folder>/`, and `tools/libsource.py` compiles from them in place:

- `libsource.objects` compiles each member from `compiled_folder(row)`: the prepared copy when the library has
  patches, else its folder of `thirdparty/` (zlib, which has none). A `{other}` flag is now `/I` that library's folder
  (libpng's `{zlib}`), as matching.targets has it, instead of zlib's headers copied next to libpng's files.
- `libsource.prepared` (upstream plus the diffs) only generates the copies: `tools/libsource.py` writes them (with a
  README.txt each) and `--check` compares. gen-ide.py runs it in its own write and `--check`, so the existing
  `gen-ide.py --check` gate fails when a copy and upstream-plus-diffs disagree. `thirdparty/<lib>/` stays upstream's
  byte for byte and the diffs stay the record of what changed.
- modernlink.py (clang) and the Linux port's thirdparty.py read the same copies (`libsource.files`).
- The IDE projects now name `thirdparty\prepared\...` (regenerated); no other change in them.

**Checked.** The 61 library objects (libjpeg 36, libpng 14, zlib 11) are the same as before section for section,
relocation for relocation (by symbol name) and symbol for symbol; they differ only where cl writes the compile's paths
(`.debug$S`, the `.file` record and so the symbol indexes), which already changed from build to build as libsource.py
compiled in a temporary folder. `build/gta_sa.exe` is still 23343eaa...

**Decided.** Not `thirdparty/patches/<lib>/`: libsource.prepared takes every `.h` of that folder as one of ours, so
whole copies there would read themselves back, and a folder of diffs holding upstream's unchanged files is confusing.
`thirdparty/prepared/` keeps the three roles apart: upstream's, our changes, and what's compiled.
