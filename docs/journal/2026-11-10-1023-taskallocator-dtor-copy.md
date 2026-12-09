# 2026-11-10: CTaskAllocatorKillThreatsBasicRandomGroup's destructor, PedGroup.cpp's copy

**Done:** 1 inline copies on #239's list match, compiled from files that already emit them, with no source change:

- 5f6920: `??1CTaskAllocatorKillThreatsBasicRandomGroup@@UAE@XZ`, from PedGroup.cpp

**How they were found:** alias rows whose label is a function still in asm, for a symbol the same file's object
already defines (`llvm-nm --defined-only build/src/*.obj`), each then compared with `try-func.py`.

