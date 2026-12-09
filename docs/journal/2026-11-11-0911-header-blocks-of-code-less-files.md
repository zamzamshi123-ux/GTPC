# Header-constant blocks of code-less files, and accident.cpp's

## Done

- New units with no code, only the includes whose constants the original works out at startup:
  `src/Game/Control/scriptdebug.cpp` (`84b0e0`), `src/Game/Control/stunts.cpp` (`84b370`), `src/Game/Text/pager.cpp`
  (`853380`) and `src/Game/Peds/PedRoutes.cpp` (`851500`-`8515a0`). Each sits between its neighbours' blocks where
  Android's file order has a file with no surviving code, and has nothing in `.rdata` but its constants.
- `84ea60`-`84eb00` recorded under accident.cpp, which now includes handlingMgr.h.

## Learned

- [symptom](../symptoms/2026-11-11-0911-a-block-between-two-files-is-a-code-less-file-in-androids-order.md): Android's
  file order names a block's file when only one file sits between its neighbours there, and Android's include graph
  is a fair guide to which files have a block at all.

## Left

- `84d9f0` (Debug.cpp or Directory.cpp: neither reaches Camera.h in Android), `854aa0`, `84f9a0`, `852440`,
  `8544d0` (two or more files fit each, or none), and `84cb50`/`84cd40`, between audio files, which are claimed.
