# 2026-11-10: two inline copies other compiled files emit

**Done:** 2 inline copies on #31's list match, compiled from files that already emit them, with no source change:

- 62f2d0: `?IsExtraSunny@@YA_NF@Z`, from TaskBasic.cpp
- 645700: `?SetTarget@CTaskSimpleGoTo@@QAEXABVCVector@@M_N@Z`, from TaskCarAccessories.cpp

**How they were found:** alias rows whose label is a function still in asm, for a symbol the same file's object
already defines (`llvm-nm --defined-only build/src/*.obj`), each then compared with `try-func.py`.

