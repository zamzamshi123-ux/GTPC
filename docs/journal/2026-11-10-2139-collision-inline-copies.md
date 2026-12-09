# 2026-11-10: Collision.cpp's inline copies before CCollision::Update

**Done:** nine `sub_` copies at 411b00 to 411cf0 (#16), accepted from `src/Game/Collision/Collision.cpp`:
`CCollisionData::GetSphere`, `GetNoOfColModelSections`, `GetColModelSection`, `CColPoint::SetNormal(const CVector &)`,
`SetDataA`, `SetDataB`, `CColCacheEntry::AddNewTri`, `AddNewSph` and `AddNewBox`.

**How they were tied:** nothing calls them, as every call inlined. They're in the run of copies right before
`CCollision::Update` (411e20), Collision.cpp's first function, Android's `Collision.cpp` calls each of them, and each is
the copy our Collision.obj emits under that name, byte for byte with relocations masked, with no other compiled function
giving the same bytes.
