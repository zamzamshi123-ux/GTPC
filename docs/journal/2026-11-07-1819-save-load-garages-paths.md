# 2026-11-07: garage, path, vehicle and ped saves

**Done:** 12 of #219's released save functions match, from Android's `savegame_overlay.cpp`:
- `CSaveGarage::CopyGarageIntoSaveGarage` and `CopyGarageOutOfSaveGarage`
- `CGarages::Save`/`Load`
- `CPathFind::Save`/`Load`
- `CVehicle::Save`/`Load`
- `CAutomobile::Save`/`Load`
- `CPed::Save`/`Load`

**Headers:**
- `garages.h` gets Android's `CSaveGarage`.
- `pathfind.h` gets `CNodesSwitchedOnOrOff`, plus `CPathFind`'s `NumNodeSwitches` (0x3568) and `NodeSwitches`.
- `SaveStructures.h` gets a `CVehicleSaveStructure` (0x68 bytes, its `CMatrix` declared) and a `CPedSaveStructure`
  (0x18c bytes, its 13 `CWeapon`s at 0x14 declared).
- `CWeapon` declares its constructor and destructor (`441e00`, `4411a0`), which the ped structure's array needs.

**Learned:** PC's `CVehicle::Save` and `CPed::Save` set `SizeOfSaveStructure` before the structure's constructor
runs, so it's initialised where it's declared. Both save structures are smaller on PC than Android's field lists:
the vehicle's 0x68 bytes against Android's longer list, and the ped's weapons start at 0x14, not 0x1c.

**Next:** `CPlayerPed::Save`/`Load`. They inline `CPlayerPedDataSaveStructure`'s `Construct`/`Extract` (0x84 bytes,
no `m_fMultiplier`), so they need `CWanted`'s first fields and a complete `CPedClothesDesc`. `Save` also aligns its
frame to 8, which `Load` doesn't.
