# 2026-11-10: three inline copies other compiled files emit

**Done:** 3 inline copies on #253's list match, compiled from files that already emit them, with no source change:

- 61c150: `?GetAnimFireTime@CWeaponInfo@@QAEM_N@Z`, from TaskAttack.cpp
- 667690: `??8CPointRoute@@QBE_NABV0@@Z`, from TaskGoTo.cpp
- 667720: `?Reverse@CPointRoute@@QAEXXZ`, from TaskGoTo.cpp

**How they were found:** alias rows whose label is a function still in asm, for a symbol the same file's object
already defines (`llvm-nm --defined-only build/src/*.obj`), each then compared with `try-func.py`.

