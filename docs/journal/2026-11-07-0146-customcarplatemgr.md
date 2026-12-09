# 2026-11-07: CCustomCarPlateMgr from source

**Done:** #292. All 16 functions of `CustomCarPlateMgr.cpp` match, from Android's source with the PC differences the asm
shows: `CreatePlateTexture` picks the region's design itself and makes a 24-bit raster (`0x604`), `drawPlateTextEE` has no
palette and doesn't set `rwRASTERDECALZ`, `getCharPXPY` returns the cell where Android returns byte offsets, `SetCurrentTxd`
takes one argument, and both material callbacks test the texture's name for NULL. `sub_6fd7c0` is `getCharPXPY` (a `static`
taking the letter in `al`, called only by `drawPlateTextEE` with Android's arguments) and `sub_6FDC00` is
`LoadPlatecharsetDat` (Android's body, never called here). `weather.h` from `main` has `WeatherRegion` and the region enum.

**Learned:** the bss labels were shifted by one: `_texPlatecharset` is `pCharsetTex`, `_texPlateback1` is `pPlatebackTexTab`,
and the label `_ZN18CCustomCarPlateMgr11pCharsetTexE` sat on `pPalette1555Tab`, as `Shutdown`'s loop ends there. They're
renamed in `asm/` to Android's mangled names, with the file's statics and the four callbacks and `renderLicenseplateText`,
which weren't Android's names. Three findings are in symptoms: the packed uint32, the switch without SF's case, and the
row copy through cursors.

**Decided:** the row cursors in `drawPlateTextEE` stay, marked in a comment: they may be what the original had, but they
aren't Android's.

**Next:** nothing left in this chunk.
