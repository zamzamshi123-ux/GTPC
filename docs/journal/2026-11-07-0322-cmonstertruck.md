# CMonsterTruck

#278: all 13 of CMonsterTruck's functions match. This branch carries the same CVehicle and CAutomobile as #281's, as neither can wait for the
other, so the two only differ by what this one adds.

`sub_6C8DF0` and `sub_6C8E00` stay in asm: nothing refers to them, and they read `[ecx + 0x40]` and `[ecx + 0x26]`, which says nothing about
their class. They may not belong to this file.

Android's source order mattered, for what a call leaves in `ecx`, so it's worth keeping to it even where the addresses say otherwise.
