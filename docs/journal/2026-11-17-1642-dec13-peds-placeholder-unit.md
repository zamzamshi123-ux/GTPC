# 2026-11-17: the PC-only Peds unit's header constants, under a placeholder name (dec13)

**Done:** 850dd0-850e70 (Camera.h's MIN_HORIZONTAL_ACCEL and handlingMgr.h's five) match in a new, code-less
src/Game/Peds/PedA_PCOnly.cpp that only includes Camera.h and handlingMgr.h, as PedRoutes.cpp does. functions.csv
moves the six rows from "Game/Static initializers" to it. The maintainer approved the placeholder name, and it is
tagged FAKEMATCH #3075.

**Why a placeholder:** the block's initialisers, its .rdata (86c3d0-86c3d8, only the header constants) and its .bss
(c09828-c0983c) all sit between Ped.cpp's and PedAttractor.cpp's in both exes, so the unit's name sorts between the
two both case-sensitively and with case ignored. libGTASA has Ped.o straight before PedAttractor.o, and neither exe has a
file-name string, so the real name isn't known. `PedA_PCOnly.cpp` sorts right in both orders. `Ped_PCOnly.cpp`
doesn't: `_` (0x5f) comes after `A` (0x41), so case-sensitively it would sort after PedAttractor.cpp.
