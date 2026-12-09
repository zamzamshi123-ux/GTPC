# 2026-11-23: guid, dinput.h's, dplobby.h's and d3d8.h's GUIDs defined in IplStore.cpp, carctrl.cpp and StencilShadows.cpp (#3736)

**Done:** three files read a DirectX header under INITGUID, as the original's `.rdata` runs have its GUIDs inside
theirs, and dxguid.lib's 85 rows move to their config/data/ (17 labels to config/labels/Game/Buildings/IplStore.csv;
osw.cpp's `_GUID_SysMouse` alias goes, as the name is defined now). No byte of the build changes.

- *IplStore.cpp, dinput.h's 51* (858634-858964). The objects' order is Building.cpp, IplStore.cpp, and the run is
  after Building.cpp's last `__real@` (858630) and ahead of IplStore.cpp's MAX_HORIZ_MOUSE_ACCEL, so it's IplStore's:
  an object's `.rdata` is one run, and a GUID comes ahead of the COMDATs a file's functions bring. With `<windows.h>`,
  `<initguid.h>` and then Frontend.h (which reads dinput.h through controllerconfig.h) at the end of its includes, cl
  13 emits the 51 in the original's order, ahead of the plain `.rdata`. With Frontend.h where it was (before Vehicle.h,
  which reads handlingMgr.h) they come out after it: cl writes the last definition first, and the file's plain
  `.rdata` (MAX_HORIZ_MOUSE_ACCEL, HEADER_CONST_3_6, HEADER_CONST_50) is one section, which comes out where its
  last-defined member would.
- *carctrl.cpp, dplobby.h's 22* (858d08-858e68), after its plain `.rdata` (858cf4, which ends with its own
  BILLS_EXTENSION_LIMIT and PED_HORN_DISTANCE_SQR) and before its vtables: the DirectX 9.0b SDK's dplobby.h at the end
  of its includes gives them in that order. It reads dplay.h, whose 12 come after them; the original has those in
  Building.cpp's run (858438), its first object, and LINK keeps the first copy, so this file can have had them too
  (with this PR alone, `--compare` shows carctrl's 12 displaced from 858438).
- *StencilShadows.cpp, d3d8.h's 12* (87275c-87281c), after its plain `.rdata` (872750) and before birds.cpp's
  (87281c), with no object of code between them: d3d8.h ahead of the game's headers gives that order. windows.h comes
  first, with controllerconfig.h's `#undef MoveMemory`, as MemoryMgr.h declares CMemoryMgr::MoveMemory.

In each, `<windows.h>` is read ahead of `<initguid.h>`: windows.h under INITGUID defines CommDlg.h's two GUIDs and
WinIoCtl.h's 12, which none of these runs has. Both SDKs' dinput.h, dplobby.h and d3d8.h define the same lists.

`link7.py --compare`, origin/main a1c948765 / this PR:
- by input section group: `.rdata` 269 of 336 / 270 of 336; `.data` 216 of 218 and `.bss` 239 of 241 either way;
- by output section: .rdata (0003) 273 of 346 / 274 of 346.

**Learned:** see #3875's symptom file (a GUID run's order names the SDK's headers). A file's plain `.rdata` moves past a
header's GUIDs when the header comes before the last header constant's definition, so where a run sits relative to
MAX_HORIZ_MOUSE_ACCEL says whether the GUID header came before or after handlingMgr.h.

**Gates:** all seven passed (build.py `matches`, original 23343eaae1b8ec10, patched equal, try-func --all 0 failed, --nonmatching --link-only built, check-relocation 0 unexplained, link7.py --nonmatching --check exit 0).
