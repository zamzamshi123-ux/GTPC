# 2026-11-07: FileLoader_overlay.cpp (#152)

**Done:** 47 of the chunk's 64 functions match and one is a draft. The 5b3660-5b9390 range is its own unit, as Android
has `FileLoader_overlay.cpp` beside `FileLoader.cpp`: it's `src/Game/Core/FileLoader_overlay.cpp`. The four functions in
536f80-538090 (both `LoadLine`s, `LoadAtomicFile2Return` and `LoadObjectInstance(CFileObjectInstance *, const char *)`)
are FileLoader.cpp's, and went there. `LinkLods` is Android's static `AddBuildingInstancesToWorld` (`LoadScene` is its
only caller, as in Android), and 410800 (`CollisionFilePool__atIndex`) is `CColStore::GetBoundingBox`: both labels were
renamed to their Itanium names.

**Learned:** PC's overlay differs from Android's in places: the path node loaders call PC-only `CPathFind` nullsubs
with other arguments, `CVehicleModelInfo::SetupCommonData` keeps the vehicle TXD in a global and has no remap loop, and
`LoadObjectInstance` has no fixups for single instances. Character tests in the parsers compare unsigned (#900).
`LoadCollisionFile(const char *, uint8)` keeps Android's bug of a new `CColModel` in an inner variable, so the outer one
keeps its last value.

**Decided:** `LoadPedObject` reads `CAnimManager::ms_numAnimAssocDefinitions` as `animationStyleCount`, the label's
name, as `Init_overlay.cpp` does, rather than renaming a label four other files and two alias files use.
`LoadObjectTypes` stays a draft: only the block layout differs. The `CVehicleModelInfo` functions wait for PR
`chunk-96-vehmodelinfo`, which rewrites `VehicleModelInfo.h`.

**Next:** the path node loaders (their `CPathFind` signatures from the pushes), `LoadVehicleObject`, `Load2dEffect`,
`MatchAllModelStrings`, `CStreaming::LoadCdDirectory(const char *, int32)` and `Init2`, `LoadLevel`, the
`CVehicleModelInfo` functions once #96's header lands, and `sub_5B6DC0` (a 64-byte `CStore` item add, likely
`Load2dEffect`'s). `dummy_5B9330` and `sub_5b9340` are AudioEngineInit_overlay.cpp's inlines (`CAESoundManager::Initialise`
is their caller); `CPool_CVehicleStruct__constructor` comes with `SetupCommonData`.
