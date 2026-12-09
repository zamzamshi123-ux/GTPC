# 2026-11-23: guid, Building.cpp's `.rdata` run: the _Iosb constants, dplay.h's and WinIoCtl.h's GUIDs (#3736)

**Done:** Building.cpp, the original's first object, reads `<windows.h>`, `<initguid.h>`, `<winioctl.h>`, the
DirectX 9.0b SDK's dplay.h and `<ios>` after the game's headers, in place of `<clocale>`. The 63 rows at
85839c-8585b8 move to config/data/Game/Buildings/Building.csv: LIBCPMT's string.obj's 39 (the `_Iosb` and `_Locbase`
constants), dxguid.lib's 12 DirectPlay GUIDs and Uuid.lib's cguid_i.obj's 12 GUID_DEVINTERFACE_*. No byte of the build
changes.

The evidence is the original's `.rdata` from 85839c, right after the IAT: the `_Iosb`/`_Locbase` constants, dplay.h's
12 (858438), WinIoCtl.h's 12 (8584f8), then Building.cpp's MAX_HORIZ_MOUSE_ACCEL (8585b8), CBuilding's vtable and five
`__real@`s, up to IplStore.cpp's run (858634). LINK puts a library member's data after every object's, and the
`.rdata` of the first object comes first, so all 70 are Building.cpp's: those library rows were the first object's
COMDATs. Compiled with those includes, cl 13 emits Building.cpp's `.rdata` as exactly those 70, in the original's
order (it writes the last definition first, so the C++ header was read last and WinIoCtl.h first).

What isn't known:
- *The C++ header.* `<ios>`, `<istream>`, `<ostream>`, `<iostream>`, `<string>` and `<xiosbase>` all give the same
  70; `<ios>` is the least standard one. It still reads LOCALE.H, whose `__dummy` the first object has, and asks for
  libcpmt first (#3752's evidence for `<clocale>`).
- *How WinIoCtl.h came in.* Under INITGUID, windows.h reads it through WinSCard.h, but also CommDlg.h's
  IID_IPrintDialogServices and IID_IPrintDialogCallback (WINVER 0x0501), which the run lacks. windows.h before
  `<initguid.h>` and WinIoCtl.h after gives the run; a WINVER below 0x0500 for the whole build would as well, and
  nothing tells the two apart.
- *Whose they are.* These are selectany COMDATs, and LINK keeps the first object's copy, so any later object could
  have read the same headers under INITGUID (carctrl.cpp does dplay.h's, through dplobby.h, #3877): the first object
  is the only one the image names. A precompiled header that read them would give the same image; precompiled.h is
  left alone here.

`link7.py --compare`, origin/main 4791757bb / this PR alone on it; and origin/main e08babae1 (with #3875) / this PR:
- by input section group: `.rdata` 269 / 271 of 336, and 271 / 273 of 336 (Building.cpp's run is whole, and
  libcpmt's, dxguid's and Uuid's blocks are no longer displaced ahead of it); `.data` 216 of 218 and `.bss` 239 of
  241 throughout;
- by output section: .rdata (0003) 273 / 274 of 346, and 275 / 276 of 346;
- with #3877 as well: `.rdata` 274 of 336 and .rdata (0003) 277 of 346, build.py `matches`, and dxguid.lib has no
  rows left.

**Gates:** all seven passed (build.py `matches`, original 23343eaae1b8ec10, patched equal, try-func --all 0 failed, --nonmatching --link-only built, check-relocation 0 unexplained, link7.py --nonmatching --check exit 0).
