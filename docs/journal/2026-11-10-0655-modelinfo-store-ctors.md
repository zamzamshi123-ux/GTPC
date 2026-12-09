# 2026-11-10: five CStore constructors ModelInfo.cpp emits

**Done:** 5 inline copies on #2's list match, compiled from files that already emit them, with no source change:

- 4c5ef0: `??0?$CStore@VCClumpModelInfo@@$0FM@@@QAE@XZ`, from ModelInfo.cpp
- 4c5d70: `??0?$CStore@VCLodAtomicModelInfo@@$00@@QAE@XZ`, from ModelInfo.cpp
- 4c67d0: `??0?$CStore@VCPedModelInfo@@$0BBG@@@QAE@XZ`, from ModelInfo.cpp
- 4c5f50: `??0?$CStore@VCVehicleModelInfo@@$0NE@@@QAE@XZ`, from ModelInfo.cpp
- 4c5e90: `??0?$CStore@VCWeaponModelInfo@@$0DD@@@QAE@XZ`, from ModelInfo.cpp

**How they were found:** alias rows whose label is a function still in asm, for a symbol the same file's object
already defines (`llvm-nm --defined-only build/src/*.obj`), each then compared with `try-func.py`.

