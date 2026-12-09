# 2026-11-06: GenericGameStorage from source

**Done:** 11 of the 14 functions under `Game/SaveLoad/GenericGameStorage.cpp` (#248) match, each at the first try with
Android's source: `GetSavedGameDateAndTime`, `CDate`'s constructor, `>`, `<`, `==` and `PopulateDateFields`, and
`CGenericGameStorage`'s `InitRadioStationPositionList`, `GetSavedRadioStationPosition`, `DoGameSpecificStuffBeforeSave`,
`InitNewSettingsAfterLoad` and `RestoreForStartLoad`. New partial headers: `SaveLoad/GenericGameStorage.h`,
`Core/Game.h`, `Core/ropes.h`, `Control/pickups.h`, `Control/gangwars.h` and `Control/gamelogic.h`. `CPlayerInfo` (0x190
bytes, `CWorld::Players[2]` reaching `ms_aSectors`) went into `player.h` with `pPed`, `TimeLastEaten` (0x144) and
`MaxHealth` (0x14f), `CWorld` got `Players` and `PlayerInFocus`, `CPed` `m_nHealth` at 0x540, `CPlayerPed`
`ResetSprintEnergy` and `SetWantedLevel`, and `Stats.h` Android's integer stat indices up to `TIMES_SAVED` (136). `Ped.h` and `player.h` are copied from #493
(`chunk-231-copped`), which has `m_nHealth` at 0x540 as well, so the two stay identical where they overlap.

**Learned:** PC's save slots are 8 rows of one-byte characters ([symptom](../decompiling.md#what-the-code-does-game)).
`DoGameSpecificStuffBeforeSave` differs from Android in one place: PC clamps the health it gives the player,
`MIN(CWorld::Players[0].MaxHealth, 200)`, where Android assigns `MaxHealth` as it is.

**Left in asm:** `Z23GetSavedGameDateAndTimei_0` (`618cf0`), an unreferenced second copy of `GetSavedGameDateAndTime` at the
head of the file: compiling Android's file emits nothing like it, so there's no name or class to give it. `sub_619010` (`mov
eax, ecx; mov [eax], 0`) and `sub_619020` (`&unk_c16ebc[i]`) sit after the file's last function with
`GetNameOfSavedGame_0` (`619030`, a copy of `5d0f40`) and then `PCSave.cpp`'s functions: they look like the inlines
`PCSave.cpp` uses (`sub_619010` has the shape of Android's inline `C_PcSave` constructor), and belong to it.

**Next:** `PCSave.cpp`, where the three placeholders before `C_PcSave::SetSaveDirectory` can be settled.
