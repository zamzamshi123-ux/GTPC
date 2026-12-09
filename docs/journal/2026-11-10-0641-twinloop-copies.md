# 2026-11-10: nine inline copies other compiled files emit

**Done:** 9 inline copies on #136's list match, compiled from files that already emit them, with no source change:

- 4f42a0: `??0length_error@std@@QAE@ABV01@@Z`, from PedAttractor.cpp
- 4f4230: `??0logic_error@std@@QAE@ABV01@@Z`, from PedAttractor.cpp
- 4f3ba0: `??1?$basic_string@DU?$char_traits@D@std@@V?$allocator@D@2@@std@@QAE@XZ`, from PedAttractor.cpp
- 4f4130: `??1length_error@std@@UAE@XZ`, from PedAttractor.cpp
- 4f4110: `??_Glength_error@std@@UAEPAXI@Z`, from PedAttractor.cpp
- 4f3f60: `?assign@?$basic_string@DU?$char_traits@D@std@@V?$allocator@D@2@@std@@QAEAAV12@PBDI@Z`, from PedAttractor.cpp
- 4f3d50: `?what@logic_error@std@@UBEPBDXZ`, from PedAttractor.cpp
- 4f4ca0: `?GetIsHandbrakeOn@CVehicle@@QBE_NXZ`, from Automobile.cpp
- 4f4ce0: `?IsAlarmActivated@CVehicle@@QBE_NXZ`, from Automobile.cpp

**How they were found:** alias rows whose label is a function still in asm, for a symbol the same file's object
already defines (`llvm-nm --defined-only build/src/*.obj`), each then compared with `try-func.py`.

