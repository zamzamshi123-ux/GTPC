# 2026-11-10: three inline copies other compiled files emit

**Done:** 3 inline copies on #124's list match, compiled from files that already emit them, with no source change:

- 4e3340: `??1CAEPedSpeechSlot@@QAE@XZ`, from AEPedSpeechAudioEntity.cpp
- 4e3350: `?Initialise@CAEPedSpeechSlot@@QAEXXZ`, from AEPedSpeechAudioEntity.cpp
- 4e34c0: `??1CAEPedSpeechAudioEntity@@QAE@XZ`, from Ped.cpp

**How they were found:** alias rows whose label is a function still in asm, for a symbol the same file's object
already defines (`llvm-nm --defined-only build/src/*.obj`), each then compared with `try-func.py`.

