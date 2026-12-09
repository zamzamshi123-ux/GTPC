# 2026-11-15: network.cpp's header constants, placed by the Steam exe's file order (statinit2)

**Done:** 84f9a0-84fa40 (Camera.h's MIN_HORIZONTAL_ACCEL and handlingMgr.h's five) match in a new, code-less
src/Game/Network/network.cpp, which includes Android's specialfx.h plus Camera.h and handlingMgr.h, as TaskCounter.cpp
and lightning.cpp do. In the original, everything about the block (`.text$yc` slot, `.rdata` at 866e50 after NetworkPC.cpp's
vtables and strings, `.bss` at bb421c after `sm_network_up`) puts it in the object after NetworkPC.cpp, so netload.cpp
or network.cpp. The Steam exe links in case-insensitive order and has the same block, still behind the GUID, between
NetMessages.cpp's block and NetworkPC.cpp's vtables, where only network.cpp sorts
(docs/symptoms/2026-11-15-2054-*). If the block were NetworkPC.cpp's own, cl 13 would have put it after the vtables
and VC10 before them, which no other file does. functions.csv files the six under Game/Network/NetworkPC.cpp. They
belong under Game/Network/network.cpp.

The GUID {CB0355D0-E1FB-11D2-8165-006097D95162} at 866e40 is network.cpp's (it's ahead of the constants in both
exes), but it isn't in any header or library under deps/ (DirectX 9.0b SDK, VC6/7/10, wine, Qt), and nothing refers to
it, so it stays in asm.

**Left:** 84e110: MapStats.cpp and ModelIndices.cpp sort between Main.cpp and Pad.cpp in both orders. Neither has
`.rdata` or `.bss` of its own (ModelIndices.cpp's MI_ globals are `.data`, at 8cd4f4, right after Main.cpp's), so
no section separates them. 850dd0-850e70: Steam keeps it between Ped.cpp and PedAttractor.cpp (8b7030), so the file
sorts between the two names with case ignored and with it. No Android file does, so it's a PC-only file whose name
we don't have.
