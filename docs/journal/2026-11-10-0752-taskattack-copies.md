# 2026-11-10: three inline copies TaskBasic.cpp emits

**Done:** 3 inline copies on #254's list match, compiled from files that already emit them, with no source change:

- 62ec40: `??0CScriptedBrainTaskStoreEntry@@QAE@XZ`, from TaskBasic.cpp
- 62ec50: `??1CScriptedBrainTaskStoreEntry@@QAE@XZ`, from TaskBasic.cpp
- 62ec30: `?GetTaskType@CTaskSimpleIKChain@@UBEHXZ`, from TaskBasic.cpp

**How they were found:** alias rows whose label is a function still in asm, for a symbol the same file's object
already defines (`llvm-nm --defined-only build/src/*.obj`), each then compared with `try-func.py`.

