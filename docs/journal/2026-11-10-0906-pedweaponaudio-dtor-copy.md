# 2026-11-10: CAEPedWeaponAudioEntity's destructor, Ped.cpp's copy

**Done:** 1 inline copies on #126's list match, compiled from files that already emit them, with no source change:

- 5de9e0: `??1CAEPedWeaponAudioEntity@@QAE@XZ`, from Ped.cpp

**How they were found:** alias rows whose label is a function still in asm, for a symbol the same file's object
already defines (`llvm-nm --defined-only build/src/*.obj`), each then compared with `try-func.py`.

