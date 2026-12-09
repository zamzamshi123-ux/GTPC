# WeaponModelInfo

Issue #93. `CWeaponModelInfo::Init` and `SetClump` match, from Android's source with the header declared (0x28 bytes).

Left in asm: its constructor, `GetModelType` and both destructors. They're inline and nothing in this file uses them, so they
aren't emitted here, and the vtable isn't either. They belong with whatever constructs the class (CModelInfo's weapon store).
The rest of the chunk is D3D9 raster code from RenderWare and unnamed functions after it, which go to other chunks.
