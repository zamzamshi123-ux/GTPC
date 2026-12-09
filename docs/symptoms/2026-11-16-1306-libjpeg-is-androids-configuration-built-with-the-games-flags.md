# libjpeg is Android's configuration of IJG 6b, built as C++ with the game's own flags

Family: tools

**Symptom:** IJG 6b's sources built with jconfig.vc and stock jmorecfg.h give 186 of the exe's 242 libjpeg functions:
the progressive, multi-scan, quantiser, merged-upsampler and integer-DCT code is there and the exe has none of it, and
`jpeg_std_error` differs at +3b (`last_jpeg_message`). With gtasa-android's configuration (its jconfig.h and its three
diffs) at `/O2 /Gy /MT`, 236 match. `jpeg_make_c_derived_tbl`, `jpeg_make_d_derived_tbl` and `encode_one_block` read
`char huffsize[257]` and the like with `movsx` where the exe has `movzx`, and `jpeg_get_small`/`jpeg_get_large` push a
second argument, 0, to `CMemoryMgr::Malloc`.

**Try:** the game's own flags, `/O2 /Gy /GX /MT /J`, with `/TP` (C++: `jpeg.cpp` calls
`?jpeg_CreateCompress@@YAXPAUjpeg_compress_struct@@HI@Z`, and `jmemnobs.c` calls a class's static), and Android's
`jmemnobs.c` change with PC's two-argument `Malloc(size_t, unsigned int)`. All 242 then match byte for byte, relocations
masked, and the build links them (config/libraries.csv's libjpeg row, `tools/libsource.py`). `/J` is the game's
`char`-is-unsigned flag (build.py's `GAME_FLAGS`), so libjpeg was built with the game, not as a library of its
own.
