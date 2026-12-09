# 2026-11-17: MapStats.cpp's header constant, and the Ped block that still has no file (dec13)

**Done:** 84e110 (Camera.h's MIN_HORIZONTAL_ACCEL) matches in a new, code-less src/Game/Core/MapStats.cpp that only
includes Camera.h, as scriptdebug.cpp, stunts.cpp and pager.cpp do. Its row in functions.csv moves from
ModelIndices.cpp to MapStats.cpp.

**Why MapStats.cpp:** the layout fits both files between Main.cpp and Pad.cpp (initialiser after Main.cpp's, 0.005 at
863b38 after Main.cpp's `.rdata`, store at b72cac between Main.cpp's b72ca8 and Pad.cpp's `CPad::Pads` at b72cb0;
ModelIndices.cpp's own data is the MI_ globals in `.data`). Two things lean to MapStats.cpp, neither a proof:
every other lone block between two files is Android's code-less file there
(docs/symptoms/2026-11-11-0911-*), and MapStats.cpp is code-less while ModelIndices.cpp has a body; and Android's
ModelIndices.cpp includes only ModelIndices.h, which reaches dma.h and not Camera.h (the include-reach test that put
84ea60 in accident.cpp). Nothing in the data rules out ModelIndices.cpp; if a PC header list ever shows Camera.h in it,
the line moves there with no other change.

**Left:** 850dd0-850e70 (Camera.h plus handlingMgr.h's five, `.rdata` 86c3d0-86c3d8 with nothing of its own, `.bss`
c09828-c0983c): checked again. Android's unit list (config/units.csv 577-578) has Ped.o straight before PedAttractor.o,
Ped.cpp's last code (CPed::ProcessControl, 5e8cd0) runs into PedAttractor.cpp's at 5e9540 with nothing between, and
neither exe has a file-name string. The file sorts between Ped.cpp and PedAttractor.cpp in the Peds filter and is
PC-only; its name isn't in any allowed source, so it stays in asm.
