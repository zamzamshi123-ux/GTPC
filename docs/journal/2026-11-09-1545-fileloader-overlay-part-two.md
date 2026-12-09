# 2026-11-09: FileLoader_overlay.cpp, part two (#152)

**Done:** `LoadLevel`, `Load2dEffect`, `LoadVehicleObject`, `LoadPedPathNode`, `LoadCarPathNode`, `LoadObjectTypes` (the
old draft), `CStreaming::Init2`, `CVehicleModelInfo::SetupCommonData`, `LoadVehicleUpgrades`, `LoadVehicleColours` and the
`CPool<CVehicleStructure>` constructor match. `CStreaming::LoadCdDirectory(const char *, int32)` is a draft: one block
(the unknown extension's `*pDot = '.'`) is laid out elsewhere. `MatchAllModelStrings` landed from #1226 while this was
open; the merge keeps that version.

**Learned:** PC's `LoadLevel` calls `CObjectData::Initialise` with Android's second, unused `bool` (now in its
signature), skips `MODELS\GTA_INT.IMG`, inlines `CStreaming::Init` into the IPL branch and calls `strncmp("SPLASH")`
for nothing. `SetupCommonData` looks the lights textures up in `vehicleTxd` (only when the slot isn't -1) and has no remap
list. `LoadCdDirectory` reads entries one at a time with `CFileMgr::Read` and looks DFFs up with
`CModelInfo::GetModelInfo`, where Android uses a malloc'd table and the model info accelerator; a new TXD slot also
calls `sub_4c9360`. The detached path node calls pass X/Y/Z through `int16`. Two label pairs were wrong:
`ms_numWheelUpgrades` and `ms_upgradeWheels` were swapped (by size, 8 and 120 bytes), and `CStreaming::ms_channel`'s
label sat on its first status field (8e4ae0) while the array's start was `_streamingRequestsList`.
`docs/symptoms/2026-11-09-1545-*` has the two compiler findings (a one-character initialiser, and a guarded tail after
a switch).

**Decided:** labels renamed to their Itanium names where the name check needed it (asm/bss, RequestModelStream's asm,
the streaming and VehicleModelInfo alias rows). The new `CVehicleModelInfo` setters are Android's inlines, appended to
the end of the class.

**Next:** `LoadCdDirectory`'s block layout. `sub_5B6DC0` and `sub_5B83A0` stay unreferenced inline copies, and
`dummy_5B9330`/`sub_5b9340` belong to AudioEngineInit_overlay.cpp.
