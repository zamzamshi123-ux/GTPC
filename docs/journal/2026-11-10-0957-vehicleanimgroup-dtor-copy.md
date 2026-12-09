# 2026-11-10: CVehicleAnimGroup's destructor, VehicleAnimGroupData.cpp's copy

**Done:** 1 inline copies on #214's list match, compiled from files that already emit them, with no source change:

- 5b9e30: `??1CVehicleAnimGroup@@QAE@XZ`, from VehicleAnimGroupData.cpp

**How they were found:** alias rows whose label is a function still in asm, for a symbol the same file's object
already defines (`llvm-nm --defined-only build/src/*.obj`), each then compared with `try-func.py`.

