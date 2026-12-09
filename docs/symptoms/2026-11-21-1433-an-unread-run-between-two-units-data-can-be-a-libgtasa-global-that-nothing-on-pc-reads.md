# An unread run between two units' data can be a libGTASA global that nothing on PC reads

Family: data

**Symptom:** data-coverage.py leaves a few unnamed bytes between two files' `.data` or `.bss` (an `FF` run, a table
of small values, zeros), no code in the exe reads them, and no name or owner has turned up. The usual "next to its
reader" reasoning gives nothing, as there's no reader.

**Try:** list libGTASA's initialised globals (`DW_OP_addr` variables) whose `decl_file` is one of the two neighbouring
units, and compare their values with the bytes. Android's file usually has them too, as plain definitions that PC's
code doesn't use. If one fits, define it in that unit where the exe puts it. datJ (#3702) and datK (#3707) placed
five runs this way, each with the same bytes:

- **Shadows.cpp .data 8d5220 (0x20):** Android's `UInt32 Colours[8]` (Android Shadows.cpp:31, named `Colours` in
  libGTASA's DWARF). Its eight values are the bytes, and it comes first in the file's `.data`, ahead of
  `MAX_DISTANCE_PED_SHADOWS` (ours at Shadows.cpp:37).
- **Collision.cpp .data 8a5b0c (4):** libGTASA's `UInt8 Reds[1]`, `Greens[1]` and `Blues[1]`, each `= {255}` (DWARF
  Collision.cpp:368-370, Android's :68-70), ahead of `gLimitPrecisionOfBinarySearch` (ours at Collision.cpp:74-76).
- **script5.cpp .data 8a61d4 (4):** libGTASA's `UInt16 DbgLineColour = 0xFFFF` (DWARF script5.cpp:5614, Android's
  :43-46). Our script5.cpp already read it, but only through `ScriptDebugLine3D`, which is empty on PC, so the reads
  drop out and the exe keeps only the definition (script5.cpp:39-42). `FF FF` occurs all over the exe, so the
  `config/data` row was written by hand, not by data-rows.py.
- **protCheck.cpp .bss c8cee8-c8cf68 (0x80):** Android's and libGTASA's `UInt32 g_protCheck_00` to `g_protCheck_31`
  (Android's protCheck.cpp:8-12, libGTASA's DWARF :7-14), after `trapDisplay` and `triggerDisplay`. They're defined
  first in the file (protCheck.cpp:10-14) so that they come out last, as `/Yu`'s `.bss` is in reverse definition order
  ([decompiling.md](../decompiling.md#the-original-was-built-with-a-precompiled-header)).
- **bridge.cpp .bss 969018 (0x28):** the ten `CBridge` statics that bridge.h already declared (Android bridge.cpp:4-13),
  ahead of the file's header constants (ours at bridge.cpp:8-17). Nothing on PC reads them, so without definitions
  cl emitted nothing for them.

protCheck's run only became placeable after crV (#3704) moved the six header constants that had straddled it to
event.cpp. So after any change that moves rows between owners, run data-map again: a block that was owned twice can
now have one owner.

**Search all of libGTASA's globals, not only the neighbours' (datL, #3715).** Slide each unread run's 8-byte windows
over every initialised global in libGTASA's `.data`/`.rodata` (`~/.cache/gtasa-pc/fm/datL/bin/sweep.py`, over
`lgvars.py`'s variables by unit) and name the DWARF variable each hit belongs to. datJ had listed these runs as "in no
Android file", and the search found their owners, each placed with the same bytes:

- **TaskPlayer.cpp 8d2f94:** CTaskSimplePlayerOnFoot's seven statics (`FIGHTER_HEADING_CHANGE_RATE` ..
  `SPRINT_RELEASESUB`, Android's TaskPlayer.cpp:49-55, declared in the header), then `FIGHTER_STICK_BACKWARD_LIMIT` and
  `FIGHTER_STICK_TURNONSPOT_LIMIT` (Android :810-811, DWARF :1015-1016), ahead of the swim statics (TaskPlayer.cpp:43-49,
  124-127).
- **PedFight.cpp 8d220c:** `gArse1`, `gOldArse` and `gArse2` (Android :34-36; PedFight.cpp:41-43).
- **CopPed.cpp 8d1334:** `fShootingRange[4] = {30, 35, 40, 40}` (Android :13, DWARF :64; CopPed.cpp:16).
- **PC_GrassRenderer.cpp 8d1330:** `static uint16 m_currScanCode = 0xFFFF`, the DWARF's file static (:87), right after
  `m_farDist`, whose row grew from 4 to 8 bytes (PC_GrassRenderer.cpp:16-19).

The runs datL left are in `fm/datL-result.txt`. Among them are 8d21f8's five floats and 8d2218's two `int[17]` next to
PedFight's, which match no libGTASA variable, and 8a6161's `FF`
([11-21-1701](2026-11-21-1701-a-one-byte-data-section-can-start-at-an-odd-address-so-a-byte-after-another-units-bool-can-be-the-next-units.md)).
