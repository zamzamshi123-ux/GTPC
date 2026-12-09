# 2026-12-01: Linux port: the crash on "new game" from the pause menu, a read from a failed open (lx38, #4758)

Reported from playing the port (main at cba022b09, i386, GL ES 2): a save loaded, a few seconds played, Esc, "Start
new game", and SIGSEGV in game state 9 as the confirmation screen came up:

```
ReadFile +0x22                          port/linux/platform/win32.cpp (the shim: static_cast<FileHandle *>(file)->fd)
CAEDataStream::FillBuffer +0x4c
CAETrackLoader::ReadTrackHeader +0x168
CAEAudioHardware::GetBeatInfo +0x48
CAudioEngine::IsBeatInfoPresent +0x26   (the frame loop's, with the frame limiter off)
```

**Done**

- **Reproduced** on Xvfb in the bwrap sandbox, driven through the test pad file (`key`/`screenshot` lines): the user's
  save (copied) loaded from the main menu, 25 s in CJ's house, Esc, "Iniciar nueva partida", "Nueva partida". A
  scratch-only line in `ReadTrackHeader` named the open: track 154, pack 3, `AUDIO\STREAMS\AMBIENCE` (the house's
  ambience track, valid: 1922 tracks, 17 packs), failing with ENOENT. On main's code the run ends `signal 11 in game
  state 9` at the first failed open, as the user's did.
- **Why the open fails:** the new game screen runs `CMenuManager::ProcessMissionPackNewGame` (the `MPACK//MPACK<n>//`
  scan), which calls `CFileMgr::SetDirMyDocuments()` before each open and never `SetDir("")` after. The original does
  the same: 57d520's calls are 538860 (`SetDirMyDocuments`) and the file reads, never 5387d0 (`SetDir`). So the working
  directory stays in the user's folder until the game is started, and every relative open fails there:
  `ReadTrackHeader`'s `AUDIO\STREAMS\AMBIENCE` each frame (the frame loop's `IsBeatInfoPresent` while a stream track is
  active, frame limiter off) and the stream thread's opens too. Track ID and path are right: no port difference.
- **What PC does:** the same failed `CreateFileA` (relative to the same working directory), and `ReadTrackHeader`
  calls `FillBuffer` without testing `Initialise`'s result, so PC calls `ReadFile(INVALID_HANDLE_VALUE, ...)`. Windows
  fails it with `ERROR_INVALID_HANDLE` and zeroes the count; the header is left as `new` gave it, and `GetBeatInfo`
  reads it and deletes it. PC survives by that; the port's shim dereferenced the handle.
- **The shim (GTA_PORT, faithful emulation):** `ReadFile`, `WriteFile`, `SetFilePointer`, `GetFileSize`,
  `CloseHandle`, `FindNextFileA` and `FindClose` fail with `ERROR_INVALID_HANDLE` for `INVALID_HANDLE_VALUE`, NULL, a
  closed handle or another kind of handle (a pointer can't tell a closed handle, so live handles are kept in a set);
  `ReadFile`/`WriteFile` zero the count as Windows does; errno failures now set the last error. `GTASA_PORT_TRACE`
  logs each failed `CreateFileA` with its resolved path, as it does for `fopen`.
- **The fix (GTA_FIXES):** `ProcessMissionPackNewGame` sets the directory back with `CFileMgr::SetDir("")` after the
  scan. Nothing after it relies on the user's folder (`CheckMissionPackValidMenu` sets it itself). Listed in
  docs/decompiling.md's fixes table.
- **Test:** `port/linux/tests/win32_handles.cpp`, built with the port, run by `ctest --test-dir build/linux` and in
  the Linux CI job: every file call on a failed open's handle, NULL, a closed file, a semaphore and a closed search.
  main's `win32.cpp` crashes it (SIGSEGV), this passes.

**Verified** (same driven run each time):

| build | failed opens | end |
|---|---|---|
| main's code (trace only) | 1 | `signal 11 in game state 9` |
| the shim only (the fix not yet in) | 2,145 over ~50 s | no crash; "Sí" starts the new game, the intro plays |
| shim + GTA_FIXES | 0 | no crash, the new game starts |

**Learned**

- The port's test pad file drives the menus well enough for a reproduction: `key Return/Down/Escape`, then a
  `screenshot` to see where it is. Return during the title movie's end can carry into the main menu.
- **Not the clang Windows exe's spin** (OpenGL, the user's laptop: 100% CPU after "Start Game" from the main menu,
  the D3D9 builds fine), as far as the code shows: the mission pack scan's working directory is the same in every
  build, renderer aside, and from the main menu no stream track is active (`GetActiveTrackID` is -1), so
  `GetBeatInfo` returns before `ReadTrackHeader`; and a garbage header would make `GetBeatInfo`'s beat loop read past
  its 1000 beats, not spin. Not tested there.
