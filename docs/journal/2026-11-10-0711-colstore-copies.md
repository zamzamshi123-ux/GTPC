# 2026-11-10: three inline copies other compiled files emit

**Done:** 3 inline copies on #5's list match, compiled from files that already emit them, with no source change:

- 404200: `??YCRect@@QAEAAV0@ABV0@@Z`, from IplStore.cpp
- 4042d0: `?DoesIntersect@CRect@@QBE_NABVCVector2D@@M@Z`, from IplStore.cpp
- 411590: `?DecompressTranslationVector@@YAXAAVCVector@@ABUCompressedVector@@@Z`, from glass.cpp

**How they were found:** alias rows whose label is a function still in asm, for a symbol the same file's object
already defines (`llvm-nm --defined-only build/src/*.obj`), each then compared with `try-func.py`.

**Left:** 404350 (CVector's default constructor): lights.cpp already places its copy of that symbol at 735fc0, so a second can't link (ld reports a multiple definition).
