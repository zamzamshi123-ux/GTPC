# The user track player

## Done

- `src/Game/Audio/UserTracks.cpp` is the PC's user track player (#136), `CUserTracksStuff` (b6b970), written from the
  asm, as Android doesn't have it. It scans My Documents' "User Tracks" (and the shortcuts in it) on a thread, writes
  the paths to `sa-ufiles.dat` and a `tUserTrackInfo` for each (offset, length, type) to `sa-utrax.dat`, and makes a
  decoder for a track by its extension's type: Ogg Vorbis, WAV, Windows Media, or QuickTime.
- 18 functions match: the constructor and destructor, the scan state's setter, the shutdown (`Func4f2fb0`),
  `readSaUtraxDat`, the path lookup (4f3050), `RetrievePathFromShortcutFile` (`IShellLinkA`/`IPersistFile`),
  `getAudioFileTypeByName`, the next-track pick (4f3250), the `.lnk` check, the scan's cancel, the play mode's getter
  and setter, `InitializeUtrax`, the decoder factory (4f35f0), `writeUtraxThread`, `startUtraxThread`, and
  `CFileMgr::GetDirName` (4f2f70, Android's `GetCurrentDirectory`).
- `writeSaUtraxDat`, the folder walk, is a draft 9 bytes off, all in the shortcut part.
- The asm's `riid` and `rclsid` are `IID_IShellLinkA` and `CLSID_ShellLink` now, and `writeSaUtraxDat` has a second
  label with its class in it, for the name check
  ([a label that disagrees with the real name](../decompiling.md#the-build-the-tools-and-the-toolchain-tools)).

## Learned

- `InitializeUtrax` returns `true` (`mov al, 1`), and the decoder factory's track is an `int` (`test esi, esi / jl`). The
  other files' declarations (`void`, `unsigned int`) keep their alias rows, which go to the same labels.
- The decoder factory saves `ebx` and `edi` alone before its first check only with that check on its own and the
  other three together; and the QuickTime case is an `if`/`else` around the rest with one `return pDecoder`.
- `startUtraxThread` wants a `bFinished` local set in the switch: with `return true` in the cases, the `xor al, al` in
  front of the switch goes.
- `getAudioFileTypeByName`'s loop counter is unsigned (`jb`).
- A new inline getter in `FileMgr.h` didn't move anything else, unlike a new `CVector` member
  ([a new member in a shared class moves another file's registers](../decompiling.md#classes-vtables-and-exception-handling-classes)).
  Check with `build.py` either way.

## Left

- `writeSaUtraxDat`'s shortcut part: a shortcut to a folder adds its count in `edx` where the original has `ecx`, and
  a shortcut to a track stores `*pOffset` before the count.
- The std copies in the unit (`vector` and `basic_string` members, 4f2ee0-4f2f50, 4f3360-4f3b70, 4f4030-4f4620),
  which other files' code may emit already.
