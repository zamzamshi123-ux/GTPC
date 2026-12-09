# 2026-11-10: four inline copies other compiled files emit

**Done:** 4 inline copies on #219's list match, compiled from files that already emit them, with no source change:

- 5d28b0: `??1CPedSaveStructure@@QAE@XZ`, from savegame_overlay.cpp
- 5d28f0: `??1CVehicleSaveStructure@@QAE@XZ`, from savegame_overlay.cpp
- 6374c0: `??_GCTaskSimpleSetKindaStayInSamePlace@@UAEPAXI@Z`, from TaskBasic.cpp
- 6374a0: `??_GCTaskSimpleSetStayInSamePlace@@UAEPAXI@Z`, from TaskBasic.cpp

**How they were found:** alias rows whose label is a function still in asm, for a symbol the same file's object
already defines (`llvm-nm --defined-only build/src/*.obj`), each then compared with `try-func.py`.

