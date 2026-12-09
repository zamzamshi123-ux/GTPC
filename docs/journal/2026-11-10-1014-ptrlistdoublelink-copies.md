# 2026-11-10: CPtrListDoubleLink's constructor and destructor, World.cpp's copies

**Done:** 2 inline copies on #173's list match, compiled from files that already emit them, with no source change:

- 563180: `??0CPtrListDoubleLink@@QAE@XZ`, from World.cpp
- 5630f0: `??1CPtrListDoubleLink@@QAE@XZ`, from World.cpp

**How they were found:** alias rows whose label is a function still in asm, for a symbol the same file's object
already defines (`llvm-nm --defined-only build/src/*.obj`), each then compared with `try-func.py`.

