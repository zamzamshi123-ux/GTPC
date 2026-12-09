# 2026-11-18: hd36, `.rsrc` from a resource script (#2746)

**Done:** `.rsrc` is built from `src/Game/win/gta_sa.rc` instead of `asm/rsrc/00cb0000.asm`. The script has the device
selection dialog (104) that osw.cpp's `DialogFunc` runs, and the icon (group 100, icon 1). The icon is kept as text,
`gta_sa.ico` (a hex dump at first; the maintainer chose a real .ico file). `build.py` writes the `.ico` out next to a copy of the script, runs `rc.exe` and `cvtres.exe` of
`deps/vc7` (only again when either file changed), and links the object's `.rsrc$01` and `.rsrc$02` as `.rsrc`.
`git ls-files asm/`: one file fewer.

**Learned:**
- The dialog's bytes came out of `rc.exe` the first time, written as a resource editor of the time would have. The
  style is `DS_SETFONT | DS_MODALFRAME | DS_CENTERMOUSE | DS_CENTER | WS_POPUP | WS_CAPTION | WS_SYSMENU`, with two
  `CBS_DROPDOWNLIST` combo boxes, two `DEFPUSHBUTTON`s and an `LTEXT`. The language is `LANG_ENGLISH,
  SUBLANG_ENGLISH_UK`.
- `cvtres.exe` lays the data out in the script's order (dialog, icon, group), and its directory is the original's.
- Its sections have no alignment. Microsoft's linker takes that for 16 bytes, so the data starts at cb00f0. ld takes
  it for 1 byte, so `build.py` sets 16 on the object.
- `rc.exe` only takes an icon from a file, and an `.ico` is a binary of the game's. So the file is in the repository as
  a hex dump.

**Next:** the import tables, which need a writer like `thunks.py`.
