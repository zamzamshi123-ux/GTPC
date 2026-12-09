# 2026-11-10: CStreaming::SetMissionDoesntRequireScript, script12.cpp's copy

**Done:** 1 inline copies on #6's list match, compiled from files that already emit them, with no source change:

- 4700e0: `?SetMissionDoesntRequireScript@CStreaming@@SAXH@Z`, from script12.cpp

**How they were found:** alias rows whose label is a function still in asm, for a symbol the same file's object
already defines (`llvm-nm --defined-only build/src/*.obj`), each then compared with `try-func.py`.

