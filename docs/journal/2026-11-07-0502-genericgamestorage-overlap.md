# 2026-11-07: GenericGameStorage_overlap.cpp (#220)

**Done**: 16 of the file's functions match: `ReportError`, `OpenFileForReading`, `OpenFileForWriting`, `CloseFile`,
`MakeSaveNameSave` (a `static` taking its argument in `eax`, as cl makes it), `MakeValidSaveName`, `GetNameOfSavedGame`,
`GetCurrentVersionNumber`, `SaveWorkBuffer`, `LoadWorkBuffer`, `CheckDataNotCorrupt`, `SaveDataToWorkBuffer`,
`_LoadDataFromWorkBuffer`, `CheckSlotDataValid`, `GenericLoad`, and `sub_5D08A0`, this file's inline copy of
`C_PcSave::SetErrorCode` (filed under savegame_overlay.cpp). `DoGameSpecificStuffAfterSucessLoad` (618e90) matches in
GenericGameStorage.cpp, where Android has it and where its address is. `GenericSave` is a draft: one failure exit is merged
where the original keeps its own copy.

**Learned**: PC's save code is Android's without the endian buffer, the data fences, the cloud slots, the briefs and the
post effects block (28 blocks, not 29). The work buffer is 0xc800 bytes and a save is always padded to 0x31800 bytes, the
checksum in its last 4. PC's version check is gone: `GenericLoad` hashes the version string and throws the key away, and the
string is the build's `__DATE__` and `__TIME__` ("Apr 28 2005", "10:28:55"; FAKEMATCH #775). `CheckSlotDataValid` ignores
`DeleteRwObjects`. The asm's labels for `ms_FilePos`/`ms_WorkBufferPos`/`ms_WorkBufferSize` were rotated and those of
`JustLoadedDontFadeInYet`/`StillToFadeOut` swapped; Main.cpp's `DoFade` had followed the swapped pair.

**Decided**: the labels were renamed in `asm/` to what Android's code shows each global is, and `DoFade`'s two names were
swapped back to Android's (same bytes). `SaveDataToWorkBuffer` keeps the asm's name: PC's callers call it directly, where
Android's call a template wrapper of `_SaveDataToWorkBuffer`. `ms_WorkBuffer` is PC's `uint8 *` (Android's `_ms_WorkBuffer`
beside an `EndianBuffer`). `getEnexPool` (5d1b70) is left in asm: it's `CEntryExitManager::GetEntryExitPool`, an inline that
savegame_overlay.cpp uses, whose functions start right after it. `GetNameOfSavedGameEi_0` (619030) was already matched in
PCSave.cpp as `GetSlotFileNamePC`.

**Next**: `GenericSave`'s tail merge (its draft comment lists what was tried); `sub_5D08B0` (`mov eax, ecx; ret`) before
this file is nothing this file emits yet.
