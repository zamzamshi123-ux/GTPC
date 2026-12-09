# 2026-11-10: cHandlingDataMgr::IsRearWheelDrive, Automobile.cpp's copy

**Done:** 1 inline copies on #271's list match, compiled from files that already emit them, with no source change:

- 6a04b0: `?IsRearWheelDrive@cHandlingDataMgr@@QAE_NE@Z`, from Automobile.cpp

**How they were found:** alias rows whose label is a function still in asm, for a symbol the same file's object
already defines (`llvm-nm --defined-only build/src/*.obj`), each then compared with `try-func.py`.

