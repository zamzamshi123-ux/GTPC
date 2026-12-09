# 2026-11-30: u_native and s_native, and the ids the game makes from addresses (#4421)

**Done:** dma.h has Android's `u_native` and `s_native` (its OSWrapper/arch64define.h): `uintptr_t`/`intptr_t` under
`GTA_PORT`, and macros for `UInt32`/`Int32` otherwise. The ids the game makes from an address (`(UInt32)this +
PCPointer` and the like) take them: CCoronas' `Identifier`, `RegisterCorona` and `UpdateCoronaCoors`; CShadows'
CStaticShadow `ID`, `StoreStaticShadow` and `RenderIndicatorShadow`; CRopes' `ID`, `RegisterRope`, `FindRope` and
`SetSpeedOfTopNode`; CMotionBlurStreaks' and C3dMarker's ids and C3dMarkers' `PlaceMarker`, `PlaceMarkerSet`,
`PlaceMarkerCone` and `AddMarker`; CTheScripts' `HighlightImportantArea` and `HighlightImportantAngledArea`; CWanted's
crime ids (`s_native`); CEntity's LOD index (`s_native`); CTaskComplexUseSwatRope's rope id (`s_native`). And the 140
casts that feed them in 33 files. These are Android's types (libGTASA's arm64 DWARF) except where PC's were signed: PC
keeps `Int32`'s signedness through `s_native`, so cl's decorated names don't change.

**Learned:** a macro costs cl 13 no symbol where a typedef costs one: il-dump.py's numbers for PedGroup.cpp are the same
with and without dma.h's addition, so the count-fragile functions don't move. `modern.py --x64`'s pointer-to-int casts
go from 226 to 86. Android keeps `UpdateCoronaCoors(UInt32 ID)` while the corona's `Identifier` is `u_native`, so on a
64-bit build an update would never find its corona; the port widens it too (no matching change: both are `UInt32` to
cl). script3.cpp's `UniqueID` stays `UInt32`, as Android's: a truncated id that every frame makes the same way.

**Next:** class B of #4421's inventory (pointers kept in 32-bit slots: CFileMgr's ids, RenderWare callback data,
VehicleModelInfo's stored materials).
