# 2026-11-10: CTaskComplexSeekEntity<XYOffset>::SetTargetRadius (sub_6955d0), TaskSeekEntity.cpp's copy

**Done:** 1 inline copies on #267's list match, compiled from files that already emit them, with no source change:

- 6955d0: `?SetTargetRadius@?$CTaskComplexSeekEntity@VCEntitySeekPosCalculatorXYOffset@@@@QAEXM@Z`, from TaskSeekEntity.cpp

**How they were found:** alias rows whose label is a function still in asm, for a symbol the same file's object
already defines (`llvm-nm --defined-only build/src/*.obj`), each then compared with `try-func.py`.

