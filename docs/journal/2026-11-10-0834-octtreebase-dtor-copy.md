# 2026-11-10: COctTreeBase's destructor, ClothesBuilder.cpp's copy

**Done:** 1 inline copies on #208's list match, compiled from files that already emit them, with no source change:

- 5a4140: `??1COctTreeBase@@QAE@XZ`, from ClothesBuilder.cpp

**How they were found:** alias rows whose label is a function still in asm, for a symbol the same file's object
already defines (`llvm-nm --defined-only build/src/*.obj`), each then compared with `try-func.py`.

