# 2026-11-10: CTaskSimpleHitFromBehind and CTaskSimpleHitWall

**Done:** both tasks' constructors, `Clone`, `IsInterruptable`, destructors and `??_G` (652ee0 to 653030, 655db0 to 655e00),
from TaskCollisionResponse.cpp, where the two classes are declared, and the deleting destructors of `CTaskComplexBeStill`
(5f66e0, PedGroup.cpp) and `CTaskSimpleStandStill` (637480, TaskBasic.cpp), copies those files already emit.

**Learned:** their vtables have a tenth slot after `SetPedPosition`, `xor al, al; ret 4`, which is Android's
`IsInterruptable(const CPed *) const { return false; }` (its vtable 11, as Android has two destructors and `Serialize` ahead
of it). `Clone` was declared and never defined; with Android's inline body both compile to the asm's bytes.
