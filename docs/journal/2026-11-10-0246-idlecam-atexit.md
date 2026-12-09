# gIdleCam's atexit function (#384, #383)

**Done:** Camera.cpp's `CIdleCam` gets an empty destructor, which Android's doesn't declare: PC's `gIdleCam` initialiser
(`84d720`) hands `atexit` a function, `8563d0`, that's an empty `ret`. With it, `_$Ed[?gIdleCam@@3VCIdleCam@@A]`
(`8563d0`, labelled `_ZN8CIdleCamD2Ev`) matches.

**Left:** the initialiser, `_$E[?gIdleCam@@3VCIdleCam@@A]` (`84d720`), compiles to the original's bytes, but
`try-func.py` refuses it with `+b: _$E25 went to ZN8CIdleCamD2Ev`: the reference to the atexit function is checked
against that label's name, which is a real-looking one rather than a placeholder like the other atexit functions'
(`unknown_libname_*`, `sub_*`). It stays in asm until the tool takes it; the label wasn't renamed to get round it.
