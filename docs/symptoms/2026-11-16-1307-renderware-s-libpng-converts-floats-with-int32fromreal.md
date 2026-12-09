# RenderWare's libpng converts floats to int with rwplcore.h's int32fromreal

Family: tools

**Symptom:** libpng 1.0.12 built from its release with RenderWare's compiler and flags (VC6 SP5 + Processor Pack,
`/O2 /Gy /G5 /Ob2`) matches the exe in 327 of the 336 sections it links. The 9 that don't are each function that casts a
`double` to an integer: `png_set_gAMA` (7d1be0), `png_set_cHRM`, `png_set_sRGB_gAMA_and_cHRM`,
`png_set_filter_heuristics`, `png_set_rgb_to_gray`, `png_init_read_transformations`, `png_build_gamma_table`,
`png_write_gAMA` and `png_write_cHRM`. Where cl gives `call __ftol`, the exe stores the value as a float (`fstp dword
[esp]`), loads it again, and does `fnstcw`, `mov ax, ...; or ah, 0Ch`, `fldcw`, `fistp`, `fldcw`. That's
rwplcore.h's `int32fromreal(RwReal)` (`RwInt32FromRealMacro`), its `_asm` block line for line. RenderWare 3.6's rtpng.lib has
the same code, so RenderWare changed the casts in its own copy of libpng's source. `/Op`, `/QIfist` and both don't make it.

**Try:** nothing in the flags. The release has `(int)` casts there, so those functions stay in asm. To tell the two
apart in a library function, look for the `or ah, 0Ch` / `fldcw` pair around a `fistp` where cl would call `__ftol`.
Also, when you take a reference's label from ld's map, remember that the map shows a COFF name without its leading underscore.
`_free` is listed as `free`, so a symbol that's already the asm's own name (`_free`, `__setjmp3`) needs no reference row.
Pointing it at the map's spelling leaves it undefined.

**Since (lib7):** it's a patch now, `config/libraries/libpng/`. Its header gives the conversion as
`#define int32fromreal(x) int32fromfloat((float)(x))`, around an `__inline` `int32fromfloat(float)` holding the `__asm`. The
`(float)` has to be written at the call. As the parameter's own conversion, 5 of the 9 match, but `png_set_cHRM` (7d1870,
its last result loaded after `info_ptr->valid` instead of before), `png_write_cHRM` (the next value's `fstp dword` after
`png_save_uint_32`'s byte stores instead of before), `png_build_gamma_table` and `png_init_read_transformations` (an
`fstp dword` after pow's `add esp, 10h` instead of before) are off by one instruction. The header also needs
`#pragma function(pow)`, as rwplcore.h has: without it pow is the `__CIpow` intrinsic, and the two gamma functions come
out 112 and 160 bytes short.
