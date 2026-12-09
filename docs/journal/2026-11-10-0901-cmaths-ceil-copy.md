# 2026-11-10: CMaths::Ceil, Object.cpp's copy

**Done:** 1 inline copies on #154's list match, compiled from files that already emit them, with no source change:

- 538ad0: `?Ceil@CMaths@@SAMM@Z`, from Object.cpp

**How they were found:** alias rows whose label is a function still in asm, for a symbol the same file's object
already defines (`llvm-nm --defined-only build/src/*.obj`), each then compared with `try-func.py`.

