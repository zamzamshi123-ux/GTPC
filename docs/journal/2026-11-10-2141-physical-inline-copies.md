# 2026-11-10: Physical.cpp's inline copies before CPhysical's constructor

**Done:** eleven `sub_` copies at 541ed0 to 542240 (#38), accepted from `src/Game/Core/Physical.cpp`:
`CColPoint::SetNormal(float, float, float)`, `CEntity::SetCollisionProcessed`, `SetHasContacted`, `SetIsStuck`,
`SetIsInSafePosition`, `CPhysical::SetHasHitWall`, `SetNeverGoStatic`, `FlushDamagedPieceRecord`, `CEntryInfoNode`'s
constructor, `CEntryInfoNode::Add` and `CTaskSimpleClimb::GetSkipLegCollision`.

**How they were tied:** nothing calls them, as every call inlined. They're in the run of copies right before
`CPhysical::CPhysical` (542260), Physical.cpp's first function, Android's `Physical.cpp` calls each of them, and each is
the copy our Physical.obj emits under that name, byte for byte with relocations masked, with no other compiled function
giving the same bytes.
