# 2026-11-18: hd56, the import tables from a writer (#2746)

**Done:**
- `tools/imports.py` writes the import tables as Microsoft's linker does, from the import libraries of `deps/` (the
  Platform SDK's of vc7, DirectX 9's) and `config/imports/*.def`, and `config/import-tables.csv`: a row per import
  (DLL, the library's symbol, its IAT slot, `import` or `delay`) in the order of the hint/name table. Pure Python, no
  game bytes: the description is names, the libraries give the hints and ordinals, and every address is a relocation
  (`DIR32NB` for an RVA). `--check` compares each table with the compact exe's.
- Its two objects, `imports.obj` (directory, lookup tables, names) and `delayimp.obj` (the delay-load descriptors,
  lookup, bound tables, IAT, DLL names and module handles), are the members of a library `imports` in
  `config/libraries.csv` (path `tools/imports.py`), and `library-data.py` placed them: 15 sections, 27 rows of
  `config/libraries/imports-data.csv`. `asm/imports/008a2004.asm`, `rdata/008a1ee4`, the four DLL names in `.rdata`,
  `data/008e3ebc` and `bss/00c9a6bc` are gone or cut.
- `vorbisfile.def` lists all 34 of vorbisfile.dll's exports, as a hint is an export's place among the DLL's names
  (ov_clear's is 2): the non-matching build's import library gets the original's hints too.
- `library-data.py` follows RVA relocations, reads `asm/imports`, knows the import thunks' labels (a delay IAT entry
  starts at its thunk, `__imp_load_<symbol>`), and doesn't look for a section by its bytes when its symbols are said
  to be elsewhere. The non-matching build leaves `imports.obj` out (`build.linked_library_rows`) and keeps ld's `.idata`.

**Learned:**
- The directory has the DLLs in the order the linker met them (WINMM, vorbisfile, WS2_32, EAX, KERNEL32, USER32, GDI32,
  ADVAPI32, ole32), the IAT and lookup tables in ASCII order of the DLL names, and the names in the order met, each
  DLL's name after its first run: KERNEL32's imports are two runs, the game's and then the C runtime's after
  `ole32.dll`. The header's IAT size leaves out the last DLL's zero (0x378 of 0x37c).
- **The IAT isn't the linker's:** the compact exe is a dump of the running game, and its IAT has the loader's values,
  the addresses of the dumping machine's functions (Windows XP SP2's KERNEL32 at 7c80xxxx, EAX.DLL moved to 330000,
  vorbisfile at its own 10000000). No import library gives those, so `asm/imports/00858000` stays: binding it from the
  DLLs would need that machine's DLLs and EAX.DLL's load address, which is the process's.
- The delay-load tables: descriptors in the order met (d3d9, DINPUT8, DSOUND, DDRAW), lookup tables and IAT in ASCII
  order, bound tables in descriptor order, hints 0 (ddraw.lib's DirectDrawCreateEx says 9), and the padding after an
  odd-length name isn't zero (`d` after DirectInput8Create, `l` after DirectDrawCreateEx): those 0x3e bytes stay asm,
  and the lookup table points at their label.
- The delay loads' DLL names are 16-aligned strings among `.rdata`'s (884c30, 885650, 885a70, 885a80) and their module
  handles among `.bss`'s (c9a6bc, c9abcc-c9abd7): each is a section of its own, placed by its row.

**Figures:** `asm/` 575 files to 572; `asm/imports` 42,992 bytes of text to 17,192 (the IAT alone); `asm/rdata` 233,561
to 230,574; data-coverage.py's `.rdata` left in asm 0x8265 bytes in 144 files to 0x6d54 in 141. `check-relocation.py`
skips the written tables as it skipped `asm/imports` (the moved link takes ld's): 0 unexplained.

**Next:** the IAT stays asm unless the dump's values may be committed as data; the delay names' two pad bytes the same.
