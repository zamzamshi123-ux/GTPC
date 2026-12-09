# Android's header includes and the DWARF's class homes are a backed pool, and header payments need try-func, not the shift map

Family: tools

**Symptom:** CPools::Save and Load inline in Pools.h (#3751) cost 4 ahead of PedGroup.cpp's key, at the top of its
window, and also flipped Camera.cpp's 51a740 and Init_overlay.cpp's 5bd830. header-pool.py's `add` and `drop` rows
couldn't pay it (pcb, inl3). They only compare declarations within one header, so two kinds of backed change never
show up there:
- **Android's includes.** `#include` lines Android's header has and ours lacks. Android's Events.h includes 14 headers
  ours doesn't, among them TaskAnims.h, TaskCar.h, TaskGoTo.h, TaskPolice.h, TaskSeekEntity.h,
  TaskCollisionResponse.h, Pad.h, IKChain.h and PedGeometryAnalyser.h. Its player.h includes clothes.h, and its
  script.h includes Debug.h (the DWARF's script.h:4 too). An include only costs a unit the headers it doesn't already
  read ahead of its key. So the same line can cost hundreds in one unit and 0 in the next: Events.h += TaskCar.h is
  1306 for PedGroup.cpp and Init_overlay.cpp and 0 for every other fragile unit. A walk of the quoted includes
  (`simwalk`-style, preorder, first inclusion only) shows which files each unit newly reads.
- **Classes in the wrong header.** Ours defines CPedSaveStructure, CGangWarsSaveStructure, CObjectSaveStructure,
  CVehicleSaveStructure, CPlayerInfoSaveStructure and CPlayerPedDataSaveStructure in SaveStructures.h, which only
  savegame_overlay.cpp reads. libGTASA's DWARF declares them in Ped.h:549, gangwars.h:79, Object.h:149, Vehicle.h:536
  and player.h:100 and :222. Moving one to its home costs the class to every unit reading that header (measured: 25,
  27, 23, 27 and 29).

A script that compares each header's class definitions and include lines with Android's and the DWARF's finds both
kinds.

**And:** `count-windows.py`'s top-of-file shifts didn't predict Stats.cpp's 55a780 or carctrl.cpp's 430050 for these
header payments. Stats at +25 (Ped.h) is `#` in the map but differs. Some of its key symbols come before Ped.h, so a
header payment isn't a uniform shift. Stats' own try-func over the 32 subsets of the five headers that reach it gave a
consistent table, by total mod 64: it matches at 0, 3, 26, 27, 30, 36, 40, 44, 52, 54, 55, 56 and 63, and differs at 1,
11, 15, 17, 19, 25, 28, 29 and 38. For carctrl, 52 (-12) matches in the map but differed after Ped.h and gangwars.h.

**Try:** list the include and home differences first. Measure each candidate's cost per unit with il-dump (the
commonest delta of the unit's last symbols, or the key for PedGroup.cpp), and run a subset search on the map. Then
check each answer with try-func on the units whose keys follow symbols on both sides of the edit (Stats, carctrl,
Camera). A failing unit is usually fixed by one more item that reaches it and few others: Events.h's IKChain.h, which reaches
only carai, carctrl and train, or controllerconfig.h's one constant for ControllerConfig.cpp. Stats' table changed with
every merge that touched its headers (#3822's Vector2D.h and cheat.h), so redo it after each rebase rather than reusing
it.

**Measured costs**, each change alone on main b178dcb54 with the CPools move, in every fragile unit it reaches (il-dump;
units not listed: 0):
- Events.h += Pad.h: 634 (carai, carctrl, EventHandler, PedGroup);
- += script.h: 1199 (carai, train);
- += PedGeometryAnalyser.h: 198 (carai, carctrl, Init_overlay, PedGroup, train);
- += IKChain.h: 331 (carai, train), 332 (carctrl);
- += ModelIndices.h: 169 (carai, EventHandler);
- += TaskAnims.h: 1080 (PedGroup, train), 1079 (Init_overlay);
- += TaskPolice.h: 2993 (PedGroup, train), 2992 (Init_overlay), 294 (carctrl);
- += TaskSeekEntity.h: 1900 (PedGroup, Init_overlay), 594 (carai, carctrl);
- += TaskCar.h: 1306 (PedGroup, Init_overlay);
- += TaskCollisionResponse.h: 577 (carai, carctrl, Init_overlay, PedGroup, train);
- += TaskGoTo.h: 2699 (PedGroup, train), 2698 (Init_overlay);
- player.h += clothes.h: 139 (every fragile unit but AEPedSpeech, shopping, Camera and Init_overlay);
- script.h += Debug.h: 98 (AEPedSpeech, Camera, EventHandler, PedGroup);
- CObjectSaveStructure to Object.h: 23. CVehicleSaveStructure to Vehicle.h: 27. CPedSaveStructure to Ped.h: 25.
  CPlayerInfoSaveStructure to player.h: 29. CGangWarsSaveStructure to gangwars.h: 27. Each reaches the header's
  readers;
- CTaskComplexSequence's members ahead of its constructor, as Android's and the DWARF's are: +6 at PedGroup's key only (pcb's measure).
