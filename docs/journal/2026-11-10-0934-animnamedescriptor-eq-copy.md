# 2026-11-10: CAnimNameDescriptor's operator==, TaskGoTo.cpp's copy

**Done:** 1 inline copies on #259's list match, compiled from files that already emit them, with no source change:

- 6673b0: `??8CAnimNameDescriptor@@QBE_NABV0@@Z`, from TaskGoTo.cpp

**How they were found:** alias rows whose label is a function still in asm, for a symbol the same file's object
already defines (`llvm-nm --defined-only build/src/*.obj`), each then compared with `try-func.py`.

**Left:** 667310 (CPathNode::GetCoors): TaskGoTo.cpp's copy differs from the original's.
