# 2026-11-30: Linux port, phase 6: the data folder and the XDG user folder (lx6, #4463)

**Done:**

- `port/linux/platform/paths.cpp`: the data folder is `--data <folder>` (or `--data=`), else `$GTASA_DATA`, else the
  working directory. `main` changes to it first and stops with a message if it has no `models/gta3.img` and
  `data/gta.dat`. The user folder (`$GTASA_USER_DIR`, else `$XDG_DATA_HOME/gtasa-pc`, else `~/.local/share/gtasa-pc`)
  moved here from settings.cpp. A relative `$XDG_DATA_HOME` is now ignored, as the XDG spec says, a relative
  `$GTASA_USER_DIR` is taken from the starting folder, and an unset `$HOME` falls back to the password database.
- Long paths: a folder longer than 64 bytes reaches the game as `/proc/self/fd/<n>`, because the game's buffers are
  short (`CFileMgr`'s 128-byte root and folder, the 100-byte save name in `CGenericGameStorage::ms_LoadFileName`). The
  compat header's `getcwd` does this for the data folder and `InitUserDirectories` for the user folder.
- `windows.h` (port): winnt.h's `LANG_*` codes. Main's #4535 made `CMenuManager`'s constructor say `LANG_ENGLISH`, which
  stopped the port's build at Frontend.cpp.
- docs/linux-port.md: a Folders section, the platform layer's table, how to run with `--data`, and phase 6 marked
  done.

**Verified** (port only: nothing in `src/` changed; the matching gates pass as before):

- The port builds, 426/426 units, and links (the scratchpad toolchain file phase 1 used: no multilib compiler on this
  machine, nothing downloaded).
- Headless run from an empty folder with `--data` pointing at a 224-byte path, with spaces, to a symlink farm of the
  game's folder whose entries are in other case (`DATA`, `Models`, `Audio`, `Stream.INI` ...). The user folder was a
  long `$HOME/.local/share/gtasa-pc`. It loaded everything, reached `GS_PLAYING_GAME` (`GTASA_PORT_PLAY`), ran 3,000
  frames and exited 0. It wrote only `Gallery/` and `User Tracks/` in the user folder, and nothing in the starting
  folder or the game's folder.
- A unit check, linked against the platform objects, does what the game does: CFileMgr's root, `SetDir`, `CreateFileA`
  of the audio config, `gta_sa.set` and a gallery file after `SetDirMyDocuments`, and a save written, read back
  through a 100-byte name, and deleted. It passes with a long data folder, a long `$GTASA_USER_DIR`, `$GTASA_DATA`,
  the working directory, `$XDG_DATA_HOME`, and a relative `$XDG_DATA_HOME` (ignored). A non-game folder and a missing
  `--data` folder stop with their messages.

**Left:** the user tracks themselves, phase 3 (`AEUserRadioTrackManager` scans `User Tracks/` and writes
`sa-ufiles.dat`/`sa-utrax.dat` in the user folder, as on Windows). A save can't be made from the headless build: no
menu input yet (phase 4), so saving is only covered by the unit check.
