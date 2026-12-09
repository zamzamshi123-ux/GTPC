# 2026-11-10: CWeaponInfo::GetCrouchReloadAnim, Weapon.cpp's copy

**Done:** 1 inline copies on #263's list match, compiled from files that already emit them, with no source change:

- 685700: `?GetCrouchReloadAnim@CWeaponInfo@@QAE?AW4AnimationId@@XZ`, from Weapon.cpp

**How they were found:** alias rows whose label is a function still in asm, for a symbol the same file's object
already defines (`llvm-nm --defined-only build/src/*.obj`), each then compared with `try-func.py`.

