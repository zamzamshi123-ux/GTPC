# 2026-11-16: lib4, libjpeg built from IJG's 6b source (#2745)

**Done:** all 242 of `Libraries/libjpeg`'s functions (5c26b0-5d0240) left asm/. They're compiled at build time from IJG's
own jpegsrc.v6b.tar.gz with the game's cl 13, and placed by `config/libraries/libjpeg.csv` as lib2's machinery places
qtmlClient.lib's sections. None are left in asm.

- **Source.** gtasa-android's `thirdparty/jpeg-6b`, its three patches reversed, is IJG 6b exactly: all 57 of its files
  are byte-identical to `https://www.ijg.org/files/jpegsrc.v6b.tar.gz` (sha256
  `75c3ec241e9996504fe02a9ed4d12f16b74ade713972f3db9e65ce95cd27e35d`, the same one Android's VENDOR.md records). As
  nothing of the library is committed here, the build reads it from `deps/jpeg-6b/jpegsrc.v6b.tar.gz`: `fetch-deps.sh`
  downloads it, `extract-deps.sh` checks it and `package-deps.py` packs it for the CI zip. Nothing is unpacked or run
  from it: `tools/libsource.py` reads its `.c` and `.h` files out of it as data.
- **Ours.** `config/libraries/libjpeg/` has Android's `jconfig.h` (6b ships none) and its three diffs: `jmorecfg.h.patch`
  and `jerror.c.patch` as Android has them, and `jmemnobs.c.patch` with PC's `CMemoryMgr::Malloc(size_t, unsigned int)`,
  called with 0. PC has the same configuration as Android and the same two game changes.
- **Flags.** `/O2 /Gy /GX /MT /J /TP`, the game's own flags as C++, in libjpeg's row of `config/libraries.csv` (a new
  `flags` column, empty for qtmlClient). See the [symptom](../symptoms/2026-11-16-1306-libjpeg-is-androids-configuration-built-with-the-games-flags.md)
  for what each one changes.
- **Build.** A libraries.csv row whose file is a `.tar.gz` is a source library. `libsource.objects` compiles the 36
  `.c` files config/libraries/libjpeg.csv names as members (`jutils.obj`), in one cl run, into
  `build/obj/libraries/libjpeg/compiled-<key>`, keyed by the flags and every file's contents, so a link only compiles
  them the first time. `libraries.write` then takes those objects where it would take an archive's members. The 10 other files
  Android's DWARF lists that compile to no code with this configuration aren't compiled.
- **Data** stays in asm. 38 rows of `config/libraries/libjpeg-references.csv` point what the code reads at the asm's
  labels: 17 statics keyed by member (the `aanscalefactor` tables, the standard Huffman and quantisation tables,
  `extend_test`/`extend_offset`, `jpeg_std_message_table`, the pool slops), `jpeg_natural_order`, 11 float constants,
  3 strings, the CRT's `__iob`, `_getenv`, `_sprintf` and `_sscanf`, and `CMemoryMgr`'s `Malloc` and `Free`.

**Learned:**

- The game's `jpeg.cpp` and IDA's names disagree on what the library is: IDA's FLIRT names are D3DX's
  (`?jpeg_start_compress@D3DX@@YGX...`, `__stdcall`), but the code is cdecl and `jpeg.cpp` calls C++ names without the
  namespace. The compiled objects export those, which `config/aliases/Game/jpeg/jpeg.csv` already maps to the asm
  labels, and ld takes both, as with lib2's `_NewHandle`.
- An asm label can sit inside the object's symbol: `jpeg_natural_order` is `unk_86b818`, but `encode_one_block` reads it
  as `unk_86b81c` (+4) and `unk_86b918` (+100), and `output_message`'s `stderr` is `unk_8e2c70`, `__iob` + 0x40. The
  reference has to be the label at the symbol's own address, found by taking the code's addend off.
- The rows were made by a scan in this run's scratch folder (`gen.py`): each compiled function is looked for among
  libjpeg's rows with relocations masked, preferring a row of its own name, and each relocation's label is read from
  the asm object's relocation at the same offset.

**Next:** nothing of libjpeg is left. libpng and zlib (lib3) and the C runtime (lib5) are in progress, then D3DX.
