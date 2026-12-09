# 2026-11-10: FileLoader_overlay's setter copies

**Done:** the nineteen `sub_` copies at 5b3240 to 5b35e0 (#213), accepted from `src/Game/Core/FileLoader_overlay.cpp`:
`CBaseModelInfo::SetDrawLast`, `SetDrawAdditive`, `SetDontWriteZBuffer`, `SetDontCastShadowsOn`, `SetIsBackFaceCulled`,
`CAtomicModelInfo::SetIsCodeGlass`, `SetIsArtistGlass`, `SetIsTag`, `SetIsGarageDoor`, `SetIsTree`, `SetIsPalmTree`,
`SetIsDisplayInWetOnly`, `SetDoesNotProvideCover`, `CTimeInfo::SetTimes`, `CVehicleModelInfo::SetGameName`, `SetWheels`,
`SetBikeVars`, `SetVehicleUpgrade` and `CPedModelInfo::SetRadioStations`.

**How they were tied:** nothing calls them, as every call inlined, so the name comes from where they are. They're the run of
copies right before `GetFilename` (5b3660), FileLoader_overlay's first function, which is where cl's linker put each file's
inline copies here; Android's `FileLoader_overlay.cpp` calls every one of them, in its model flag parsing, `LoadTimeObject`,
`LoadVehicleObject`, `LoadPedObject` and where it reads vehicle upgrades; and each is byte for byte, relocations masked, the copy our FileLoader_overlay.obj emits under that
name, with no other compiled function giving the same bytes.

**Left:** the other `sub_` copies in that run (5b32e0, 5b32f0, 5b33d0, 5b3440 to 5b3470, 5b34b0, 5b3500 to 5b3540, 5b3570 to
5b35d0, 5b3600 to 5b3650) aren't emitted by our FileLoader_overlay.obj yet, as the functions that use them are still in asm.
