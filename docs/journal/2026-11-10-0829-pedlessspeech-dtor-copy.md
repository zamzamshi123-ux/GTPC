# 2026-11-10: CAEPedlessSpeechAudioEntity's destructor, AudioEngine.cpp's copy

**Done:** 1 inline copies on #121's list match, compiled from files that already emit them, with no source change:

- 506cc0: `??1CAEPedlessSpeechAudioEntity@@QAE@XZ`, from AudioEngine.cpp

**How they were found:** alias rows whose label is a function still in asm, for a symbol the same file's object
already defines (`llvm-nm --defined-only build/src/*.obj`), each then compared with `try-func.py`.

**Left:** 4dfb20 (CAEMP3BankLoader's destructor): AEAudioHardwarePC.cpp's copy differs from the original's.
