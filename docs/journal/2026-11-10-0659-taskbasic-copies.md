# 2026-11-10: five inline copies other compiled files emit

**Done:** 5 inline copies on #239's list match, compiled from files that already emit them, with no source change:

- 5f6900: `??_GCTaskAllocatorKillThreatsBasicRandomGroup@@UAEPAXI@Z`, from PedGroup.cpp
- 5f68e0: `?Abort@CTaskAllocator@@UAEXXZ`, from PedGroup.cpp
- 5f68f0: `?GetType@CTaskAllocatorKillThreatsBasicRandomGroup@@UBEHXZ`, from PedGroup.cpp
- 63a040: `?From@CPointRoute@@QAEXABV1@@Z`, from TaskCar.cpp
- 639fc0: `?GetAnimGroup@CVehicleAnimGroupData@@SAHHH@Z`, from TaskCar.cpp

**How they were found:** alias rows whose label is a function still in asm, for a symbol the same file's object
already defines (`llvm-nm --defined-only build/src/*.obj`), each then compared with `try-func.py`.

**Left:** 5f6710 (CTaskComplexSequence::Clone): TaskBasic.cpp's copy differs from the original's.
