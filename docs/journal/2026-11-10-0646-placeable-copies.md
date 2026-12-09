# 2026-11-10: five inline copies other compiled files emit

**Done:** 5 inline copies on #16's list match, compiled from files that already emit them, with no source change:

- 4241c0: `?SetPosition@CPlaceable@@QAEXABVCVector@@@Z`, from AEGlobalWeaponAudioEntity.cpp
- 4119d0: `??K@YA?AVCVector@@ABV0@M@Z`, from Collision.cpp
- 411a00: `??YCVector@@QAEAAV0@ABV0@@Z`, from Camera.cpp
- 411a30: `??_0CVector@@QAEAAV0@M@Z`, from PedGeometryAnalyser.cpp
- 411ba0: `?GetNormal@CColPoint@@QAEAAVCVector@@XZ`, from Automobile.cpp

**How they were found:** alias rows whose label is a function still in asm, for a symbol the same file's object
already defines (`llvm-nm --defined-only build/src/*.obj`), each then compared with `try-func.py`.

