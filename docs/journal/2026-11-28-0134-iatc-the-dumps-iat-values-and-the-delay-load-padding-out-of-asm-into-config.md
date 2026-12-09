# 2026-11-28: the dump's IAT values and the delay-load names' padding out of asm/, into config/ (iatc)

**Asked (maintainer, 2026-11-28):** move the data only the dump has out of asm/ into config/, so asm/ holds only HASP4
and SecuROM (#3736; adt's journal of #4296 listed the files).

**Done**
- config/import-tables.csv has a `dumped` column: each import's dword in the compact exe's IAT, what the dumping
  machine's loader put there, taken from asm/imports' labels (each label checked to be the slot imports.py gives that
  import, and each DLL's end a zero). The delay-load rows have none.
- imports.py writes the IAT into `imports.obj` (its first section, `.idata$5`), from that column, each DLL's zero after
  it as the lookup tables have, and the directory points at it by a relocation like any other table (the "not kept"
  path to asm/'s labels is gone). config/libraries/imports-data.csv places it at 858000, 0x380 with its fill, so the
  slot takes in 858378's 8 zeros (the last DLL's zero and the alignment to 858380): asm/rdata/00858378 went too.
- The delay-load hint/name section of `delayimp.obj` is placed at 8a1fa4 (0x40). Its two non-zero padding bytes are
  config/libraries/imports-padding.csv (`symbol,byte`: `d` after DirectInput8Create, `l` after DirectDrawCreateEx),
  the linker's buffer the dump has; the references row that sent `$names` to asm/'s `unk_8a1fa4` went.
- iat.py takes the dump's IAT and its imports from imports.py (`imports.iat()`) instead of parsing the asm, with the
  same refusal of a slot that isn't LINK's entry for that import. postlink.py's delay_names takes the table and its
  padding offsets from `imports.delay_names()`.
- config/link.txt: 858378's line went; 00858000's and 008a1fa4's stay, as the placeholder lines the slots are emitted
  at (as 008a1ee4's and 008a1fe4's are), and the non-matching build drops the `imports/` one as it did.
- link7.py's SKIPPED loses the two objects that are gone, and its `_imp__` exclusions (asm/imports' object).
  data-coverage.py loses its asm/imports kind.

**Learned**
- Same bytes: both exes as before (sha256 23343eaae1b8ec10..., patched = config/gta_sa_patched.sha256), LINK 7.0's
  image after the passes (`build.py --link-only --link7`'s build/gta_sa_original.exe) byte for byte the same, and
  link7.py --compare's full file the same. LINK's raw output differs only in its timestamps.
- `imports.py --check` now has 0 tables differing, the IAT and the delay-load names included.
- data-coverage.py: `.rdata` 0x5af bytes in 7 files to 0x1ef in 4, the total 0x5e3 to 0x223.
- link7.py --compare's `.rdata` in place goes from 0x47ac6 of 0x47f22 to 0x47a7e of 0x47eda (99.62% both): the 0x48
  bytes of 858378 and 8a1fa4 are imports.py's objects' now, which it leaves to LINK, as the rest of the tables.

**Next**
- Still in asm/ for ld until the LINK flip, written by LINK itself: rdata/00858380 (the debug directory), 00884c39
  (the padding after `d3d9.dll`), 0088df44 (the CodeView record), data/008a5a4c (the zeros before `.data`); and
  0085eedc until #4296.
- library-data.py's DATA_FOLDERS still lists `imports`; #4296's skip of a gone folder covers it.
