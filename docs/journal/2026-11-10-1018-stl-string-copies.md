# 2026-11-10: three more inline copies PedAttractor.cpp emits

**Done:** 3 inline copies on #136's list match, compiled from files that already emit them, with no source change:

- 4f3d60: `??_Glogic_error@std@@UAEPAXI@Z`, from PedAttractor.cpp
- 4f3bd0: `?_Grow@?$basic_string@DU?$char_traits@D@std@@V?$allocator@D@2@@std@@AAE_NI_N@Z`, from PedAttractor.cpp
- 4f3e80: `?assign@?$basic_string@DU?$char_traits@D@std@@V?$allocator@D@2@@std@@QAEAAV12@ABV12@II@Z`, from PedAttractor.cpp

**How they were found:** alias rows whose label is a function still in asm, for a symbol the same file's object
already defines (`llvm-nm --defined-only build/src/*.obj`), each then compared with `try-func.py`.

