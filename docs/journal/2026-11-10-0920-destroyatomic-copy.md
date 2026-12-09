# 2026-11-10: DESTROYATOMIC, 2dEffect.cpp's copy

**Done:** 1 inline copies on #92's list match, compiled from files that already emit them, with no source change:

- 4c54e0: `?DESTROYATOMIC@@YAXPAURpAtomic@@@Z`, from 2dEffect.cpp

**How they were found:** alias rows whose label is a function still in asm, for a symbol the same file's object
already defines (`llvm-nm --defined-only build/src/*.obj`), each then compared with `try-func.py`.

