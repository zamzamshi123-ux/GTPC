# 2026-11-23: #3750 (nam) PC file names from the object order, and savegame_overlay.cpp's order

**Asked:** ovl's leads: the objects whose place breaks plain ASCII order inside their folder (AudioFileQT.cpp,
osw.cpp, UserTracks.cpp), a scan of the whole link order for more, and why savegame_overlay.cpp keeps 27 of its 77
functions out of place.

**Method** (scratch scripts in scratchpad/nam, lost on reboot): `order.py` takes each game unit's longest run of code by
bytes (config/matched/'s source where there's a row, functions.csv's unit column otherwise: 46 of its rows name another
unit than the matched row does), in `.text` below the funclets and separately in `.text$yc`, and lists every pair of
neighbours in one folder that isn't in plain ASCII order. `dorder.py` does the same for config/data/'s rows in `.rdata`,
the EH tables, `.data` and `.bss`, and `inv.py` lists the units whose place in a data section disagrees with their
`.text` place within a folder. Names were looked for in libGTASA's 731 DWARF compile units (`llvm-dwarfdump`), every
line table's file names, its code-less units (config/units.csv), the strings of both binaries and Android's tree.

**Found:**

| object | slot (plain ASCII, in every section it has) | evidence for a name | outcome |
|-|-|-|-|
| UserTracks.cpp | AETwinLoopSoundManager < X < AEVehicleAudioEntity: code 4f2ee0, `.rdata` 860178, EH 8934e4, `.data` 8cbab8, `.bss` b6b96c, `.text$yc` 84cd40 | libGTASA's AEUserRadioTrackManager.cpp: no code, a line table of only the C library's headers, the same as AEPCBankLoader.cpp's and AEPCTrackLoader.cpp's; Android's tree has the file (one comment line) | renamed AEUserRadioTrackManager.cpp; CUserTracksStuff keeps its name |
| AudioFileQT.cpp | AEPoliceScannerAudioEntity < X < AERadioTrackManager: code 4e7770, `.rdata` 85f36c, `.data` 8a4784, `.bss` b61d70, `.text$yc` 84cb50 | none: no Audio unit, header or string of libGTASA's sorts there, and neither binary names a QuickTime file (the exe's only QuickTime strings are QTML's) | left; an `AEQ...` name (Android's decoders are AE*Decoder.cpp) would sort there, as would `AEP[p-z]...` or `AER[A-Z]...` |
| osw.cpp | protCheck < X in win/ (code 744d50, `.rdata` 872ed8, `.bss` c8cf68), after event.cpp and protCheck.cpp | none named: libGTASA's win/ units are GameState, event, osw, osw_input and protCheck, and osw.cpp is the only unit whose line table names win/win.h (the RenderWare skeleton's header for its win.c) | left, as guid works on its content; `win.cpp` would sort there, but no unit or string names it |
| (AEStreamTransformer.cpp's data) | AECollisionAudioEntity < X < AECutsceneTrackManager: Camera.h's `MAX_HORIZ_MOUSE_ACCEL` (85f0b0), `$S2` (8a46a0), `MIN_HORIZONTAL_ACCEL` (b612c0) and six initialisers (84c430), no code | none: libGTASA has no unit or header between those two | left, slot recorded (below) |

The scan finds nothing else. In `.text` and `.text$yc` the only in-folder ASCII breaks are those three and the
initialisers at 84c430. The data sections' other breaks are in the shared pool of `__real@`/string COMDATs at the head
of `.rdata` (858b34...) and in `.data`'s first group (8a44a8-8a59a0, small objects' data ahead of the main run), where an
object's longest run isn't its place, and the overlay group's (CutsceneMgr_overlay before AnimManagerData_overlay, ovl's
group order).

**AEStreamTransformer.cpp's Camera.h:** its code (Initialise, TransformBuffer, 4f1750) is in AEStreamTransformer's own
slot, between AEStreamThread.cpp and AEStreamingChannel.cpp, but the Camera.h constants and initialisers filed under it
are in all four sections at a slot between AECollisionAudioEntity.cpp and AECutsceneTrackManager.cpp. AECutsceneTrackManager
has one initialiser of its own (84c4f0) and no Camera.h constant, so they aren't its. So the original had an object there
with Camera.h's constants and nothing else (no code, no data of its own), a file the Android tree doesn't have. The
include stays in AEStreamTransformer.cpp, as ld places by address; under LINK they'd come out at AEStreamTransformer's
slot instead.

**Counts** (`link7.py --compare` on 4791757bb, before): 843 of 11810 functions out of place in 147 of 470 objects;
COMDATs from another object 7 of 16173; `.text` objects laid out as the original's 659 of 880; by input section group
`.rdata` 269 of 336, `.data` 216 of 218, `.bss` 239 of 241.

**Done:** UserTracks.cpp is now AEUserRadioTrackManager.cpp, as pcb did for the bank loaders: its matched, data, label
and alias files and functions.csv's unit column moved to the new name, the four comments and docs/decompiling.md's and
third-party.md's mentions follow it, the file's first comment cites the unit, and `gen-ide.py` rewrote ide/. The class
keeps its name (CUserTracksStuff). No byte changed, and link7.py orders objects by the original's addresses, so its
counts are the same after (843 of 11810 in 147 of 470; COMDATs 7 of 16173; `.text` 659 of 880; `.rdata` 269 of 336,
`.data` 216 of 218, `.bss` 239 of 241). Every gate passed, with `gen-ide.py --check`.

**Learned:** an object can be nothing but its header constants: a file that includes Camera.h and defines nothing
still has the constants' copies, their initialisers and their guard, and those place it in every data section, while
the code of the unit they were filed under is elsewhere
([symptom](../symptoms/2026-11-23-0346-a-header-constant-only-object-is-placed-by-its-data-not-by-the-unit-its-constants-are-filed-under.md)).
