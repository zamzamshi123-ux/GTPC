# 2026-11-10: logic_error's destructor and basic_string::erase, PedAttractor.cpp's copies

**Done:** 2 inline copies on #136's list match, compiled from files that already emit them, with no source change:

- 4f3d10: `??1logic_error@std@@UAE@XZ`, from PedAttractor.cpp
- 4f3db0: `?erase@?$basic_string@DU?$char_traits@D@std@@V?$allocator@D@2@@std@@QAEAAV12@II@Z`, from PedAttractor.cpp

**How they were found:** alias rows whose label is a function still in asm, for a symbol the same file's object
already defines (`llvm-nm --defined-only build/src/*.obj`), each then compared with `try-func.py`.

