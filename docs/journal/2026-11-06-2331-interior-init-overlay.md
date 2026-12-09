# 2026-11-06: InteriorInit_overlay from source

**Done:** `FurnitureManager_c::LoadFurniture`, `FurnitureManager_c::Init` and `InteriorManager_c::Init` match (#216), as
Android's source stands. `InteriorManager.h` is Android's, and its offsets agree with `InteriorManager_c::Init`.

**Learned:** `FurnitureManager_c::GetGroupId` and `GetSubGroupId` (`sub_5bfb40`, `sub_5bfbf0`) are called from here but aren't in
this chunk, so they stay in asm. `sub_5910e0` and `sub_5c0230` are `AddSubGroup` and `AddFurniture` by their arguments.
