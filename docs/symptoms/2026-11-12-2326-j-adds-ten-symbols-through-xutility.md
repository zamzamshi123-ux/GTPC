# `/J` adds 10 symbols through XUTILITY, which moves count-fragile functions in files that read a C++ library header

Folded into docs/decompiling.md#compiler on 2026-11-15.

Family: tools

**Symptom:** with `/J` on the game's files, the build differs in 4 bytes at file offset 0xc1bd4 (4c27d3, inside
`CEventHandler::ComputePotentialPedCollideResponse`, 4c2610; 0xc1bd4 is a file offset, so not 4c1bd4's
`ComputePedThreatResponse`): its two task pointer loads, `mov edi, [esp+34h]` / `mov ebp, [esp+14h]`, come the other
way round. Its constant log and its allocator log are the same with and without `/J` (names aside), so it isn't the
constants' buckets that move: it's the `"CompPotPedCollResp"` literal's symbol number (2026-11-12-1349), 53615 (47 mod
64) without `/J` and 53625 (57) with it. Sweeping `int zzPad<k>;` at the top of the file: the loads swap while the
literal is at 55-63 mod 64, so without `/J` it had 7 up and 47 down, and `/J`'s +10 crossed it.

The 10 come from VC7's XUTILITY, which under `#if CHAR_MAX == UCHAR_MAX` adds a `lexicographical_compare` overload for
`const char *` (the function, 4 parameters and 3 locals, numbered right after the `unsigned char` one). EventHandler.cpp
reads it through PedAttractor.h's `<vector>`. `il-dump.py --grep .` with and without `/J` shows every number after
`??0exception@@QAE@XZ` (30742) moved by 10 and nothing before it. LOCALE.H adds 2 more (`_charmax` and `__dummy`) where
it's read, and LIMITS.H only macros. Files that read no C++ library header don't move: Camera.cpp's `gHandShaker` (93567,
63, before #2088), Init_overlay.cpp's `"DATA"` (105277, 61), Stats.cpp, PedGroup.cpp and train.cpp have the same numbers at `/J`, so
none of the pads moved.

**Try:** Android's EventHandler.cpp includes `../Audio/PC/GlobalSpeechContexts.h` right after `EventHandler.h`, and ours
didn't (it wrote the contexts as numbers with the names in comments). With that include (375 symbols) the literal is at
54000, 48 mod 64, and the function had 6 symbols of room up and 48 down (bad at +7 to +15); after #2088's Camera.h
change it's 54001, 49: 5 up and 49 down. Every other function of the
file still matches, and the contexts are Android's names now. Measure with a sweep of the whole function's two loads,
not try-func: try-func compares against the last build while it doesn't match.
