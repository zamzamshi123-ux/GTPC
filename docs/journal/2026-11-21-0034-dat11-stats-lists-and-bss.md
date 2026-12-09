# 2026-11-21: dat11, Stats.cpp's lists and `.bss` (#2746)

The maintainer lifted the ruling that kept Stats.cpp's lists in asm, so they and the file's `.bss` are placed now.

**The lists** (8cd8a0-8cde56, 0x5b6 bytes): PC's eight `sStatStruct` lists are Android's, entry for entry (checked
by decoding asm/'s bytes against Android's text with Stats.h's enumerators), so they're Android's definitions, copied
from its Stats.cpp. They're C++ globals as Android has them, not the `extern "C"` names the asm's labels gave, and only
Stats.cpp reads them, so their eight alias rows went. Each array is 8-aligned (all are 64 bytes or more but
StatsWeaponList's 36, which the next one's alignment pads): the gaps after StatsPlayerList (2 bytes), StatsWeaponList
(4) and StatsMissionList (6, the zero entry after its -99) are cl's. They come ahead of `bShowUpdateStats` in the
file's `.data`, as in Android's file, so `data-rows.py --grow` moved the row from 8cde56 to 8cd8a0, and
asm/data/008cd8a0_StatsPlayerList.asm is gone. tools/data-map.py no longer leaves it out of its count.

**The `.bss`** (b78200-b79530, 0x1330 bytes): Android's definitions in its order give it under the precompiled header,
as datA found for gamelogic.cpp: the plain ones last defined first (`StatMessage` at b78200 back to `DebugStatValue`
at b794c8), then the ones with `= 0` in definition order (`m_ThisStatIsABarChart`, `TotalNumStatMessages`, PC's
`m_byteB794D4`, the sixteen counters), then the six header constants. The zero initialisers are class K (#3296).
Android's `usingSexCheat` and `usingRespectCheat` aren't defined: nothing on PC reads them, and `m_byteB794D4` (b794d4)
is where they'd be, so it's defined there. They stay declared in Stats.h, which the count-fragile units read.
bss-order.py then gives the original's offset for every symbol, and `data-rows.py bss` placed it:
asm/bss/00b78200_ZN6CStats11StatMessageE.asm is gone. (A first try defined the plain ones in the reverse of the
original's order instead, which gives the same section but moves the definitions away from Android's.)

**Counts:** plain definitions cost no symbol numbers (symptom 2026-11-20-1814), and the eight list definitions in place
of the eight externs and the `= 0`s left ConstructStatLine (55a780) matching: count-windows.py on Stats.cpp, under the precompiled
header, gives `.#.##..##` for -4..+4 on the rebased tree, a match at 0 (-1..0). No pad.

**Left in Stats.cpp's data:** nothing.
