# 2026-11-10: CAEFireAudioEntity's destructor (sub_4a9f60), fxSystem.cpp's copy

**Done:** 1 inline copies on #83's list match, compiled from files that already emit them, with no source change:

- 4a9f60: `??1CAEFireAudioEntity@@QAE@XZ`, from fxSystem.cpp

**How they were found:** alias rows whose label is a function still in asm, for a symbol the same file's object
already defines (`llvm-nm --defined-only build/src/*.obj`), each then compared with `try-func.py`.

