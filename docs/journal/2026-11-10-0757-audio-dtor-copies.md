# 2026-11-10: two audio entities' destructors other compiled files emit

**Done:** 2 inline copies on #129's list match, compiled from files that already emit them, with no source change:

- 506c40: `??1CAEWeaponAudioEntity@@QAE@XZ`, from AEGlobalWeaponAudioEntity.cpp
- 506c30: `??1CAECollisionAudioEntity@@QAE@XZ`, from AudioEngine.cpp

**How they were found:** alias rows whose label is a function still in asm, for a symbol the same file's object
already defines (`llvm-nm --defined-only build/src/*.obj`), each then compared with `try-func.py`.

