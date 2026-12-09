# 2026-11-16: lib7, RenderWare's float casts in libpng as a patch (#2745)

**Done:** the last 9 libpng 1.0.12 functions left asm/: `png_set_filter_heuristics` (7d0df0), `png_set_cHRM` (7d1870),
`png_set_gAMA` (7d1be0), `png_set_sRGB_gAMA_and_cHRM` (7d2220), `png_set_rgb_to_gray` (7d6030),
`png_init_read_transformations` (7d61a0), `png_build_gamma_table` (7da080), `png_write_gAMA` (7db190) and
`png_write_cHRM` (7dbcb0). All of libpng and zlib is now built from the release archives. None are left.

- **Patch.** `config/libraries/libpng/` now has a header of ours, `pngrwreal.h`, and five diffs, applied as libjpeg's
  are (libsource.py already does that for any library, so tools/ didn't change). `png.h.patch` includes the header after
  `pngconf.h`. `pngset.c`, `pngrtran.c`, `pngwrite.c` and `pngwutil.c` get `int32fromreal` put between each of the 9
  functions' casts of a double to an integer and its expression: `(png_fixed_point)int32fromreal(white_x*100000.+0.5)`.
  That's 45 lines. The casts stay as they were.
- **The header.** It's written from the exe's bytes. `int32fromreal(x)` is `int32fromfloat((float)(x))`, an `__inline`
  function whose `__asm` is the exe's `fnstcw`, `fld dword`, `mov ax`/`or ah, 0Ch`/`mov`, `fldcw`, `fistp dword`,
  `fldcw`. Alongside it is `#pragma function(pow)`, since the exe pushes pow's arguments and calls it, where `/O2` gives
  the `__CIpow` intrinsic.
- **Rows.** `config/libraries/libpng.csv` has the 9 new rows. 46 rows of pngwrite.obj, pngset.obj, pngrtran.obj and
  pngwutil.obj have new section numbers, since those objects' sections changed. In `libpng-references.csv`, 7 rows went
  (the calls to the 9 at their `sub_` labels) and 17 came in: their 5 warning strings, 11 `__real@` constants and
  pngrtran's static `png_gamma_shift` (unk_8dfaa4). Each was read from the old asm object's relocation at the same
  offset.

**Learned:**

- Converting to float inside the function, with a `float` parameter taking the double, is not enough. It matches
  `png_set_gAMA`, `png_set_rgb_to_gray`, `png_set_filter_heuristics`, `png_set_sRGB_gAMA_and_cHRM` and `png_write_gAMA`.
  But `png_set_cHRM`, `png_write_cHRM`, `png_build_gamma_table` and `png_init_read_transformations` then have a load or
  a store scheduled one instruction off. The `(float)` has to be written at the call, as rwplcore.h's
  `RwFastRealToUInt32` puts `(RwReal)` around its argument. With it, all 9 match.
  With the parameter's conversion only, dropping the casts outside the call (`(png_fixed_point)`, `(png_uint_32)`) in
  the four functions changed none of their bytes, so the casts were kept
  ([symptom](../symptoms/2026-11-16-1307-renderware-s-libpng-converts-floats-with-int32fromreal.md)).
- Without the pow pragma, `png_build_gamma_table` and `png_init_read_transformations` come out 112 and 160 bytes short.
  rwplcore.h has the same `#pragma function` for `pow` and others. The game's libpng got it from RenderWare's header,
  not from a flag.

**Decided:** the patch keeps the release's casts and only adds a call, since that's the smallest edit that gives the
exe's bytes.

**Next:** nothing of libpng or zlib is left in asm.
