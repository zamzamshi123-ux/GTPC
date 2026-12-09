# 2026-11-10: CAnimNameDescriptor's destructor, TaskGoTo.cpp's copy

**Done:** 1 inline copies on #59's list match, compiled from files that already emit them, with no source change:

- 46a380: `??1CAnimNameDescriptor@@QAE@XZ`, from TaskGoTo.cpp

**How they were found:** alias rows whose label is a function still in asm, for a symbol the same file's object
already defines (`llvm-nm --defined-only build/src/*.obj`), each then compared with `try-func.py`.

