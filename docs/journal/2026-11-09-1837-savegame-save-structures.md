# The save structures' Construct and Extract (#219)

a1_1 note: eight functions in `savegame_overlay.cpp`, from Android's source, with each structure's PC layout read off
the original.

## Done

- `CSimpleVariablesSaveStructure`, `CObjectSaveStructure`, `CVehicleSaveStructure` and `CPedSaveStructure`:
  `Construct` and `Extract` match. Their layouts are declared in `GenericGameStorage.h` and `SaveStructures.h`, and
  `PCSave.cpp`'s `unk11E` is now `m_SaveTime`.
- PC's structures are trimmed versions of Android's:
  - **Simple variables:** no menu preferences or CPIndex. It adds a SYSTEMTIME from `GetLocalTime` and the pad mode
    from `CPad::GetPad(0)`. The mission name is `TheText.Get` of the key, with an `MPACKID` case.
  - **Vehicle:** no health, lock state, physical flags or masses.
  - **Ped:** no heading or ped flags.
  - **Object:** no script brain. The entity flags are one dword, and Extract restores `ObjectCreatedBy` from the save
    instead of setting `MISSION_OBJECT`.
- FAKEMATCH #1319: `Extract` writes out `CCheat::ActivateCheat` twice, as #1279 does for `SetOrientation`.

## Learned

- A pointer field copied to a local and used twice can come out with the original's registers only when it's read
  again at each use (`docs/symptoms`).
- PC's objects and vehicles read the matrix through `m_pMat` with no allocation, and the object structure has four
  bytes after the compressed matrix that nothing writes (unconfirmed whether they're part of the matrix type).
- TheCamera is at b6f028: the saved zooms are `m_nCarZoom` and `m_nPedZoom`, and the camera position is
  `m_cameraMatrix`'s translation. FrontEndMenuManager is at ba6748, and its `m_field2c` is the saved waypoint blip.

## Next

- #219's `CTheScripts::Save`/`Load`, `CPlayerPed::Save`/`Load` and the task copies from 5f65a0 on aren't mine.
