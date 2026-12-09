# 2026-11-10: CEntryExit::GetCentre, script12.cpp's copy

**Done:** 1 inline copies on #35's list match, compiled from files that already emit them, with no source change:

- 43e090: `?GetCentre@CEntryExit@@QAEXAAVCVector@@@Z`, from script12.cpp

**How they were found:** alias rows whose label is a function still in asm, for a symbol the same file's object
already defines (`llvm-nm --defined-only build/src/*.obj`), each then compared with `try-func.py`.

