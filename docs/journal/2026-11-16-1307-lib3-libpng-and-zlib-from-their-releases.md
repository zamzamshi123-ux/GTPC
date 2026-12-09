# 2026-11-16: lib3, libpng and zlib compiled from their original releases (#2745)

**Done:** 332 of `Libraries/libpng and zlib`'s 341 functions (7cfe00-7eb5c0) left asm/. They're compiled from zlib
1.1.3's and libpng 1.0.12's original release archives at each link, not linked from RenderWare's rtpng.lib (the user's
decision).

- **Sources.** `deps/zlib-1.1.3/zlib-1.1.3.tar.gz` comes from https://zlib.net/fossils/zlib-1.1.3.tar.gz (sha256
  `cae5847bc0e1cf113d3f70d037400da3e47c2e2b7b1c96b0b08447a5fbb906f4`, md5 `ada18615d2a66dee4d6f5ff916ecd4c6`).
  `deps/libpng-1.0.12/libpng-1.0.12.tar.gz` comes from SourceForge's libpng10/older-releases/1.0.12 (sha256
  `e2ba46d58e7a1a7034d01a27da8ac1d189ae3fb233dbf06f0cf00e4d5d33645f`). Its md5, `3329b745968e41f6f9e55a4d04a4964c`, is
  the one SourceForge publishes. zlib.net publishes no checksum for the fossil. fetch-deps.sh downloads both,
  extract-deps.sh checks them and package-deps.py packs them.
- **Compiler and flags.** RenderWare's own compiler, VC6 SP5 with the Processor Pack (deps/vc6), at `/O2 /Gy /G5 /Ob2`.
  rtpng.lib's members are stamped with the same compiler (`@comp.id` 48 build 9044). libpng also needs
  `PNG_USER_MEM_SUPPORTED`, `PNG_NO_STDIO`, `PNG_NO_PROGRESSIVE_READ` and `PNG_NO_WRITE_tIME`. zlib needs no defines.
  Without `/Ob2`, 91 sections differ, and with `/G6` 249 do. `/GX` and `/MT` change nothing.
- **Build.** They're built by lib4's `tools/libsource.py` (#2838), the same path as libjpeg's, merged into one. On
  top of that, `config/libraries.csv` has a `toolchain` column next to `flags`: `vc7` for libjpeg (cl 13) and `vc6`
  for libpng and zlib. A flag `{zlib}` in libpng's row puts zlib's headers next to libpng's files. The members are
  the objects (`png.obj` of `png.c`), readied as qtmlClient.lib's are.
- **Rows.** `config/libraries/libpng.csv` (273 sections) and `zlib.csv` (54) come from the same member-order scan
  lib2 used. Their references (255 and 46 rows) point libpng's chunk names, strings, tables and `__real@` constants at the
  asm's labels. They also point the calls to the 9 functions still in asm at their `sub_` labels. zlib's
  `z_errmsg` (8e0e40) had no label of its own, since it sits between `aDecompressio_0` and `unk_8e0e48`, so it got one in
  `asm/data/008dcf10_unk_8dcf10.asm`.

**Learned:**

- 9 functions stay in asm: `png_set_filter_heuristics` (7d0df0), `png_set_cHRM` (7d1870), `png_set_gAMA` (7d1be0),
  `png_set_sRGB_gAMA_and_cHRM` (7d2220), `png_set_rgb_to_gray` (7d6030), `png_init_read_transformations` (7d61a0),
  `png_build_gamma_table` (7da080), `png_write_gAMA` (7db190) and `png_write_cHRM` (7dbcb0). RenderWare's copy of libpng
  converts every `double` cast to an int with rwplcore.h's `int32fromreal`, so no flag of the release's source gives their
  bytes ([symptom](../symptoms/2026-11-16-1307-renderware-s-libpng-converts-floats-with-int32fromreal.md)).
- The linker kept the members' sections in their order and dropped the unused ones. compress.c, gzio.c, uncompr.c,
  pngpread.c, pngvcrd.c and pnggccrd.c have nothing in the exe.
- In ld's map, a COFF name shows without its leading underscore. So the CRT's `_free`, `_malloc`, `_calloc`, `_strtod`,
  `_longjmp` and `__setjmp3` resolve to the asm by their own names, and need no reference rows.

**Decided:** there's no asm fallback, as for QuickTime. A missing or different archive stops the build and names the file.

**Next:** the 9 functions could only be linked from source if a patched libpng were accepted, which isn't the original
release. They stay in asm unless the user decides otherwise.
