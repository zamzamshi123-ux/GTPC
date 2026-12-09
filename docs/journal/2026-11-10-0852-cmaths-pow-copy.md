# 2026-11-10: CMaths::Pow, Init_overlay.cpp's copy

**Done:** 1 inline copies on #29's list match, compiled from files that already emit them, with no source change:

- 470000: `?Pow@CMaths@@SAMMM@Z`, from Init_overlay.cpp

**How they were found:** alias rows whose label is a function still in asm, for a symbol the same file's object
already defines (`llvm-nm --defined-only build/src/*.obj`), each then compared with `try-func.py`.

